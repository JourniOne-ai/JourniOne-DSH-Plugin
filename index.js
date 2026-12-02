import { readFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';

export const name = 'journione-skill';
export const inject = ['skills'];

export async function apply(ctx) {
  const skillName = 'journione-travel-journal';
  const directory = new URL(`./skills/${skillName}/`, import.meta.url);
  const file = new URL('SKILL.md', directory);
  const markdown = await readFile(file, 'utf8');
  const document = markdown.match(/^---\r?\nname: ([^\r\n]+)\r?\ndescription: ([^\r\n]+)\r?\n---\r?\n([\s\S]+)$/);
  if (!document || document[1] !== skillName) {
    throw new Error(`Invalid bundled skill: ${skillName}`);
  }

  const skill = {
    name: skillName,
    description: document[2],
    invocation: { modelInvocable: true, userInvocable: true },
    provider: name,
    source: 'bundled',
    resourceBase: { kind: 'directory', path: fileURLToPath(directory) },
  };

  ctx.skills.registerProvider(() => ({
    name,
    async list() {
      return [{ ...skill, rank: 600, locator: file }];
    },
    async get() {
      return { ...skill, content: document[3].trim() };
    },
  }));
}

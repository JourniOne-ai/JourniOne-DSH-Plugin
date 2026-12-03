import assert from 'node:assert/strict';
import {readFile, writeFile} from 'node:fs/promises';
import {createRequire} from 'node:module';
import {join} from 'node:path';
import {pathToFileURL} from 'node:url';

export const name = 'journione-discovery-probe';
export const inject = ['pluginMarket'];

export function apply(ctx) {
  setTimeout(() => { void run(); }, 1000);
  async function run() {
    const report = {dsh:'0.2.2-rc.5', index:process.env.INDEX_URL};
    try {
      const require = createRequire(join(process.env.DSH_RUNTIME, 'package.json'));
      const {parseMarketIndex, marketInstallTarget} = await import(pathToFileURL(require.resolve('@deepseek-ai/dsh-plugin-market-index')));
      const response = await fetch(report.index, {redirect:'manual', signal:AbortSignal.timeout(20000)});
      assert.equal(response.status, 200, 'Published index must return 200 without a redirect');
      const published = await response.json();
      assert.deepEqual(published, JSON.parse(await readFile('index.json','utf8')));
      const validated = parseMarketIndex(published, report.index);
      const plugin = validated.plugins[0];
      report.version = plugin.versions[0].version;
      report.commit = plugin.versions[0].source.commit;
      report.install = marketInstallTarget(plugin.name, plugin.versions[0]);
      report.searches = [];
      for (const text of ['JourniOne', '旅行']) {
        const result = await ctx.pluginMarket.search(report.index, {text,sort:{kind:'index'},offset:0,limit:10});
        assert.equal(result.total, 1);
        assert.equal(result.entries[0].name, plugin.name);
        assert.equal(result.entries[0].defaultVersion, report.version);
        assert.equal(result.entries[0].versions[0].compatibility.compatible, true);
        report.searches.push({text,total:result.total,defaultVersion:result.entries[0].defaultVersion});
      }
      report.details = [];
      for (const language of ['zh-CN', 'en']) {
        const detail = await ctx.pluginMarket.readEntryDetail(report.index, plugin.name, report.version, language);
        assert.equal(detail.status, 'found');
        assert.equal(detail.origin, 'locale');
        const images = [...detail.markdown.matchAll(/!\[[^\]]*\]\(([^)]+)\)/g)].map(match=>match[1]);
        assert.equal(images.length, 5);
        report.details.push({language,origin:detail.origin,document:detail.document,images});
      }
      report.success = true;
    } catch (error) {
      report.error = String(error);
      report.stack = error.stack;
    }
    await writeFile(process.env.PROBE_OUTPUT, JSON.stringify(report,null,2));
    console.log('DISCOVERY_RESULT '+JSON.stringify(report));
    if (!report.success) setTimeout(()=>process.exit(1),50);
  }
}

# DSH compatibility checks

Checked on 2026-12-02 for JourniOne 0.1.3.

| Finding | Evidence and change |
| --- | --- |
| rc.2 rejected before activation | Prior packages declared exactly rc.1. DSH checks engines.dsh during installation and startup. The declaration now explicitly admits rc.1 and rc.2. |
| MCP startup option differs | The official rc.1 MCP client source lacks startupTimeoutMs. rc.2 adds it. The bundle now supplies the shared serverName, transport and url fields and uses each host's built-in timeout behavior. |
| Skill registration timing | The official Skill provider contract requires synchronous registration during apply. The plugin now reads its small packaged Skill synchronously and registers before returning. |
| Skill API across versions | packages/skill/skill/src/index.ts is identical in the two tagged releases. The provider shape matches the official bundled badge example. |
| Windows rc.1 observation | The supplied screenshot reports that plugin 0.1.1 installed in an isolated Windows rc.1 environment, loaded the slash Skill and discovered five tools. |
| rc.2 acceptance | Version admission and local registration checks pass. Installation into an actual rc.2 host and conversation-driven roadbook generation remain pending. |
| Public discovery | GitHub visibility and the repository's dsh-plugin topic control access and discovery. The package keywords field alone does not add a GitHub topic. |

## Sources

- [Official Bundle publishing and compatibility rules](https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/user/develop/basic/publish.md)
- [rc.1 Skill registry](https://github.com/deepseek-ai/deepseek-harness/blob/dsh-v0.2.2-rc.1/packages/skill/skill/src/index.ts)
- [rc.2 Skill registry](https://github.com/deepseek-ai/deepseek-harness/blob/dsh-v0.2.2-rc.2/packages/skill/skill/src/index.ts)
- [rc.1 MCP client](https://github.com/deepseek-ai/deepseek-harness/blob/dsh-v0.2.2-rc.1/packages/mcp/mcp-client/src/index.ts)
- [rc.2 MCP client](https://github.com/deepseek-ai/deepseek-harness/blob/dsh-v0.2.2-rc.2/packages/mcp/mcp-client/src/index.ts)
- [rc.2 bundled Skill provider example](https://github.com/deepseek-ai/deepseek-harness/blob/dsh-v0.2.2-rc.2/packages/experimental/skill-badge/src/index.ts)
- [Official discovery guidance](https://github.com/deepseek-ai/deepseek-harness#community-and-support)

Local npm access currently fails DNS resolution. Package and simulated registration checks do not establish complete host acceptance.

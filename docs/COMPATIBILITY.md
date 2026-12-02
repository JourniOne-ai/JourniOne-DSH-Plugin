# DSH compatibility checks

Updated on 2026-12-02 for JourniOne 0.1.4.

## Version policy

`engines.dsh` is `>=0.2.2-rc.1 <0.2.3-0`. This admits the 0.2.2 prerelease line from rc.1 and the 0.2.2 stable release. A desktop update within that line no longer fails solely because its exact RC number is absent. The 0.2.3 line, including its alpha releases, requires separate validation before admission.

Version admission is distinct from a tested host. rc.3, rc.4, future 0.2.2 prereleases and 0.2.2 stable have not each undergone the end-to-end checks below.

## Host evidence

| DSH | Environment | Evidence |
| --- | --- | --- |
| 0.2.2-rc.1 | Windows, user-supplied report | Plugin 0.1.1 installed, Skill loaded and five MCP tools discovered. Real generation was not verified in that report. |
| 0.2.2-rc.2 | Windows x64, macOS ARM64, Linux x64 CI | Plugin 0.1.3: GitHub URL and tarball installation, Skill loading, five tools, real creation and status polling all passed. |
| 0.2.2-rc.5 | Windows x64, macOS ARM64, Linux x64 CI | Plugin 0.1.4: GitHub branch and tarball installation, Skill loading, five tools, real creation and status polling all passed. |

- [rc.2 macOS and Linux test](https://github.com/JourniOne-ai/JourniOne-DSH-Plugin/actions/runs/46854728481)
- [rc.2 Windows test](https://github.com/JourniOne-ai/JourniOne-DSH-Plugin/actions/runs/46856875733)
- [rc.5 three-platform test](https://github.com/JourniOne-ai/JourniOne-DSH-Plugin/actions/runs/46859877145)

These checks boot the official npm DSH with Node.js 24 and pnpm 10.20.0. A probe invokes `ctx.tools.execute` through the actual host, using a synthetic Kyoto itinerary and the production endpoint `https://journione.ai/api/mcp`. Successful generation requires `status=full_ready` and `is_complete=true`. This verifies host execution; natural-language model selection and the user's Desktop UI still require separate acceptance.

[rc.5 generated journal](https://journione.ai/preview/skill-poster-046ef31b320e168f8eb4f4fae8a597ca): `job_skill_poster_77409b886cea959dca2dfd549c484bcc`, `full_ready`, `is_complete=true`, `has_fallback=false`; the map artifacts are ready. The three hosts share one run idempotency key: Linux created the task and macOS/Windows replayed it, then independently confirmed its completed status. The tested rc.5 branch changes the 0.1.4 manifest; the runtime Skill, JavaScript and MCP patch are the same as this release.

## Earlier issues and retained fixes

- Exact rc.1/rc.2 admission caused newer hosts to reject installation or startup. Version 0.1.4 uses the bounded release-line range above.
- The bundled Skill registers synchronously in `apply`, as required by the Skill provider contract. The rc.5 registry still accepts this provider shape.
- The MCP patch supplies the shared `serverName`, `transport` and `url` fields. It does not require the startup timeout option introduced after rc.1.
- The original Windows screenshot failed at Git dependency resolution (`ERR_PNPM_GIT_RESOLVE_FAILED`). Its truncated stderr does not identify the machine-specific cause. Successful clean Windows CI installation does not establish that this user's Git/network configuration is fixed.
- The repository is public and has the `dsh-plugin` topic as checked on 2026-12-02. Package keywords alone do not set GitHub topics.

## Sources and reproduction

- [Official bundle publishing and version admission](https://deepseek-harness.github.io/deepseek-harness/develop/basic/publish)
- [rc.1 Skill registry](https://github.com/deepseek-ai/deepseek-harness/blob/dsh-v0.2.2-rc.1/packages/skill/skill/src/index.ts)
- [rc.2 Skill registry](https://github.com/deepseek-ai/deepseek-harness/blob/dsh-v0.2.2-rc.2/packages/skill/skill/src/index.ts)
- [rc.5 Skill registry](https://github.com/deepseek-ai/deepseek-harness/blob/dsh-v0.2.2-rc.5/packages/skill/skill/src/index.ts)
- [rc.1 MCP client](https://github.com/deepseek-ai/deepseek-harness/blob/dsh-v0.2.2-rc.1/packages/mcp/mcp-client/src/index.ts)
- [rc.2 MCP client](https://github.com/deepseek-ai/deepseek-harness/blob/dsh-v0.2.2-rc.2/packages/mcp/mcp-client/src/index.ts)

The repository's **DSH live installation check** workflow can be run manually from GitHub Actions to repeat the rc.5 checks. The controlled local Mac still cannot resolve external download hosts, so the recorded results come from the listed CI hosts.

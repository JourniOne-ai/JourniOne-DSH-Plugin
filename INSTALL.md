# Install JourniOne for DeepSeek Harness

Requires Node.js 24.9+ and DSH 0.2.2 series (from 0.2.2-rc.1; recommended: 0.2.2-rc.5). Configure a model through DSH Settings.

## GitHub installation

```sh
dsh plugin --profile web add github:JourniOne-ai/JourniOne-DSH-Plugin
dsh --profile web
```

The repository contains ready-to-load JavaScript. It has no package build step.

For a local tarball, extract the ZIP and run the following from its directory.

```sh
dsh plugin --profile web add "$PWD/journione-dsh-plugin-0.1.4.tgz"
dsh --profile web
```

Restart a running DSH after installation.

## Verify the installation

Run `dsh --profile web --dump-config` and check for `journione-mcp` and `journione-skill`. At runtime, confirm these five tools are available.

| Tool | Purpose |
| --- | --- |
| `mcp__journione__create_travel_journal` | Create a journal from a confirmed itinerary |
| `mcp__journione__create_roadbook` | Create a journal from an authorized travel request |
| `mcp__journione__get_roadbook_status` | Check the actual generation task |
| `mcp__journione__search_hotels` | Search hotel quotes |
| `mcp__journione__search_flights` | Search flight quotes |

Start a conversation with “Plan a relaxed half-day walk around Kiyomizu-dera in Kyoto.” Confirm the displayed route and consent to a link-accessible journal, then ask to generate it. Check that DSH returns an actual preview URL and uses the same task when checking status. Generation is complete when `status=full_ready` and `is_complete=true`.

The generated page provides the Journal and Map views. Model setup and tool permission prompts follow DSH's configuration.

## Compatibility

Version 0.1.4 admits `>=0.2.2-rc.1 <0.2.3-0`. DSH rc.2 and rc.5 passed GitHub/tarball installation, Skill loading, five-tool discovery and code-driven journal creation/status checks on Windows, macOS and Linux. Natural-language conversation and the user's Desktop UI require separate acceptance. Other admitted versions have not each been tested. See [Compatibility checks](docs/COMPATIBILITY.md).

If DSH reports an incompatible version, check `dsh --version` against the target above and retain the error for compatibility testing.


When updating an existing installation, run the GitHub `add` command again in the same profile, then restart DSH. In Desktop, select the same repository URL and retry/update the installation in the Desktop profile. GitHub installs can be pinned to `github:JourniOne-ai/JourniOne-DSH-Plugin#<commit-sha>` for reproducibility.

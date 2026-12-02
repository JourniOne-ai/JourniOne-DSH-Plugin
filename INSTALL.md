# Install JourniOne for DeepSeek Harness

Requires Node.js 24.9+ and DSH 0.2.2-rc.1 or 0.2.2-rc.2. Configure a model through DSH Settings.

## GitHub installation

```sh
dsh plugin --profile web add github:JourniOne-ai/JourniOne-DSH-Plugin
dsh --profile web
```

The repository contains ready-to-load JavaScript. It has no package build step.

For a local tarball, extract the ZIP and run the following from its directory.

```sh
dsh plugin --profile web add "$PWD/journione-dsh-plugin-0.1.3.tgz"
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

Version 0.1.3 admits DSH 0.2.2-rc.1 and 0.2.2-rc.2. Package integrity, offline installation, SemVer admission and synchronous Skill registration are checked locally. Updated rc.2 host and conversation-to-journal acceptance remain pending. See [Compatibility checks](docs/COMPATIBILITY.md).

If DSH reports an incompatible version, check `dsh --version` against the target above and retain the error for compatibility testing.

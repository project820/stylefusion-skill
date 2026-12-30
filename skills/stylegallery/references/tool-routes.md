# Tool routes

Inspect callable schemas at runtime. Names below were read from npm package `stylegallery` 0.1.20 on 2026-12-30. Registration, a successful response, relevant coverage and compiler readiness are distinct.

## Document search and reading

The main server is `stylegallery-mcp`. Registered as `stylegallery`, its tools appear as `mcp__stylegallery__search` and `mcp__stylegallery__read` in Codex and Claude Code.

| Tool | Route |
| --- | --- |
| `search` | Supply `query`. Add `query_en` when the query is not English. Optional `limit` and `paths_only`. Start focused, commonly limit 5. |
| `read` | Supply a returned ID or repository path as `reference`. Use `outline: true` to list sections and `section` to read one. |

The default hybrid search downloads a small English embedding model on first use. Use `mode: "lexical"` to avoid that download.

Use exact returned IDs. Record the package version, path and snapshot hash. A hash identifies content. It does not establish authority or product quality. Inspect `ok`, failures and truncation.

The CLI offers the same operations. Node.js 22 or newer is required.

```sh
npx stylegallery search "dashboard filter url state" --paths-only --limit 5
npx stylegallery read sg:design-engineering/url-state --outline
```

Older installations expose a separate `stylegallery-material-mcp` server with `material_*` or `material-*` tools. It still ships with 0.1.20 under a rename notice. Use it only when `search` and `read` are unavailable.

With a checkout, search paths first and then read Markdown directly. If no tool is available, inspect the official GitHub files at a recorded commit or an identified local cache. Disclose cache age.

## Other tools on the main server

| Group | Tool names | Boundary |
| --- | --- | --- |
| Records | `discover`, `ops`, `retrieve`, `resolve`, `context`, `claims` | These read a bounded record registry. Use `search` for guides. |
| Capture | `workflow`, `probe`, `compile`, `timeline`, `triage`, `batch-triage`, `batch-capture` | Read `workflow` and check compiler configuration first. |
| Transform and assess | `transcribe`, `sale`, `gate`, `build` | `transcribe` and `build` use the installed Claude CLI and can incur cost. |
| Package | `shots`, `pack-status`, `pack-release` | These write local files and can replace earlier output. They do not publish. |
| Audit | `audit_init`, `audit_status`, `audit_check` | `audit_init` writes audit files. `audit_check` opens a page in Chromium and clicks its controls. Run it only against an authorized test environment. |

`discover` reports compiler readiness. The optional compiler is separate from the npm package and uses `SG_COMPILER_ROOT`. Reading guides does not require it.

For authorized compiler work use task-owned output paths and inspect failures even in successful batches. A gate does not establish rights to reuse third-party assets.

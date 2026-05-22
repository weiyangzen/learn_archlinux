# Group Research Trace: group-000650-26bf7a7a6529

## Scope
Worker slot `1` processed the assigned Bash examples index files and produced per-file research notes preserving source path shape under `Docs/researches/`.

## Group Summary
- Reviewed two index artifacts for `sources/base-system/bash/examples/`:
  - HTML table index (`INDEX.html`)
  - Plain-text index (`INDEX.txt`)
- Both files function as documentation manifests mapping example paths to brief descriptions and optional X-ref topics.
- Noted cross-file consistency issues worth future maintenance attention:
  - `INDEX.html` appears to duplicate `./functions/autoload.v3` where `autload.v4` is expected.
  - HTML contains a malformed row around `./loadables/setpgid.c`.
  - Minor listing drift exists between HTML and TXT variants.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bash/examples/INDEX.html_research.md`
- `Docs/researches/sources/base-system/bash/examples/INDEX.txt_research.md`


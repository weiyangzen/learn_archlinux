# Research: sources/virtualization-containers/moby/man/vendor/modules.txt

Source group: `group-032782-2828bcb3691a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/man/vendor/modules.txt`

**Purpose**
- Vendoring manifest for Go modules used by the `moby/man` subtree.
- Records exact module versions and imported package paths to keep manpage tooling reproducible.

**Important symbols / configuration**
- `# <module> <version>` lines pin versions:
  - `github.com/cpuguy83/go-md2man/v2 v2.0.7`
  - `github.com/russross/blackfriday/v2 v2.1.0`
- `## explicit` indicates direct dependency (not only transitive).
- `## explicit; go 1.12` on `go-md2man` captures module Go-version metadata.
- Package entries list vendored import paths:
  - `github.com/cpuguy83/go-md2man/v2`
  - `github.com/cpuguy83/go-md2man/v2/md2man`
  - `github.com/russross/blackfriday/v2`

**Dependencies**
- `go-md2man/v2`: Markdown-to-manpage conversion utility/library.
- `blackfriday/v2`: Markdown parser used by tooling (commonly upstream of rendering flows like md2man).

**Integration role**
- Supports the Moby manpage build pipeline under `man/`, likely for deterministic docs generation during build/release and in offline/vendor-aware environments.

**Risks**
- Outdated pinned versions may carry parser/rendering bugs or security issues.
- Drift between vendored manifest and actual source imports can break reproducibility.
- Old Go module metadata (`go 1.12`) may signal legacy compatibility constraints.

**Study notes**
- Cross-check with `man` build scripts/Make targets to confirm how `md2man` is invoked.
- Verify whether vendor mode is enforced (`-mod=vendor`) for doc builds.
- If updating, test generated manpage diffs for formatting regressions.


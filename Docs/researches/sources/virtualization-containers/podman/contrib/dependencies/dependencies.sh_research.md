# Research: sources/virtualization-containers/podman/contrib/dependencies/dependencies.sh

Source group: `group-034597-af20b82c89be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/contrib/dependencies/README.md`

- **Purpose**: Developer-facing guide for dependency introspection and binary bloat analysis in Podman using `contrib/dependencies/dependencies.sh` (a wrapper around `goda`).
- **Important commands/config**:
  - `list`: list all packages pulled by a command target.
  - `tree`: dependency tree view (noted as hard to read).
  - `why <pkg>`: show incoming importers of a package.
  - `diff <ref1> <ref2>`: compare dependency lists across git refs.
  - `weight-diff <ref1> <ref2>`: compare symbol-size impact between built binaries.
  - `cut`: rank removable dependency “cuts” using indegree/transitive package impact.
  - `weight`: symbol/package size breakdown of built binary.
  - `-c/--command` supports alternate entry commands (e.g., `quadlet`, `podman-remote`).
- **Dependencies**: requires `goda` in `PATH`; operationally also depends on git refs/buildability when using diff/weight-diff workflows.
- **Integration role**: documents a practical performance/debug workflow for PR bloat checks and targeted dependency reduction decisions.
- **Risks/limits**:
  - `tree` output may be low-signal.
  - `cut` metrics (`size`, `lines`) are proxies, not actual binary impact.
  - Some large deps (notably `vendor/golang.org/x/...`) may be effectively non-removable.
  - Requires judgment; no automatic “best cut” logic.
- **Study notes**:
  - Use `diff` first for quick import regression detection, then `weight-diff`/`weight` for true binary-impact triage.
  - Low `InDegree` + high `Cut.PackageCount` is the intended heuristic for candidate removals.
  - Good concrete case documented: reducing one-off `go/types` usage.

## `sources/virtualization-containers/podman/contrib/dependencies/dependencies.sh`

- **Purpose**: Bash CLI wrapper around `goda` to standardize dependency/bloat analysis for Podman command binaries.
- **Important symbols/configuration**:
  - `GODA=${GODA:-goda}`: override tool path via env var.
  - `command=podman`: default target command (`./cmd/$command:all` expression root).
  - `build_tags[]`: accumulated by `-t/--tags`; `-c podman-remote` maps to `command=podman` + `remote` tag.
  - `create_goda_expr()`: builds nested tag expression like `tag=1(expr)`.
  - Dispatch pattern: `run_${args[0]} "${args[@]:1}"` for subcommands.
- **Subcommand functions**:
  - `run_list`, `run_tree`, `run_why`, `run_cut`, `run_weight`.
  - `run_diff`: checks out refs, compares sorted `goda list` output.
  - `run_weight-diff`: builds `bin/$command` on two refs and compares symbol weights.
- **Dependencies**: `bash`, `goda`, `git`, `make`, `sort`, `diff`, `mktemp`, coreutils (`mv`, `rm`).
- **Integration role**: tooling under `contrib/` for maintainers/contributors; supports PR bloat diagnostics and dependency hygiene.
- **Risks**:
  - Performs `git checkout` repeatedly; can disrupt developer state if checkout/build fails mid-run.
  - No cleanup trap; on error, branch restoration/temp cleanup may be skipped despite `set -e`.
  - Assumes clean/buildable refs and expected binary path (`bin/$command`).
  - Unquoted expansions in several places (`$1`, `$expr`, `${build_tags[*]}`) may be brittle with unusual values.
  - No guard for missing/invalid subcommand (`args[0]`).
- **Study notes**:
  - Script is intentionally thin; behavior/accuracy mostly derives from `goda`.
  - `podman-remote` handling is tag-based rather than separate command path, which is important for interpreting results.


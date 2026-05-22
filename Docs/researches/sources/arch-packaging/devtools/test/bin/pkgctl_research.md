# Research: sources/arch-packaging/devtools/test/bin/pkgctl

## Purpose
This Bash wrapper script ensures the `devtools` project is built before executing `pkgctl` during tests, so invocations always run against current local build artifacts instead of stale binaries.

## Important Symbols / Config
- Shebang: `#!/usr/bin/bash` (explicit Bash runtime requirement).
- Safety: `set -e` aborts on first failing command.
- `root="$(dirname -- "$(readlink -f -- "$0")")/../.."`
  - Resolves an absolute path from script location to repository root used by test tooling.
- Build step: `make -C "${root}" -j --no-print-directory --silent`
  - Forces a full/update build each invocation.
- Runtime environment exports:
  - `PATH="${root}/build/bin:${PATH}"` prioritizes built binaries.
  - `_DEVTOOLS_LIBRARY_DIR="${root}/build"` points `pkgctl` to matching built libraries.
- Exec target: `"${root}/build/bin/pkgctl" "$@"` forwards all CLI args unchanged.

## Dependencies
- System tools: `/usr/bin/bash`, `readlink`, `dirname`, `make`.
- Project artifacts: `build/bin/pkgctl` and build outputs under `build/`.
- Project build system correctness at `${root}`.

## Integration Role
- Lives in `test/bin`, acting as a deterministic test shim.
- Bridges test invocation to local build graph and runtime paths.
- Helps keep tests aligned with latest source changes by rebuilding before run.

## Risks
- Performance risk: rebuild on every call can be expensive in tight test loops.
- Portability risk: `readlink -f` behavior can vary across platforms/environments.
- Hard failure behavior: with `set -e`, transient build issues stop all invocations.
- Coupling risk: assumes expected build layout (`build/bin/pkgctl`, libraries in `build/`).

## Study Notes
- This script favors correctness/freshness over speed.
- `_DEVTOOLS_LIBRARY_DIR` suggests `pkgctl` relies on dynamically located internal libraries.
- Argument passthrough (`"$@"`) makes wrapper transparent at CLI surface.

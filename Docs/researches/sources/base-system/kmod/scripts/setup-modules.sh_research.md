# Research: sources/base-system/kmod/scripts/setup-modules.sh

Source group: `group-003483-980bd6aa9daf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/kmod/scripts/build-scdoc.sh`

- **Purpose**: Thin wrapper to generate scdoc output from one or more input files after applying a caller-provided `sed` transform.
- **Important symbols/config**:
  - `SCDOC=$1`: scdoc executable/path.
  - `SED_PATTERN=$1`: raw `sed -e` expression from caller.
  - `INPUT=$*`: remaining args treated as input file list.
  - `set -euo pipefail`: fail fast on errors/unset vars/pipeline failures.
- **Dependencies**: `bash`, `sed`, scdoc binary.
- **Integration role**: Build helper used by docs/manpage generation; lets build system rewrite paths/text before passing to scdoc.
- **Risks**:
  - Unquoted `$SED_PATTERN` and `$INPUT` rely on trusted caller; whitespace/globbing/injection issues if inputs are not controlled.
  - `$*` flattens argument boundaries.
- **Study notes**:
  - Check where this script is invoked (likely Meson/Make) to confirm argument safety assumptions.
  - If hardening is desired, prefer arrays/quoted expansions.

## `sources/base-system/kmod/scripts/sanitizer-env.sh`

- **Purpose**: Sourceable script that discovers ASan runtime library and appends it to `LD_PRELOAD` for sanitizer-enabled test/debug runs.
- **Important symbols/config**:
  - Compiler detection via `CC` pattern (`*gcc*`, `*clang*`).
  - Library probes: `libasan.so`, `libclang_rt.asan.so`, fallback `libclang_rt.asan-x86_64.so`.
  - Special handling if resolved file is a wrapper script (grep/sed extracting `INPUT (...)`).
  - Exports updated `LD_PRELOAD`; intentionally does **not** set `-euo pipefail` because it is sourced.
- **Dependencies**: `bash`, compiler driver (`gcc`/`clang`), `grep`, `sed`, runtime sanitizer packages.
- **Integration role**: Developer/test environment bootstrap; enables sanitizer instrumentation across subsequent process launches.
- **Risks**:
  - Pattern match on `CC` is heuristic (wrappers like `ccache clang` may mis-detect).
  - Wrapper-script parsing is distro-specific and brittle.
  - Global `LD_PRELOAD` can destabilize unrelated commands, as script warns.
- **Study notes**:
  - Verify behavior in shells other than bash is out of scope.
  - Confirm modern clang runtime naming across architectures if used beyond x86_64.

## `sources/base-system/kmod/scripts/setup-modules.sh`

- **Purpose**: Prepare a module build playground and compile test kernel modules.
- **Important symbols/config**:
  - Inputs: `SRCDIR`, `MODULE_PLAYGROUND`.
  - Copies `$SRCDIR/$MODULE_PLAYGROUND/*` into local playground.
  - `MAKEFLAGS` defaults to `-j$(nproc)` if unset.
  - Build command: `"${MAKE-make}" -C "$PWD/$MODULE_PLAYGROUND" modules`.
- **Dependencies**: `bash`, `cp`, `make` (or `MAKE` override), kernel-module-capable Makefile tree, `nproc`.
- **Integration role**: Early test fixture setup; produces `.ko` artifacts consumed by rootfs assembly script.
- **Risks**:
  - Assumes source subdir exists and non-empty; glob failure will abort under `set -e`.
  - Parallel build default may be too aggressive on constrained CI.
- **Study notes**:
  - Trace which Makefile defines `modules` target in playground to understand expected compiler/toolchain coupling.

## `sources/base-system/kmod/scripts/setup-rootfs.sh`

- **Purpose**: Build a test root filesystem tree from pristine fixture + compiled modules, then mutate it to cover many kmod/depmod/modprobe test scenarios.
- **Important symbols/config**:
  - Positional args: `ROOTFS_PRISTINE`, `ROOTFS`, `MODULE_PLAYGROUND`, `CONFIG_H`, `SYSCONFDIR`, `MODULE_DIRECTORY`.
  - `create_rootfs()`:
    - Recreates rootfs from pristine copy.
    - Rewrites `/lib/modules` paths when `MODULE_DIRECTORY` differs.
    - Moves module-version dirs to alternate module root.
    - Relocates `etc` to custom `SYSCONFDIR` when needed.
  - `feature_enabled()` checks `KMOD_FEATURES` in `CONFIG_H` for `ZLIB`/`XZ`/`ZSTD`.
  - Large associative `map` defines destination test paths -> source module artifact names.
  - Arrays define modules to compress (`gzip/xz/zstd`) and modules to append dummy signatures (`sha1/sha256/pkcs7`).
  - Final marker: `touch testsuite/stamp-rootfs`.
- **Dependencies**: `bash` (associative arrays), `cp`, `find`, `sed`, `install`, `gzip`, `xz`, `zstd`, module artifacts + dummy signature files.
- **Integration role**: Central fixture synthesizer for test suite realism (search order, loops, external modules, weakdeps, signatures, compressed modules, alternate dirs).
- **Risks**:
  - Very high coupling to exact test-path conventions; small path changes can silently break many tests.
  - `feature_enabled` uses grep-on-header string matching; format drift in `CONFIG_H` may mis-detect features.
  - Broad `rm -rf "$ROOTFS"` is destructive if arg is wrong.
  - Path rewrite/move logic may be fragile for unexpected directory depths.
- **Study notes**:
  - Treat `map` as authoritative test matrix; consider generating/validating it to reduce manual drift.
  - `stamp-rootfs` likely gates incremental test rebuilds; inspect surrounding build rules for dependency correctness.

## `sources/base-system/kmod/scripts/test-gtkdoc.sh`

- **Purpose**: Post-process gtk-doc output and fail with count of documentation issues.
- **Important symbols/config**:
  - `err` counter accumulates warnings.
  - `warn()` increments `err`, prints message and full referenced file content.
  - Checks:
    - `libkmod-undocumented.txt` must contain `100%`.
    - `libkmod-unused.txt` must have zero lines.
  - Exits with `err`.
- **Dependencies**: `bash`, `grep`, `wc`, generated gtk-doc report files.
- **Integration role**: Documentation quality gate in CI/build; enforces API coverage and section-index completeness.
- **Risks**:
  - `grep '100%'` is format-sensitive; report wording changes could cause false failures.
  - Exits nonzero for each category found, but not per-item granularity.
- **Study notes**:
  - Useful to map this to doc generation target to see where these two report files originate and what tool versions alter their format.


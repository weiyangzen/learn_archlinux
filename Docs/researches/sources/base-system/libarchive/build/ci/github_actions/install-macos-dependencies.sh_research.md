# Research: sources/base-system/libarchive/build/ci/github_actions/install-macos-dependencies.sh

Source group: `group-003600-3473b1c43622`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/build/ci/github_actions/ci.cmd`

**Purpose**
- Windows CI driver for libarchive in GitHub Actions.
- Supports two backends via `BE`: `mingw-gcc` and `msvc`.
- Implements staged pipeline commands: `deplibs`, `configure`, `build`, `test`, `install`, `artifact`.

**Important symbols / configuration**
- Version pins:
  - `ZLIB_VERSION=1.3`
  - `BZIP2_VERSION=1ea1ac...` (commit SHA archive)
  - `XZ_VERSION=5.6.3`
  - `ZSTD_VERSION` conditional: `1.5.5` for MSVC, `1.5.6` otherwise (explicit bug workaround comment).
- Backend gate:
  - Fails fast unless `BE` is `mingw-gcc` or `msvc`.
- Toolchain path handling:
  - Custom `MINGWPATH` assigned and injected for MinGW branches.
- Hardcoded install/link paths in `configure`:
  - Uses `C:/Program Files (x86)/{zlib,bzip2,xz,zstd}` include/lib locations.
  - Distinct static library filenames per backend (`.a` vs `.lib`).

**Dependencies**
- External tools: `curl`, `tar.exe`, `cmake`, `mingw32-make` (MinGW), Visual Studio 2022 generator (MSVC).
- Source deps downloaded from GitHub archives:
  - `libarchive/zlib`, `libarchive/bzip2`, `libarchive/xz`, `facebook/zstd`.
- Runtime assumptions: Windows host with fixed tool install locations and write access.

**Integration role**
- Central orchestration script for Windows CI job phases.
- Builds and installs third-party compression libs first, then configures/builds/tests libarchive against those static deps.
- Produces install verification (`bsdtar --version`) and optional ZIP artifact (`libarchive.zip`).

**Risks / fragility**
- Hardcoded paths and generators can break on runner image/toolchain changes.
- Mixed `%1` vs `%1%` style is tolerated in `cmd`, but inconsistent and error-prone for maintenance.
- Dependency pins may age; only zstd has documented conditional pin rationale.
- Some tests are intentionally skipped/commented (`bzip2` tests; `SKIP_TEST_SPARSE=1`), reducing CI coverage.
- `brew`-style reproducibility equivalent is absent; Windows dependency installation behavior depends on environment state.

**Study notes**
- Pipeline semantics are command-argument driven rather than separate scripts; CI YAML likely calls this file multiple times with different first args.
- The script prefers static linking of dependency libs in configure stage.
- Good target for future hardening: parameterize install prefixes/tool paths and centralize duplicated backend blocks.

---

### `sources/base-system/libarchive/build/ci/github_actions/install-macos-dependencies.sh`

**Purpose**
- macOS CI dependency bootstrap for libarchive builds.

**Important symbols / configuration**
- `set -eux`: fail fast, print commands, treat unset vars as errors.
- Explicitly uninstalls `cmake` first as a workaround for a “local/pinned tap” issue.
- Installs build and codec/tool deps via Homebrew in one command.

**Dependencies**
- Homebrew packages:
  - Build tooling: `autoconf`, `automake`, `libtool`, `pkg-config`, `cmake`
  - Compression/libs: `xz`, `lz4`, `zstd`
  - Other libs: `libxml2`, `openssl`
- Requires functional Homebrew environment and network access.

**Integration role**
- Pre-build CI setup step for macOS runners.
- Ensures required toolchain/libs are present before configure/build/test jobs.

**Risks / fragility**
- `brew uninstall cmake` may fail if `cmake` is absent unless runner state guarantees presence.
- Commented-out `brew update/upgrade` improves speed but may reduce determinism/security patch freshness.
- No explicit version pinning; package set can drift with Homebrew updates.

**Study notes**
- Script intentionally trades strict reproducibility for CI speed/simplicity.
- The cmake uninstall indicates prior runner/tap conflict history; useful clue if macOS CI failures recur around CMake resolution.


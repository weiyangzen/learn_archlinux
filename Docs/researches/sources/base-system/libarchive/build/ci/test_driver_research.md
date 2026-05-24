# Research: sources/base-system/libarchive/build/ci/test_driver

Source group: `group-003598-810c48f2d7a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/build/ci/build.sh`

**Purpose**
- CI orchestration script for libarchive build/test lifecycle.
- Supports both build systems (`autotools`, `cmake`) and optional crypto backend selection.

**Important Symbols / Configuration**
- Core env/config knobs: `BS`/`BUILD_SYSTEM`, `CRYPTO`, `BUILDDIR`, `SRCDIR`, `CONFIGURE_ARGS`, `CMAKE_ARGS`, `MAKE_ARGS`, `DEBUG`.
- CLI actions (`-a`): `autogen`, `configure`, `build`, `test`, `install`, `distcheck`, `artifact`, `dist-artifact`.
- Crypto mapping:
  - `mbedtls` => disables OpenSSL, enables mbedtls in both CMake and Autotools args.
  - `nettle` => disables OpenSSL, enables nettle.
- Default actions when none provided: `autogen configure build test install`.
- Debug mode appends `-g -fsanitize=address` to `CFLAGS`.
- Homebrew include/lib auto-injection via `/opt/homebrew/{include,lib}` checks.

**Dependencies**
- Tooling: POSIX `sh`, `make`, `cmake`, `tar`, `find`, `cat`, `ls`.
- Project scripts/files: `build/autogen.sh`, `configure`, `build/version`, `build/ci/test_driver`.
- Build outputs expected for install verification: `./usr/local/bin/bsdtar`.

**Integration Role**
- Central CI entrypoint that normalizes platform/toolchain differences and produces:
  - test logs (including temp test logs),
  - install tree under `destdir`,
  - distributable artifacts (`libarchive.tar.xz`, `libarchive-dist.tar`).
- Couples autotools test invocation to custom `LOG_DRIVER` (`test_driver`) for consistent result formatting.

**Risks / Caveats**
- `set -e` plus manual `RET` assignment is redundant and can obscure where failure exits actually occur.
- Unquoted `find ${TMPDIR:-/tmp}` and some argument expansions can be fragile with spaces.
- Assumes install path layout contains `usr/local/bin/bsdtar`; nonstandard prefix could fail post-install check.
- Crypto option handling only modifies args for `mbedtls`/`nettle`; `openssl` is implicit default and not explicitly validated beyond option parsing.
- macOS Homebrew flag injection is path-based, may unintentionally alter builds on mixed toolchains.

**Study Notes**
- Good file to understand CI matrix dimensions (build system + crypto provider + action pipeline).
- Artifact steps are separate actions; pipeline users must include `install` before `artifact`.
- `distcheck` path includes additional log collection on failure, useful for triage behavior comparison vs regular `test`.

---

### `sources/base-system/libarchive/build/ci/test_driver`

**Purpose**
- Automake-origin test wrapper that executes one test script, captures output/exit status, classifies result, and writes both human (`.log`) and machine (`.trs`) records.

**Important Symbols / Configuration**
- Mandatory args: `--test-name`, `--log-file`, `--trs-file`.
- Behavior toggles:
  - `--expect-failure={yes|no}`
  - `--color-tests={yes|no}`
  - `--enable-hard-errors={yes|no}` (maps exit `99` to failure `1` when disabled).
- Result mapping logic (`case $tweaked_estatus:$expect_failure`):
  - `PASS`, `FAIL`, `XFAIL`, `XPASS`, `SKIP`, `ERROR`.
- Trap cleanup path removes partial log/trs on signals (`HUP`, `INT`, `PIPE`, `TERM`).

**Dependencies**
- Shell utilities: `tee`, `cat`, standard POSIX shell features.
- Consumed by Automake test harness via `LOG_DRIVER` (in this repo wired from `build.sh`).

**Integration Role**
- Provides deterministic test outcome semantics for CI and Automake metadata consumers.
- Writes `.trs` keys (`:test-result:`, `:recheck:`, `:copy-in-global-log:`) used by higher-level test reporting/recheck workflows.
- Appends final status line to `.log`, enabling quick diagnosis without opening `.trs`.

**Risks / Caveats**
- Uses temp status file `$log_file.s`; concurrent collisions are unlikely if log paths are unique, but relies on harness discipline.
- Quoting is limited in a few places (e.g., redirection/expansion), so unusual paths with spaces may misbehave.
- ANSI color escape literals are embedded directly; terminal compatibility depends on caller environment.
- `set -u` improves safety but makes malformed invocation fail hard.

**Study Notes**
- This is mostly upstream Automake infrastructure, not libarchive-specific logic.
- Key local relevance: `build.sh` explicitly sets this as autotools `LOG_DRIVER`, so understanding result tags here explains CI test summaries.


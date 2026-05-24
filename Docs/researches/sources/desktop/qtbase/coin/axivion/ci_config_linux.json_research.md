# Research: sources/desktop/qtbase/coin/axivion/ci_config_linux.json

Source group: `group-013367-8dc2f65295a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/coin/axivion/ci_config_linux.json`

**Purpose**
- Axivion CI project config for Linux analysis runs, defining how build artifacts are fed into analysis (notably linker-level IR inputs).

**Important symbols / configuration**
- `Project.BuildSystemIntegration.child_order = ["LinkLibraries"]`: forces/links analysis phase order.
- `Project.LinkLibraries`:
  - `_active: true`: enables this step.
  - `_copy_from: "AxivionLinker"`: inherits baseline linker integration template.
  - `input_files: ["$(splitpath:TARGET_NAME)"]`: primary analyzed target(s), driven by env var.
  - `plugin_files: ["$(splitpath:PLUGINS)"]`: optional plugin IR inputs, env-driven.
  - `ir: "$(env:IRNAME)"`: output IR bundle path/name from env.
- Metadata:
  - `_Format: "1.0"`, `_Version: "7.6.2"`, `_VersionNum: [7,6,2,12725]` pin expected config schema/tool version family.

**Dependencies**
- Requires Axivion/Bauhaus variable expansion support (`$(env:...)`, `$(splitpath:...)`).
- Relies on runtime environment variables (`TARGET_NAME`, `PLUGINS`, `IRNAME`) set externally.

**Integration role**
- Acts as the static template consumed by `axivion_ci` runs; dynamic per-module behavior is injected via exported env vars from the launcher script.

**Risks**
- If env vars are missing/malformed, analysis may run with empty inputs or wrong targets.
- Strong coupling to Axivion config/version semantics; upgrades may require schema adjustments.

**Study notes**
- This file is intentionally minimal; most logic lives in `start_analysis.sh`.
- `splitpath` suggests colon-separated list handling, matching script’s `PLUGINS` formatting.

---

## `sources/desktop/qtbase/coin/axivion/start_analysis.sh`

**Purpose**
- End-to-end CI driver that prepares Axivion tooling, performs an instrumented Qt build, derives include filters, and runs per-module static/security analysis.

**Important symbols / configuration**
- Toolchain/bootstrap:
  - `setup.sh --non-interactive`, `PATH` prepended with Bauhaus bin.
  - `BAUHAUS_CONFIG` set to script directory.
  - `AXIVION_VERSION_NAME=$(git rev-parse HEAD)` ties analysis to commit SHA.
  - `CAFECC_BASEPATH=/home/qt/work/qt/$TESTED_MODULE_COIN`.
  - `gccsetup --cc gcc --cxx g++ --config "$BAUHAUS_CONFIG"`.
- Build step (instrumented):
  - `COMPILE_ONLY=1` + Axivion CMake toolchain/hook files.
  - `cmake ... -B build -S . --fresh` then `cmake --build build -j4`.
- Security-focused include filter:
  - `MAGIC="Qt-Security score:critical"`.
  - `INCLUDE_FILES` built from `grep -rl "$MAGIC" src`, colon-separated.
- Per-module analysis loop (`for MODULE in ...`):
  - Sets `MODULE`, `TARGET_NAME`, `IRNAME`, optional `PLUGINS`, `EXCLUDE_FILES`, `PACKAGE`.
  - Calls `axivion_ci "$@"` once per module.

**Dependencies**
- External commands/tools: `git`, `gccsetup`, `cmake`, `ninja`, `grep`, `axivion_ci`, Bauhaus suite.
- Expects Qt build tree layout and generated `*.so.ir` files under `build/lib` and `build/plugins`.
- Depends on CI env var `TESTED_MODULE_COIN`.

**Integration role**
- Primary orchestrator connecting Qt’s COIN CI environment, Axivion instrumentation, and module-specific analysis configuration expected by `ci_config_linux.json`.
- Exports env vars consumed by Axivion config (`IRNAME`, `TARGET_NAME`, `PLUGINS`) and likely by downstream analysis policies (`EXCLUDE_FILES`, `INCLUDE_FILES`, `PACKAGE`).

**Risks**
- No strict shell safety flags (`set -euo pipefail`), so partial failures may proceed silently.
- Hardcoded absolute paths (`/home/qt/...`) reduce portability.
- `grep -rl` with command substitution can produce empty `INCLUDE_FILES` without explicit warning.
- Wildcard-based `TARGET_NAME`/`PLUGINS` may mismatch if build artifacts differ (naming/versioning changes).
- Module exclusion patterns are manual and could drift from source tree changes, affecting analysis coverage.

**Study notes**
- Clear split: build once, analyze many modules with tailored scope.
- `PACKAGE` classification (`Essentials` vs `Add-ons`) appears for reporting/grouping rather than build behavior.
- `axivion_ci "$@"` allows caller-provided extra args, so upstream CI job parameters can alter run mode without editing script.


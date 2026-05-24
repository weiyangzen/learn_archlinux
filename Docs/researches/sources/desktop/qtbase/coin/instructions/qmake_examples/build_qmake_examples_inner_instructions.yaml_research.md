# Research: sources/desktop/qtbase/coin/instructions/qmake_examples/build_qmake_examples_inner_instructions.yaml

Source group: `group-013371-2b8c1727e20e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/coin/instructions/qmake_examples/build_qmake_examples_inner_instructions.yaml`

**Purpose**
- Defines the full qmake-based examples build pipeline used in Qt COIN CI, including workspace setup, source-path resolution, qemu/cross env handling, qmake invocation, and make invocation.

**Important symbols / configuration**
- `{{.SourceDir}}`, `{{.BuildDir}}`, `{{.InstallDir}}`: core path anchors for source/build/install layout.
- `CALL_MAKE_ENV_PREFIX`: selected at runtime from `ENV_PREFIX` (Host) or `TARGET_ENV_PREFIX` (Target), used to prefix qmake/make commands.
- `COIN_CONFIG_TYPE`: switch for Host vs Target logic.
- `COIN_QMAKE_LOCATION`: qmake binary path used for configuring examples.
- `COIN_EXAMPLES_SOURCE_LOCATION`: populated by included helper file; platform-dependent path format.
- `QMAKE_ARGS`: initialized empty; optionally appends `CONFIG+=ccache QMAKE_CACHE_LAUNCHER_PREFIX=sccache` when `features` contains `Sccache`.
- Windows/non-Windows split for `ensure_pro_file.cmake` path (`bin` vs `libexec`) and path separators.

**Dependencies**
- Includes:
  - `qmake_examples/get_examples_source_location.yaml`
  - `coin_module_test_qemu_env_vars.yaml`
  - `qmake/call_make.yaml`
- External tools:
  - `cmake` (script mode with `-P`)
  - qmake (`COIN_QMAKE_LOCATION`)
  - make (via included `call_make.yaml`)
- Requires `ensure_pro_file.cmake` installed in expected install subdir.

**Integration role**
- This is the executable core; other wrapper YAMLs gate whether it runs.
- Bridges configuration-layer decisions (host/target, sccache, OS) into concrete command lines.
- Ensures example project root exists (`examples/examples.pro`) before qmake, preventing early configure failure.

**Risks**
- Path/layout coupling: wrong `InstallDir` subdir (`bin`/`libexec`) breaks pro-file bootstrap.
- Env-prefix correctness is critical for qemu/cross builds; wrong prefix can silently target wrong toolchain/runtime.
- `SplitAfterVariableSubstitution` implies quoting/splitting sensitivity if env values contain spaces.
- Runtime gating depends on exact `COIN_CONFIG_TYPE` values (`Host`/`Target`); unexpected value leaves prefix unset.

**Study notes**
- Verify what `coin_module_test_qemu_env_vars.yaml` exports and how it interacts with `CALL_MAKE_ENV_PREFIX`.
- Inspect `qmake/call_make.yaml` for parallelism flags, error policy, and whether it reuses the same env prefix.
- Confirm `ensure_pro_file.cmake` behavior (dummy content, overwrite semantics).

---

### `sources/desktop/qtbase/coin/instructions/qmake_examples/build_qmake_examples_instructions.yaml`

**Purpose**
- Conditional wrapper: only triggers example-building flow when CI configure arguments indicate examples should be built.

**Important symbols / configuration**
- `enable_if` uses `condition: or` across runtime env vars:
  - `CONFIGURE_ARGS` contains `QT_BUILD_EXAMPLES=ON` (qtbase host) or `-make examples` (host)
  - `TARGET_CONFIGURE_ARGS` contains `QT_BUILD_EXAMPLES=ON` (qtbase target) or `-make examples` (target)
  - `COIN_CMAKE_ARGS` contains `QT_BUILD_EXAMPLES=ON` (non-qtbase host/target)
- Includes only:
  - `qmake_examples/build_qmake_examples_inner_instructions.yaml`

**Dependencies**
- Relies entirely on upstream population of configure-argument env vars.
- Depends on inner instructions file for actual work.

**Integration role**
- Acts as policy gate to avoid unnecessary qmake example builds unless explicitly requested by build configuration.
- Normalizes mixed legacy/new signaling (`-make examples` vs `QT_BUILD_EXAMPLES=ON`) across module types and host/target modes.

**Risks**
- String-contains checks are brittle (formatting/quoting variations may miss intended enablement).
- Dual signaling paths can drift if CI standardizes on one flag but wrapper is not updated.
- False positives possible if values appear in unrelated argument substrings.

**Study notes**
- Track which pipelines still emit `-make examples` and whether it can be retired.
- Consider centralizing argument parsing to reduce repeated contains-value logic across instruction files.

---

### `sources/desktop/qtbase/coin/instructions/qmake_examples/get_examples_source_location.yaml`

**Purpose**
- Sets `COIN_EXAMPLES_SOURCE_LOCATION` to the examples directory with OS-correct path separators.

**Important symbols / configuration**
- Windows branch: `{{.SourceDir}}\\examples` under `enable_if host.os == Windows`.
- Non-Windows branch: `{{.SourceDir}}/examples` under `disable_if host.os == Windows`.

**Dependencies**
- Requires `SourceDir` template variable and `host.os` property from instruction runtime.

**Integration role**
- Small path-abstraction helper included by build logic before qmake invocation.
- Prevents duplicating OS path branching across larger instruction files.

**Risks**
- Binary OS split assumes Windows vs non-Windows is sufficient; unusual path handling layers (e.g., MSYS path translation contexts) may still need care.
- If `host.os` semantics differ from target environment in cross builds, path may reflect host filesystem assumptions.

**Study notes**
- Check whether other COIN YAMLs use a shared path-normalization helper; this file may be a candidate for consolidation.
- Validate how `COIN_EXAMPLES_SOURCE_LOCATION` is consumed when command splitting is enabled downstream.


# Research: sources/multimedia/sof/src/arch/host/configs/plugin_ipc4_defconfig

Source group: `group-025715-a7ebe1753bd4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/arch/host/configs/library_defconfig`

**Purpose**
- Host-arch SOF library build profile with IPC4 enabled and a wide DSP component set compiled in.
- Appears targeted at a static library-style build (`CONFIG_LIBRARY=y`, `CONFIG_LIBRARY_STATIC=y`) rather than a plugin `.so` packaging path.

**Important symbols / configuration**
- IPC and build mode:
  - `CONFIG_IPC_MAJOR_4=y`, `CONFIG_IPC_MAJOR_3=n`
  - `CONFIG_LIBRARY=y`, `CONFIG_LIBRARY_STATIC=y`
- Processing/component coverage is broad: SRC/ASRC, FIR/IIR/DF2T math, DRC/multiband DRC, crossover, MFCC, RTNR, STFT, tone, volume, mux/selector, module adapter, several vendor/specialized blocks (`DOLBY_DAX`, `GOOGLE_*`, `IGO_NR`, `SOUND_DOSE`, `ARIA`, etc.).
- Volume behavior options enabled:
  - `CONFIG_COMP_VOLUME_LINEAR_RAMP=y`
  - `CONFIG_COMP_VOLUME_WINDOWS_FADE=y`
- Runtime/diagnostic toggles:
  - `CONFIG_TRACEV=y`
  - `CONFIG_DEBUG_MEMORY_USAGE_SCAN=n`
  - `CONFIG_XT_RUN=y`

**Dependencies and coupling (inferred from names)**
- `CONFIG_COMP_MODULE_ADAPTER` implies dependency on module/component interface infrastructure.
- `CONFIG_COMP_SRC_IPC4_FULL_MATRIX` ties SRC behavior to IPC4 semantics.
- `CONFIG_MATH_IIR_DF2T` is likely a math backend prerequisite for IIR paths.
- Vendor/specialized components may depend on optional external code or licenses in other parts of tree (not visible here).

**Integration role**
- Likely a “max capability” baseline for host-library testing/integration where many components are available at once.
- Serves as a feature-availability contract for IPC4 host-side builds.

**Risks**
- Large enabled surface increases binary size and maintenance/test matrix.
- Disabled memory usage scan may reduce visibility into memory regressions.
- Specialized/vendor blocks can introduce portability or licensing constraints.
- Feature interactions (e.g., multiple dynamics/filters/SRC paths) can hide integration bugs until runtime topology coverage is good.

**Study notes**
- Compare against runtime topology/component registration tables to confirm all enabled symbols are actually reachable.
- Check which enabled components are guarded by additional Kconfig deps not shown here.
- Validate whether `XT_RUN` is required for host CI paths or optional.

---

## `sources/multimedia/sof/src/arch/host/configs/plugin_ipc4_defconfig`

**Purpose**
- IPC4 plugin-oriented host config focused on shared-module packaging (`CONFIG_COMP_MODULES_SO=y`, `CONFIG_COMP_MODULE_SHARED_LIBRARY_BUILD=y`) with a narrower component set than `library_defconfig`.

**Important symbols / configuration**
- Core mode:
  - `CONFIG_IPC_MAJOR_4=y`
  - `CONFIG_LIBRARY=y`
- Plugin/shared-library path:
  - `CONFIG_COMP_MODULES_SO=y`
  - `CONFIG_COMP_MODULE_SHARED_LIBRARY_BUILD=y`
  - `CONFIG_COMP_MODULE_ADAPTER=y`
- Enabled processing blocks are selective: crossover, DRC/multiband DRC, SRC(+IPC4 full matrix), MFCC, gain, mixin/mixout, windows fade.
- Explicit disables:
  - `CONFIG_IPC4_GATEWAY=n`
  - `CONFIG_COMP_DAI_GROUP=n`
  - `CONFIG_COMP_PEAK_VOL=n`
  - `CONFIG_DEBUG_MEMORY_USAGE_SCAN=n`
- Format support explicitly pinned:
  - `CONFIG_FORMAT_S16LE=y`
  - `CONFIG_FORMAT_S24LE=y`
  - `CONFIG_FORMAT_S32LE=y`

**Dependencies and coupling (inferred)**
- Shared-library build flags imply loader/ABI coupling with module host/runtime.
- `CONFIG_COMP_MIXIN_MIXOUT` and `CONFIG_COMP_MODULE_ADAPTER` suggest plugin graph integration expectations.
- Format flags indicate dependence on PCM format handling paths at IPC4 boundaries.

**Integration role**
- Likely a leaner, deployment-facing IPC4 plugin profile emphasizing modular components and ABI-stable loading rather than full built-in component breadth.
- Useful for validating module packaging and runtime compatibility in host/plugin workflows.

**Risks**
- Narrow format list may cause unsupported-format failures if upstream expects other PCM encodings.
- `IPC4_GATEWAY=n`/`DAI_GROUP=n` can break scenarios that assume gateway/DAI grouping features.
- Memory scan disabled reduces profiling/debug coverage for plugin memory behavior.
- Shared-library ABI drift is a key risk area (symbol/version mismatches).

**Study notes**
- Verify ABI/version policy for `MODULES_SO` outputs and how compatibility is enforced.
- Cross-check this defconfig against plugin loader tests and IPC4 topology expectations.
- Diff against `library_defconfig` to identify intentionally omitted components vs accidental gaps.


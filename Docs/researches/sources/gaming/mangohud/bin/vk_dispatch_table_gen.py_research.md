# Research: sources/gaming/mangohud/bin/vk_dispatch_table_gen.py

Source group: `group-017891-5b7d528651b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/mangohud/bin/gen_enum_to_str.py`

- **Purpose**: Generates Vulkan enum/bitmask string helpers plus struct-size and object-type mapping code (`out-c`, `out-h`, `out-d`) from `vk.xml`.
- **Important symbols/config**:
  - `NamedFactory`: deduplicated object registry by name.
  - `VkEnum`, `VkExtension`, `VkChainStruct`, `VkObjectType`: in-memory model for generation.
  - `compute_max_enum_name()`: derives `*_MAX_ENUM` constant names with vendor-suffix special handling.
  - Mako templates: `C_TEMPLATE`, `H_TEMPLATE`, `H_DEFINE_TEMPLATE`.
  - CLI: `--beta`, repeated `--xml`, `--out-c`, `--out-h`, `--out-d`.
- **Dependencies**:
  - Python stdlib: `argparse`, `re`, `xml.etree.ElementTree`, etc.
  - External: `mako.template.Template`.
  - Local module: `vk_extensions` (`Extension`, `filter_api`, `get_all_required`).
  - Vulkan XML schema assumptions (`enums`, `feature/require`, `extensions`, `types`).
- **Integration role**: Build-time codegen step for MangoHud/Mesa Vulkan support; outputs C headers/sources consumed by runtime Vulkan helper code.
- **Risks**:
  - Hardcoded special cases in `compute_max_enum_name()` can drift as Vulkan adds odd enum names.
  - Alias resolution relies on declaration order; unresolved aliases are deferred via `name_to_alias_list`.
  - Unknown `VkStructureType` paths in generated `vk_structure_type_size()` hit `UNREACHABLE`.
  - Guard assignment depends on platform mapping from XML and may miss unusual extension layouts.
- **Study notes**:
  - Track flow: XML parse → factories populated → sorted registries → 3 template renders.
  - Verify how `--beta` propagates through `get_all_required` to extension filtering.
  - Compare generated headers with current Vulkan SDK when debugging missing names.

---

### `sources/gaming/mangohud/bin/mangohud-setup.sh`

- **Purpose**: Installer/uninstaller wrapper for MangoHud packaged tar deployment into system paths.
- **Important symbols/config**:
  - Privilege escalation command auto-detect: `sudo` or `doas`; special `doas --` handling.
  - Distro detection from `/etc/os-release`/`/usr/lib/os-release` to choose `DEFAULTLIB` (`lib64` for Arch-like IDs, else `lib32` default).
  - Commands: `install`, `uninstall`; usage fallback.
  - Installs binaries/libs/json/man/doc and creates many compatibility symlinks under `/usr/lib/mangohud`.
- **Dependencies**:
  - System tools: `sed`, `tar`, `install`, `ln`, `rm`, shell utilities.
  - Expects `MangoHud-package.tar` colocated with script for non-root install path.
  - Requires write access to `/usr/*`.
- **Integration role**: Packaging/deployment utility outside Meson/Ninja install flow; useful for end-user/manual install scenarios.
- **Risks**:
  - `rm -rfv` operations in uninstall are destructive if paths are unexpectedly altered.
  - Symlink creation is mostly unconditional; reruns can fail or clutter output.
  - `DISTRO` extraction is broad (`ID`/`ID_LIKE`), may mis-detect edge distributions.
  - Leaves unpacked `./usr` tree intentionally; can cause confusion on repeated runs.
- **Study notes**:
  - Read privilege handoff path: non-root extracts tar then `exec`s root reinstall.
  - Validate behavior on distros without `sudo`/`doas`.
  - Check compatibility links against target distro loader search rules.

---

### `sources/gaming/mangohud/bin/mangohud.in`

- **Purpose**: Runtime launcher shim that enables MangoHud for a target program and conditionally manages `LD_PRELOAD`.
- **Important symbols/config**:
  - `DISABLE_LD_PRELOAD` newline list of executable names for opt-out.
  - `MANGOHUD_LIB_NAME` template-substituted path (`@ld_libdir_mangohud@libMangoHud_shim.so`).
  - Supports `--version` and no-op `--dlsym`.
  - Prevents duplicate library insertion in existing `LD_PRELOAD`.
- **Dependencies**:
  - POSIX shell and `grep`.
  - Build-time substitutions: `@version@`, `@ld_libdir_mangohud@`.
- **Integration role**: Primary CLI entrypoint users invoke (`mangohud <program>`), ensuring env setup before `exec`.
- **Risks**:
  - Disable check uses substring `grep` on full command line; can match unintended tokens.
  - `LD_PRELOAD` behavior is platform/runtime-sensitive and can conflict with launchers/sandboxes.
- **Study notes**:
  - The script always sets `MANGOHUD=1`; only preload path changes.
  - Good debugging axis: print resolved `LD_PRELOAD` and first argv in wrapper failures.

---

### `sources/gaming/mangohud/bin/mangoplot.py`

- **Purpose**: Plots heatmap-style FPS distributions from MangoHud CSV benchmark files and overlays percentile/average markers.
- **Important symbols/config**:
  - `Database`: discovers and loads `*.csv` recursively.
  - `BenchmarkFile`: parses header row containing `"fps"`, lazily loads columns, typed `get()`.
  - Plot styling constants (`background_color`, `mango_cmap`, typography) and `Cursor` interaction.
  - Filters out benchmarks with `<10000` samples; computes 0.1%, 1%, 50%, average.
- **Dependencies**:
  - External libs: `numpy`, `matplotlib` (GUI backend required), font availability (`Lato` preferred).
  - Python stdlib: `argparse`, `csv`, `pathlib`, typing.
  - CSV expected to contain an `fps` column.
- **Integration role**: Analysis/visualization tool installed as `mangoplot` for post-run benchmark interpretation.
- **Risks**:
  - `BenchmarkFile.__lt__` contains duplicated condition (`stem.startswith(other_stem)` twice), likely sorting bug.
  - `Database.load_from_folder` swallows all exceptions (`except Exception: pass`), hiding parse/data issues.
  - `get()` integer-index path uses `self.columns[col]` without converting `col` string to int.
  - Heuristic `"fps"` header scan (first 100 lines) may miss unconventional CSV formats.
  - Outliers >1000 FPS are silently omitted from distributions (printed warning only).
- **Study notes**:
  - Start from `main()` data pipeline: validate folder → load DB → per-file stats → padded distributions → `imshow`.
  - For reliability work, tighten exception handling and type conversion in `get()` first.
  - Verify performance on very large CSV sets due to full in-memory column storage.

---

### `sources/gaming/mangohud/bin/meson.build`

- **Purpose**: Meson install rule for `mangoplot.py` as executable `mangoplot`.
- **Important symbols/config**:
  - `install_data(..., rename: 'mangoplot', install_mode: 'rwxr-xr-x')`.
  - Comment documents runtime dependencies (`matplotlib` + GUI backend such as PyQt5).
- **Dependencies**: Meson build system; runtime Python deps are not enforced here.
- **Integration role**: Hooks plotting script into package install under `bindir`.
- **Risks**:
  - Dependency note is comment-only; missing runtime packages fail at execution time, not build time.
- **Study notes**:
  - Check broader project packaging manifests for explicit Python dependency declarations.

---

### `sources/gaming/mangohud/bin/vk_dispatch_table_gen.py`

- **Purpose**: Generates Vulkan dispatch-table headers/sources, including function-pointer loading, compaction, lookup-by-name hash maps, and extension/core gating helpers.
- **Important symbols/config**:
  - Templates: `TEMPLATE_H`, `TEMPLATE_C` define generated structs/functions.
  - `StringIntMap` + `StringIntMapEntry`: static hash-table builder (LCG hash with `PRIME_FACTOR=5024183`, `PRIME_STEP=19`).
  - Entrypoint partition: instance / physical-device / device.
  - CLI: `--beta`, repeated `--xml`, optional `--out-c`, `--out-h`.
- **Dependencies**:
  - Local: `vk_entrypoints.get_entrypoints_from_xml`.
  - External: `mako`.
  - Generated C relies on Vulkan headers and Mesa macros (`UNREACHABLE`, `ARRAY_SIZE`).
- **Integration role**: Core build-time generator for Vulkan procedure dispatch and `vkGet*ProcAddr` name resolution in MangoHud/Mesa path.
- **Risks**:
  - Generated compaction tables assume entrypoint counts within asserted bounds.
  - Hash-table probing is open-addressed; generation must remain collision-safe under current sizing heuristic.
  - Guarded/aliased entrypoint handling is complex; regressions can cause missing function pointers at runtime.
  - MSVC stub detection path adds platform-specific complexity.
- **Study notes**:
  - Read in order: parse entrypoints → classify → assign table indices → bake string maps → render templates.
  - Validate generated lookup and enablement (`*_get_if_supported`) when extension gating bugs appear.

---

### `sources/gaming/mangohud/bin/vk_entrypoints.py`

- **Purpose**: Parses Vulkan XML commands into typed entrypoint model objects, including aliases, parameter metadata, extension/core requirements, and compile guards.
- **Important symbols/config**:
  - Models: `EntrypointBase`, `Entrypoint`, `EntrypointAlias`, `EntrypointParam`.
  - Classification helpers: `is_device_entrypoint()`, `is_physical_device_entrypoint()`.
  - `get_entrypoints()` filters by API and `required` map from `get_all_required(...)`.
- **Dependencies**:
  - Stdlib: `xml.etree.ElementTree`, `collections`.
  - Local: `vk_extensions.get_all_required`, `filter_api`.
- **Integration role**: Shared parser feeding `vk_dispatch_table_gen.py` and potentially other Vulkan code generators.
- **Risks**:
  - Device/physical-device classification depends on first parameter type convention.
  - Alias resolution assumes aliased target already present in parsed order.
  - XML schema changes (command layout/attributes) can break parsing.
- **Study notes**:
  - Requirements wiring (`core_version`, `extensions`, `guard`) is central to generated runtime gating behavior.
  - `get_entrypoints_from_xml()` concatenates across multiple XML files without dedupe safeguards at this layer.

---

### `sources/gaming/mangohud/bin/vk_extensions.py`

- **Purpose**: Vulkan extension/version utility module: parse extension metadata, required-symbol mapping, API/guard filtering, and Android whitelist policy logic.
- **Important symbols/config**:
  - `Extension`, `VkVersion`, `Requirements` classes.
  - Key functions: `get_all_exts_from_xml`, `init_exts_from_xml`, `get_all_required`, `filter_api`, `extension_order`.
  - Android policy tables: `ALLOWED_ANDROID_VERSION`, `ANDROID_EXTENSION_WHITELIST_PREFIXES`; `c_android_condition()`.
- **Dependencies**: stdlib only (`copy`, `re`, `xml.etree.ElementTree`).
- **Integration role**: Foundational metadata provider for Vulkan generators (`gen_enum_to_str.py`, `vk_entrypoints.py`, `vk_extensions_gen.py`).
- **Risks**:
  - Heavy reliance on registry naming conventions (`*_SPEC_VERSION`, alias behavior).
  - Android whitelist map is static and can lag CTS policy evolution.
  - `provisional` handling depends on `beta` string flag contract (`'true'`).
- **Study notes**:
  - `get_all_required()` is the key cross-cutting algorithm: merges core features + extension requirements + platform guards.
  - Understand alias normalization path (`get_alias`) when tracking missing required symbols.

---

### `sources/gaming/mangohud/bin/vk_extensions_gen.py`

- **Purpose**: Generates C/H extension tables (`vk_instance_extensions`, `vk_device_extensions`) and boolean extension-bitfield structs, including Android strict allowlists.
- **Important symbols/config**:
  - Templates `_TEMPLATE_H`, `_TEMPLATE_C`.
  - `gen_extensions(...)` validates extension type and renders outputs.
  - CLI: repeated `--xml`, optional `--out-c`, `--out-h`.
- **Dependencies**:
  - External: `mako`.
  - Local: `vk_extensions.get_all_exts_from_xml`, `init_exts_from_xml`.
  - Output C depends on Vulkan core headers.
- **Integration role**: Build-time generation of extension metadata consumed by dispatch/feature checks in Vulkan runtime code.
- **Risks**:
  - Multi-XML accumulation (`extensions += ...`) can duplicate entries if input overlaps.
  - Assumes every parsed extension resolves to `instance` or `device`; assertion hard-fails otherwise.
  - Android strict tables inherit risks from whitelist logic in `vk_extensions.py`.
- **Study notes**:
  - Distinguish responsibilities: this file renders tables; filtering/order/policy is centralized in `vk_extensions.py`.
  - Check generated counts/macros against runtime expectations when extension indexing bugs occur.


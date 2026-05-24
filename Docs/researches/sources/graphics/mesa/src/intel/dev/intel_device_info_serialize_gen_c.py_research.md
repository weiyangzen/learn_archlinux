# Research: sources/graphics/mesa/src/intel/dev/intel_device_info_serialize_gen_c.py

Source group: `group-021519-95485b78d3ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/dev/gen_wa_helpers.py`
- **Purpose:** Generates `intel_wa.h` and `intel_wa.c` from WA JSON definitions, including workaround IDs, stepping enums, and platform/stepping dispatch logic.
- **Important symbols/config:** `HEADER_TEMPLATE`, `IMPL_TEMPLATE`, `_PLATFORM_GFXVERS`, `macro_versions()`, `partial_gens()`, `platform_was()`, `stepping_was()`, CLI args (`wa_file`, `header_file`, `impl_file`).
- **Dependencies:** Python stdlib + `mako.template`; input schema expects `mesa_platforms` and `steppings` fields.
- **Integration role:** Feeds compile-time WA macros and runtime WA bit initialization (`intel_device_info_init_was`) used by device bring-up and feature/workaround gating.
- **Risks/study notes:** Stepping range logic compares stepping strings lexicographically; correctness depends on normalized stepping naming. Unknown platforms hard-fail generation.

## `sources/graphics/mesa/src/intel/dev/intel_debug.c`
- **Purpose:** Parses Intel debug env vars and initializes global debug flags/SIMD masks exactly once.
- **Important symbols/config:** `intel_debug` bitset, `debug_control[]`, `intel_simd`, `parse_debug_bitset()`, `process_intel_debug_variable_once()`, `intel_use_jay*()`. Env: `INTEL_DEBUG`, `INTEL_SIMD_DEBUG`, `INTEL_DEBUG_BATCH_FRAME_*`, draw/dispatch breakpoint vars, `INTEL_SHADER_DUMP_FILTER`, `INTEL_JAY`.
- **Dependencies:** `intel_debug.h`, `intel_device_info.h`, Mesa util debug helpers, `c11/threads.h` (`call_once`).
- **Integration role:** Central runtime switchboard for debug behavior across compiler/backend paths and per-stage logging/feature toggles.
- **Risks/study notes:** Unknown debug tokens are silently ignored; `use_jay` refreshed outside `call_once` (intended dynamic re-read), worth checking thread expectations.

## `sources/graphics/mesa/src/intel/dev/intel_debug.h`
- **Purpose:** Declares Intel debug flag enum, global debug state externs, SIMD control bits, and convenience macros.
- **Important symbols/config:** `enum intel_debug_flag`, `INTEL_DEBUG(flag)`, `INTEL_SIMD(type,size)`, SIMD bit defines, `INTEL_DEBUG_BVH_ANY`, `DBG(...)`.
- **Dependencies:** `shader_enums.h`, `util/bitset.h`, `util/macros.h`; Android logging path via `HAVE_ANDROID_PLATFORM`.
- **Integration role:** Shared contract for all Intel driver components to query debug behavior consistently.
- **Risks/study notes:** Enum ordering is ABI-like for env parsing tables; changes must stay synchronized with `intel_debug.c` token mappings.

## `sources/graphics/mesa/src/intel/dev/intel_device_info.c`
- **Purpose:** Core Intel GPU descriptor initialization: static SKU templates, PCI/KMD probing, topology/memory/workaround post-processing.
- **Important symbols/config:** `name_map`, many `intel_device_info_*` static configs, `intel_device_info_init_common()`, `intel_get_device_info_from_fd()`, `intel_device_info_apply_workarounds()`, `intel_device_info_wa_stepping()`. Env: `INTEL_FORCE_PROBE`, `INTEL_NO_HW`, `INTEL_STUB_GPU_JSON`, `INTEL_XE_IGNORE_EXPERIMENTAL_WARNING`.
- **Dependencies:** `intel_device_info.h`, `intel_hwconfig.h`, generated `intel_wa.h`, i915/xe/virtio backends, libdrm, Mesa util/log helpers.
- **Integration role:** Main source of truth for runtime `intel_device_info`; everything downstream (compiler, state setup, memory policy, WA checks) depends on this object.
- **Risks/study notes:** Very high coupling; small field changes can impact scratch sizing, URB limits, and shader limits. Force-probe parsing and hwconfig overrides are critical paths for bring-up/new platforms.

## `sources/graphics/mesa/src/intel/dev/intel_device_info.h`
- **Purpose:** Public API/helpers around `intel_device_info`, platform classification, topology helpers, WA predicate macro, and capability queries.
- **Important symbols/config:** platform range macros (`intel_device_info_is_*`), topology inline helpers, `intel_needs_workaround(...)`, `GFX_IP_VER`, `intel_has_extended_bindless()`, `intel_indirect_ubos_use_sampler()`.
- **Dependencies:** generated `intel_device_info_gen.h`, `intel_wa.h`, debug/kmd headers, Mesa utility macros.
- **Integration role:** Primary include for Intel backend/compiler code to reason about hardware capabilities and active workarounds.
- **Risks/study notes:** `intel_needs_workaround` behavior differs with `GFX_VERx10` compile-time path; misuse can cause incorrect compile-time elimination.

## `sources/graphics/mesa/src/intel/dev/intel_device_info.py`
- **Purpose:** Declarative schema for generated Intel device info types/enums/defines used by C codegen.
- **Important symbols/config:** meta classes `Define`, `Enum`, `Struct`, `Member`; registries `TYPES`, `TYPES_BY_NAME`; full `intel_device_info` struct declaration with `compiler_field`/`ray_tracing_field` tags.
- **Dependencies:** Python stdlib (`textwrap.dedent`); consumed by generation scripts.
- **Integration role:** Single schema source for generated headers/serializers, reducing hand-maintenance drift.
- **Risks/study notes:** Field order/type changes ripple into serialization compatibility and cache hashing logic; tags affect compiler cache semantics.

## `sources/graphics/mesa/src/intel/dev/intel_device_info_gen_h.py`
- **Purpose:** Generates `intel_device_info_gen.h` from schema in `intel_device_info.py`.
- **Important symbols/config:** template with enum/struct rendering, `format_enum_value()`, `format_define()`, `format_struct_member()`, auto-add of `workarounds` bitset in `intel_device_info`.
- **Dependencies:** `mako`, schema module imports.
- **Integration role:** Produces the concrete C declarations consumed across Intel dev code.
- **Risks/study notes:** Formatting helpers encode grouping semantics (platform `_START/_END` sentinels); generator/script mismatch can silently break compile expectations.

## `sources/graphics/mesa/src/intel/dev/intel_device_info_override_test.c`
- **Purpose:** Runtime test that enumerates DRM render nodes, loads `intel_device_info`, and verifies expected `verx10` plus invariants.
- **Important symbols/config:** CLI arg `verx10_number`, calls `intel_get_device_info_from_fd()`, `verify_device_info()`, checks render prefetch > 0.
- **Dependencies:** libdrm enumeration (`drmGetDevices2`), `intel_device_info_test.h`.
- **Integration role:** Sanity guard for override/test setups where a specific `verx10` is expected.
- **Risks/study notes:** Assumes discovered devices match provided expected `verx10`; multi-GPU systems can make this fragile unless test environment is controlled.

## `sources/graphics/mesa/src/intel/dev/intel_device_info_serialize.h`
- **Purpose:** Declares JSON load/dump API for `intel_device_info`.
- **Important symbols/config:** `intel_device_info_from_json(path, devinfo)`, `intel_device_info_dump_json(devinfo)`.
- **Dependencies:** `parson` JSON library, `intel_device_info.h`.
- **Integration role:** Enables stub/offline workflows and persistence/transport of device info snapshots.
- **Risks/study notes:** Compatibility relies on generated type checksum enforcement in implementation.

## `sources/graphics/mesa/src/intel/dev/intel_device_info_serialize_gen_c.py`
- **Purpose:** Generates C serializer/deserializer for all declared Intel device-info-related enums/structs.
- **Important symbols/config:** recursive `declaration_checksum()`, generated `dump_*` / `load_*`, embedded `devinfo_type_blake3` string (actually SHA-1 digest content).
- **Dependencies:** `mako`, `hashlib`, schema module (`TYPES`, `TYPES_BY_NAME`).
- **Integration role:** Keeps JSON serialization aligned with schema automatically and rejects incompatible JSON layouts.
- **Risks/study notes:** Label/name says “blake3” but hash is SHA-1; semantic mismatch is confusing for maintainers though functionally still a version stamp.

## `sources/graphics/mesa/src/intel/dev/intel_device_info_test.c`
- **Purpose:** Exhaustive-ish PCI-ID table test: force probe each known chipset and validate resulting devinfo invariants.
- **Important symbols/config:** pulls IDs from `iris_pci_ids.h` and `crocus_pci_ids.h`; sets `INTEL_FORCE_PROBE`; calls `verify_device_info()`.
- **Dependencies:** `intel_device_info.h`, `intel_device_info_test.h`, option-setting utility API.
- **Integration role:** Regression check that static chipset tables map to internally consistent descriptors.
- **Risks/study notes:** Depends on curated PCI include lists; new IDs require updates to keep coverage current.

## `sources/graphics/mesa/src/intel/dev/intel_device_info_test.h`
- **Purpose:** Shared assertion-based validator for `intel_device_info` structural consistency.
- **Important symbols/config:** `verify_device_info()` checks version coherence, topology bounds, slice/subslice/EU mask consistency, nonzero key capacities.
- **Dependencies:** `intel_device_info.h`, assertions.
- **Integration role:** Reused by multiple tests as a compact invariant oracle.
- **Risks/study notes:** Assertions encode assumptions that may need revisiting with future topology formats (especially fused/non-uniform designs).

## `sources/graphics/mesa/src/intel/dev/intel_hwconfig.c`
- **Purpose:** Parses and applies hardware KLV config tables from kernel backends (i915/xe) into `intel_device_info`.
- **Important symbols/config:** `intel_hwconfig_is_required()`, `process_hwconfig_table()`, `process_hwconfig_item()`, `late_apply_hwconfig()`, `intel_check_hwconfig_items()`, `CALC_TOPOLOGY_LAYOUT_VERX10`.
- **Dependencies:** `intel_hwconfig_types.h` key enums, `intel_device_info.h`, i915/xe query helpers, WA checks for known mismatches.
- **Integration role:** Runtime correction/override layer for platform properties, especially required on `verx10 >= 125`.
- **Risks/study notes:** Conditional apply/check behavior is subtle; wrong thresholds can leave stale static values or mis-apply topology math.

## `sources/graphics/mesa/src/intel/dev/intel_hwconfig.h`
- **Purpose:** Public interface for hwconfig table processing/inspection.
- **Important symbols/config:** `intel_hwconfig_process_table()`, `intel_check_hwconfig_items()`, `intel_get_and_print_hwconfig_table()`, `intel_hwconfig_is_required()`.
- **Dependencies:** forward `intel_device_info`.
- **Integration role:** Small API boundary between core devinfo init and backend hwconfig retrieval/validation tools.
- **Risks/study notes:** Header guard comment typo (`INTEL_DEVICE_INFO_H`) is cosmetic but slightly misleading.

## `sources/graphics/mesa/src/intel/dev/intel_hwconfig_types.h`
- **Purpose:** Canonical enum definitions for Intel hwconfig KLV keys and related value classes (memory/cache types).
- **Important symbols/config:** `enum intel_hwconfig` keys `1..83`, memory/cache subtype enums.
- **Dependencies:** None beyond C headers; consumed by hwconfig parser and backend query code.
- **Integration role:** Shared protocol contract for decoding kernel-provided hwconfig payloads.
- **Risks/study notes:** Key numbering is protocol-sensitive; renumbering would break ABI interpretation.

## `sources/graphics/mesa/src/intel/dev/intel_kmd.c`
- **Purpose:** Detects kernel mode driver type (i915 vs xe) from DRM fd.
- **Important symbols/config:** `intel_get_kmd_type(fd)`, `drmGetVersion()`, virtio special-case routing to i915 type.
- **Dependencies:** libdrm, virtio helper (`is_intel_virtio_fd`), `intel_kmd.h`.
- **Integration role:** Early branching point selecting backend-specific query paths in device initialization.
- **Risks/study notes:** Relies on DRM driver name strings; new naming conventions would require updates.

## `sources/graphics/mesa/src/intel/dev/intel_kmd.h`
- **Purpose:** Declares KMD type enum and detection API.
- **Important symbols/config:** `enum intel_kmd_type` (`INVALID`, `I915`, `XE`, `STUB`, `LAST`), `intel_get_kmd_type()`.
- **Dependencies:** None significant.
- **Integration role:** Shared type used throughout Intel device init and memory/query code paths.
- **Risks/study notes:** `STUB` is test-only semantic; production callers should still defensively handle unexpected `INVALID`.


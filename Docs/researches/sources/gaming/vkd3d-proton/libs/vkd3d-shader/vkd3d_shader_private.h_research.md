# Research: sources/gaming/vkd3d-proton/libs/vkd3d-shader/vkd3d_shader_private.h

Source group: `group-018335-21beb8505a13`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d-shader/checksum.c`
- **Purpose:** Computes DXBC container checksum for serialized blobs (used when emitting root-signature DXBC).
- **Important symbols/config:** `DXBC_HASHABLE_PAYLOAD_OFFSET` (20-byte skip), `vkd3d_compute_dxbc_checksum()`, MD5 state fields `md5_ctx.a/b/c/d`, custom tail handling with `num_bits` and `num_bits2`.
- **Dependencies:** `vkd3d_shader_private.h`, bundled `3rdparty/md5/md5.h`.
- **Integration role:** Called by DXBC/root-signature serializer in `dxbc.c` to fill checksum words in the DXBC header.
- **Risks:** Assumes `size > 20` via `assert`; checksum algorithm is DXBC-specific (not plain MD5 over full blob), so any “cleanup” here can silently break compatibility.
- **Study notes:** Compare against RenderDoc’s `dxbc_container.cpp` behavior when validating interop issues.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d-shader/dxbc.c`
- **Purpose:** Parses DXBC containers/chunks, extracts signatures, detects DXIL chunks, parses/serializes root signatures (`RTS0`), and converts root-signature versions 1.0/1.1/1.2.
- **Important symbols/config:**
  - Tag constants: `TAG_DXBC`, `TAG_ISGN/ISG1`, `TAG_OSGN/OSG1/OSG5`, `TAG_PCSG/PSG1`, `TAG_RTS0`, `TAG_DXIL`.
  - Core parser: `parse_dxbc()` + per-chunk handlers (`isgn_handler`, `osgn_handler`, `psgn_handler`, `dxil_handler`, `rts0_handler`).
  - Root signature parse/emit: `vkd3d_shader_parse_root_signature_raw()`, `vkd3d_shader_serialize_root_signature()`.
  - Version conversion: `vkd3d_shader_convert_root_signature()` and helpers.
- **Dependencies:** Internal alloc/log helpers from `vkd3d_shader_private.h`; checksum function from `checksum.c`; DXIL root-signature fallback via `vkd3d_shader_dxil_find_global_root_signature_subobject()` (in `dxil.c`).
- **Integration role:** Core bridge between binary DXBC/DXIL containers and in-memory VKD3D root/signature data used by compile and pipeline-layout setup.
- **Risks:**
  - DXBC checksum is intentionally ignored during parse (`WARN("Ignoring DXBC checksum.")`), so corruption detection is limited.
  - Many partial-allocation paths rely on caller cleanup discipline after errors.
  - Format parsing is offset-heavy; regressions likely if new root-signature variants appear.
- **Study notes:** Good place to trace descriptor-table layout compatibility and root-signature conversion semantics across D3D12 versions.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d-shader/dxil.c`
- **Purpose:** Main DXIL-to-SPIR-V translation orchestration through `dxil-spirv`, including descriptor remapping, option/quirk configuration, entry-point export handling, and DXIL library subobject/metadata extraction.
- **Important symbols/config:**
  - Remap pipeline: `dxil_remap_inner()`, `dxil_remap()`, plus SRV/UAV/CBV/sampler callbacks.
  - Converter options: `vkd3d_dxil_converter_set_quirks()`, `vkd3d_dxil_converter_set_options()`.
  - Compile entry points: `vkd3d_shader_compile_dxil()`, `vkd3d_shader_compile_dxil_export()`.
  - Library metadata: `vkd3d_shader_dxil_append_library_entry_points_and_subobjects()`, root-sig lookup `vkd3d_shader_dxil_find_global_root_signature_subobject()`.
- **Dependencies:** Heavy external dependency on `dxil_spirv_c.h`; Vulkan stage/types; internal shader interface structs and utility functions.
- **Integration role:** This is the actual shader backend used by `vkd3d_shader_compile_dxbc()`; emits SPIR-V + metadata and supports DXIL library workflows (RT/workgraph-related subobjects).
- **Risks:**
  - Very high control-flow complexity in binding remap and heap-lowering logic (easy to introduce descriptor mismatches).
  - `vkd3d_dxil_converter_set_quirks()` returns `bool` but contains integer error returns; this can mask failures if nonzero error codes are treated as `true`.
  - `vkd3d_dxil_converter_set_options()` dereferences `compiler_args` fields before null-guarded blocks; relies on callers always supplying non-null args.
- **Study notes:** For debugging translation bugs, inspect remap callbacks first, then exact converter options applied for the failing shader hash/export.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d-shader/meson.build`
- **Purpose:** Build definition for `vkd3d-shader` static library and dependency export.
- **Important symbols/config:** `vkd3d_shader_src` includes `checksum.c`, `dxil.c`, `dxbc.c`, `vkd3d_shader_main.c`, and bundled `3rdparty/md5/md5.c`; links `vkd3d_common_dep` and `dxil_spirv_dep`.
- **Dependencies:** Meson targets from parent project (`vkd3d_common_dep`, include dir variables, `dxil_spirv_dep`).
- **Integration role:** Ensures shader subsystem is built as static lib and re-exposed via `vkd3d_shader_dep`.
- **Risks:** Any source/dependency drift here can silently exclude core shader functionality or break linkage.
- **Study notes:** Check this first when adding new shader source files or toggling dxil-spirv features.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d-shader/vkd3d_shader_main.c`
- **Purpose:** Public-facing shader utility layer: compile entry wrapper, dump/override support, signature/root-signature API wrappers, quirk-table loading/selection, shader revision/hash utilities, SPIR-V feature metadata extraction.
- **Important symbols/config:**
  - Compile wrapper: `vkd3d_shader_compile_dxbc()` (delegates to DXIL backend).
  - Env-based tooling: `VKD3D_SHADER_DUMP_PATH`, `VKD3D_SHADER_OVERRIDE`, `VKD3D_SHADER_QUIRKS`.
  - Quirk selection: `vkd3d_shader_compile_arguments_select_quirks()`.
  - Metadata scan: `vkd3d_shader_extract_feature_meta()` (SPIR-V capabilities/execution modes/decorations).
- **Dependencies:** Private header + string/thread/platform helpers; SPIR-V enum headers.
- **Integration role:** Central API glue between consumers and lower-level `dxbc.c`/`dxil.c` internals; also key debugging surface via dump/replace features.
- **Risks:**
  - Environment toggles are cached in static booleans; runtime env changes after first call won’t be observed.
  - Feature-meta parser is lightweight/manual; future SPIR-V forms may require parser updates to avoid missing flags.
- **Study notes:** Best file to understand runtime knobs and how per-shader quirks are selected/applied.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d-shader/vkd3d_shader_private.h`
- **Purpose:** Internal header defining shared shader-internal prototypes/constants.
- **Important symbols/config:** `VKD3D_DXBC_HEADER_SIZE`, parser/compile/checksum function declarations, quirk-to-tess helper `vkd3d_shader_quirk_to_tess_factor_limit()`.
- **Dependencies:** Core internal/public headers (`vkd3d_common.h`, `vkd3d_memory.h`, `vkd3d_shader.h`, etc.).
- **Integration role:** Contract between `vkd3d_shader_main.c`, `dxbc.c`, `dxil.c`, and checksum implementation.
- **Risks:** Mismatch between declarations and implementation signatures can destabilize this subsystem quickly.
- **Study notes:** Use as the map of “what is internal but cross-file visible” before diving into implementation details.


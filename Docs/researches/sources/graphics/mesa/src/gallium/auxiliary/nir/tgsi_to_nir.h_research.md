# Research: sources/graphics/mesa/src/gallium/auxiliary/nir/tgsi_to_nir.h

Source group: `group-020989-c24681e475a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/auxiliary/nir/tgsi_to_nir.c`

- **Purpose**: Implements full TGSI-to-NIR translation for Gallium, including token parsing, semantic/resource mapping, NIR construction, post-lowering/finalization, and optional disk-cache serialization.
- **Core state (`struct ttn_compile`)**: Holds parse cursor (`token`), `nir_builder`, `tgsi_shader_info` scan results, temp/output register backing, immediates, resource variable tables (samplers/images/ssbo), UBO sizing, and capability flags read from `pipe_screen`.
- **Key translation paths**:
  - `ttn_emit_declaration`: Builds NIR vars/registers for TGSI files (inputs/outputs/temps/constants/sampler views), including special FS semantics (`FACE`, `POSITION`, `PCOORD`) and clip-distance handling.
  - `ttn_emit_instruction`: Per-opcode lowering from TGSI to NIR ALU/intrinsics/CF; uses `op_trans[]` for direct mappings and helpers for complex ops (`ttn_tex`, `ttn_txq`, `ttn_mem`, `ttn_exp/log/lit/dst`).
  - `ttn_get_src` + `ttn_src_for_file_and_index`: Central source fetch path handling direct/indirect addressing, UBO vs uniform loads, system values, swizzles, neg/abs, and 64-bit source type behavior.
  - `ttn_add_output_stores`: Defers TGSI output writes via temporaries, then emits final `store_deref` at function end (and before `RET`) to preserve writemask semantics.
- **Important configuration/capabilities**:
  - Reads `screen->caps` into flags: samplers-as-deref, FS sysval modes, integer support, TG4 component behavior.
  - Applies TGSI properties into `nir_shader::info` (FS coord origin/pixel center/depth layout, VS flags, CS workgroup fields, clip distance size, legacy math).
  - Honors `nir_shader_compiler_options` during finalization/lowering (uniform-to-UBO, lower_int64, compact arrays, lower_to_scalar, loop unroll, etc.).
- **Resource/model mapping**:
  - TGSI texture targets -> GLSL sampler dims/shadow/array (`get_texture_info`).
  - Sampler/image/SSBO variables created lazily with explicit binding and metadata bitsets.
  - Memory ops: TGSI `LOAD/STORE` lowered to SSBO or image intrinsics with qualifier propagation (`coherent/restrict/volatile/non-temporal`).
- **Optimization/finalization pipeline**:
  - `ttn_finalize_nir` runs required structural lowerings (`lower_returns`, reg intrinsics -> SSA, system values, texrect lowering, clipdistance compaction fixup, etc.).
  - If driver has `screen->finalize_nir`, it delegates; otherwise runs local `ttn_optimize_nir` pass loop.
  - Re-gathers shader info and validates.
- **Disk cache integration**:
  - `tgsi_to_nir` optionally caches serialized NIR keyed by TGSI token stream.
  - Cache blob prepends size to defend against untrusted/buggy blob-cache providers.
- **Integration role**:
  - This is the compatibility bridge for TGSI-producing frontends/drivers into modern NIR-based backends in Gallium.
  - Entry points: `tgsi_to_nir(...)` (with screen/caps/finalization/cache) and `tgsi_to_nir_noscreen(...)` (options-only path).
- **Risks / sharp edges**:
  - Many unsupported/legacy paths intentionally `abort()`/`UNREACHABLE`; malformed or unexpected TGSI can hard-fail.
  - Semantics are stage- and cap-dependent (notably FS `FACE/POSITION/PCOORD`, clip distance packing), so regressions can be subtle across drivers.
  - Output store deferral is correctness-critical around control flow/`RET`; changes here can break partial writes.
  - Complex type/bit-size handling (especially 64-bit repack/bitcast) is easy to regress.
- **Study notes**:
  - Best reading order: `tgsi_to_nir()` -> `ttn_compile_init()` -> `ttn_parse_tgsi()` -> `ttn_emit_instruction()` helpers -> `ttn_finalize_nir()`.
  - For feature debugging, focus on declaration semantics, resource var creation, and opcode-specific lowering helpers first.

## `sources/graphics/mesa/src/gallium/auxiliary/nir/tgsi_to_nir.h`

- **Purpose**: Public C interface for TGSI-to-NIR conversion.
- **Important symbols**:
  - `tgsi_to_nir(const void *tgsi_tokens, struct pipe_screen *screen, bool allow_disk_cache)`: full path using `pipe_screen` caps/options/finalization and optional disk cache.
  - `tgsi_to_nir_noscreen(const void *tgsi_tokens, const nir_shader_compiler_options *options)`: minimal path without screen integration.
- **Dependencies**: `nir_defines.h` (NIR types/options) and `pipe/p_screen.h` (Gallium screen/caps).
- **Integration role**: Stable bridge header used by Gallium components that still consume TGSI input but need NIR output.
- **Risks / notes**:
  - `noscreen` path skips cap-based behavior and final driver finalize hook; behavior can differ from normal runtime path.
  - Callers must provide valid TGSI token streams and consistent compiler options/screen lifetime.


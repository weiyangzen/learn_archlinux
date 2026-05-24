# Research: sources/graphics/mesa/src/intel/compiler/brw/brw_lower_integer_multiplication.cpp

Source group: `group-021477-b04c9d0e39bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_lower_integer_multiplication.cpp`
- **Purpose**: Lowers integer multiply forms (`MUL`, `MULH`) that are not directly/safely supported on some Intel generations into legal instruction sequences.
- **Key symbols/config**:
  - `factor_uint32()`: tries to split a 32-bit immediate into two <=16-bit factors for a 2-step multiply optimization.
  - `brw_lower_mul_dword_inst()`: handles 32-bit multiply lowering, immediate special-casing, source-modifier WA path (`Wa_1604601757`), overlap-safe temp allocation.
  - `brw_lower_mul_qword_inst()`: builds 64-bit result from partial products (`bd`, `ad`, `bc`) and adapts to `has_integer_dword_mul` / `has_64bit_int`.
  - `brw_lower_mulh_inst()`: rewrites `MULH` via `MUL`+`MACH` with required src1 handling.
- **Dependencies**: `brw_shader`, `brw_builder`, device capabilities (`ver`, `verx10`, `has_integer_dword_mul`, `has_64bit_int`), helper utilities (`subscript`, `regions_overlap`, VGRF alloc).
- **Integration role**: `brw_lower_integer_multiplication()` scans CFG, replaces logical/unsupported multiplies, removes originals, invalidates instruction/variable analysis.
- **Risks / notes**:
  - Hardware-generation branching is dense; wrong gating risks silent miscompile.
  - Immediate factoring is opportunistic only; fallback path preserves correctness.
  - Accumulator and quarter-control behavior is critical for pre-Xe hardware quirks.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_lower_logical_sends.cpp`
- **Purpose**: Central lowering from many logical IR ops (URB, FB, sampler, memory, pull constants, interpolator, RT, BTD, fences) into concrete `SHADER_OPCODE_SEND` messages with hardware descriptors/payloads.
- **Key symbols/config**:
  - `brw_transform_inst_to_send()`: canonical transform entry.
  - Descriptor helpers: `setup_surface_descriptors()`, `setup_lsc_surface_descriptors()`, `brw_lower_send_descriptors()`.
  - Major lowerers: `lower_sampler_logical_send`, `lower_lsc_memory_logical_send`, `lower_hdc_memory_logical_send`, `lower_fb_*`, `lower_urb_*`, `lower_*_fence_and_interlock`, `lower_trace_ray_logical_send`, `lower_btd_logical_send`.
  - LSC/HDC split keyed by `devinfo->has_lsc`/`ver >= 20`.
- **Dependencies**: EU/sampler/RT descriptor builders, bitpack helpers, stage-specific prog data/key/payload, many platform WAs and cache-policy selectors.
- **Integration role**:
  - `brw_lower_logical_sends()`: converts logical ops to send form.
  - `brw_lower_uniform_pull_constant_loads()`: separate path for uniform pull constants.
  - `brw_lower_send_descriptors()`: final descriptor materialization into immediate/address-reg form.
- **Risks / notes**:
  - High correctness risk area: descriptor bits, message lengths, header/ex_desc packing.
  - Helper-invocation predication and volatility/coherency flags materially affect memory semantics.
  - Multiple generation-specific WAs and message-format differences (notably Xe2+/Gfx20+) must remain consistent.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_lower_pack.cpp`
- **Purpose**: Lowers virtual pack ops into explicit MOV sequences.
- **Key symbols/config**:
  - Handles `FS_OPCODE_PACK` and `FS_OPCODE_PACK_HALF_2x16_SPLIT`.
  - Uses `_mesa_float_to_half()` for immediate half-float packing.
  - Emits `UNDEF` for full writes before expansion to improve liveness precision.
- **Dependencies**: `util/half_float.h`, builder ops (`MOV`, `subscript`), CFG walk.
- **Integration role**: small cleanup/legalization pass; removes original pack op and invalidates instruction analysis.
- **Risks / notes**:
  - Relies on partial-write/full-write tracking being accurate.
  - Immediate half conversion path must preserve expected bit encoding.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_lower_regioning.cpp`
- **Purpose**: Legalizes instruction regioning, type usage, and modifiers against hardware restrictions and WAs by inserting MOV/copy/lowering sequences.
- **Key symbols/config**:
  - Validators: `has_invalid_src_region/dst_region`, `has_invalid_*_modifiers`, `has_invalid_exec_type`, `has_invalid_conversion`.
  - Requirement calculators: `required_src/dst_byte_stride`, `required_src/dst_byte_offset`, `required_exec_type`.
  - Transformers: `brw_lower_src_modifiers`, `lower_dst_modifiers`, `lower_src_region`, `lower_dst_region`, `lower_exec_type`, `lower_src_conversion`.
  - Recursive driver: `lower_instruction()`.
- **Dependencies**: heavy `intel_device_info` capability/workaround checks, opcode semantics, register layout helpers.
- **Integration role**: broad legality pass before final codegen; called per instruction and may recursively legalize inserted copies.
- **Risks / notes**:
  - Very high complexity; regression risk in edge-case type/stride combos (BF16, sub-dword integer, indirect/64-bit paths).
  - Instruction count growth is possible due to recursive copy expansion.
  - Accumulator handling is intentionally constrained to avoid semantic breakage.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_lower_scoreboard.cpp`
- **Purpose**: For Gfx12+, reconstructs data-coherency guarantees missing in hardware register scoreboard by computing dependencies and emitting SWSB/SYNC.
- **Key symbols/config**:
  - Pipe inference: `inferred_exec_pipe()`, `inferred_sync_pipe()`.
  - Dependency model: `dependency`, `ordered_address`, merge/shadow/transport.
  - State tracking: `scoreboard` class (GRF/ARF deps).
  - Pipeline: `gather_inst_dependencies` -> `trim_implicit_dependencies` -> `allocate_inst_dependencies` -> `emit_inst_dependencies`.
- **Dependencies**: CFG + global dataflow, `ip_ranges_analysis`, SWSB enums/modes, device-specific WA logic.
- **Integration role**: late pass (`brw_lower_scoreboard`) enabled for `ver >= 12`, after RA context.
- **Risks / notes**:
  - Mis-synchronization can cause silent data hazards/hangs.
  - WA-sensitive `exec_all` handling (`Wa_1407528679`) is critical.
  - SBID allocation is simple modulo policy; correctness-focused, not always optimal for performance.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_lower_simd_width.cpp`
- **Purpose**: Splits instructions to smaller execution widths when opcode/hardware/message constraints disallow current SIMD width.
- **Key symbols/config**:
  - Decision logic: `brw_get_lowered_simd_width()` with many opcode-specific limits.
  - Splitting mechanics: `emit_unzip()` (source extraction), `emit_zip()` (destination merge/copyback), `needs_src_copy`, `needs_dst_copy`.
  - Handles sampler residency and send destination register alignment details.
- **Dependencies**: device caps, register region analysis helpers, opcode metadata (message sizes, typed memory limits, math limits).
- **Integration role**: transforms single wide op into grouped narrow clones; removes original and invalidates analyses.
- **Risks / notes**:
  - Ordering constraints matter (notably RT write low/high slot ordering, EOT only on final split).
  - Copy insertion around overlap/predication is correctness-critical.
  - Send payload/dst alignment handling is subtle for half-float and residency paths.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_lower_subgroup_ops.cpp`
- **Purpose**: Lowers subgroup-level virtual ops (reduce/scan/vote/ballot/quad swap/read channel) into concrete EU instruction sequences.
- **Key symbols/config**:
  - `brw_get_reduction_info()`: op + identity mapping across int/uint/float widths.
  - `brw_emit_scan_step()` / `brw_emit_scan()`: scan tree construction, including special 64-bit handling on platforms lacking native support.
  - Lowerers: `brw_lower_reduce`, `brw_lower_scan`, `brw_lower_vote`, `brw_lower_ballot`, `brw_lower_quad_swap`, `brw_lower_read_from_*`.
  - `brw_fill_flag()`: initializes flag bits to avoid dead-lane pollution in vote/ballot logic.
- **Dependencies**: builder primitives, subgroup invocation/live-channel ops, predicate semantics, generation-specific predicate modes (pre-Xe2 vs Xe2+).
- **Integration role**: replaces subgroup pseudo-ops before later legalization/scheduling passes.
- **Risks / notes**:
  - Flag-mask correctness is central for helper/dead-lane behavior.
  - 64-bit min/max scan path uses custom compare/move sequence; easy place for signedness bugs.
  - Dispatch-width vs API subgroup-size mismatch is explicitly guarded in read-from-channel lowering.


# Research: sources/graphics/mesa/src/vulkan/runtime/radix_sort/shaders/scatter_0_even.comp

Source group: `group-021839-2901258f20b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `bufref.h`
- **Purpose:** Abstraction layer for Vulkan GLSL buffer references and device-address arithmetic, with and without `shaderInt64`.
- **Important symbols/config:** `RS_DEVADDR`, `RS_RESTRICT`, `RS_BUFREF_DEFINE*`, `RS_BUFREF_INC*`, `RS_DISABLE_SHADER_INT64`.
- **Dependencies:** Vulkan GLSL extensions (`GL_EXT_buffer_reference2` or `..._uvec2`, explicit arithmetic types); expects helpers like `pack64`, `uaddCarry`, `umulExtended`.
- **Integration role:** Shared by all compute shaders to construct typed buffer references from push-constant device addresses and computed offsets.
- **Risks/study notes:** Many address math paths are macro-expanded; correctness depends on carry handling and consistent 32-bit/64-bit mode across host/device builds.

### `config.h`
- **Purpose:** Defines tunable pipeline constants as Vulkan specialization constants (or enum IDs in non-Vulkan mode).
- **Important symbols/config:** Workgroup sizes, subgroup log2 values, block row counts, `RS_SCATTER_NONSEQUENTIAL_DISPATCH`.
- **Dependencies:** Used by all shader stages; IDs must match host-side specialization setup.
- **Integration role:** Central performance/config contract for `fill`, `histogram`, `prefix`, `scatter`.
- **Risks/study notes:** Wrong specialization values can break implicit assumptions (subgroup/workgroup ratios, memory sizing, occupancy/perf).

### `fill.comp`
- **Purpose:** Fills ranges of dwords (padding/zeroing regions) based on indirect fill metadata.
- **Important symbols/config:** `RS_FILL_WORKGROUP_SIZE_ID`, `RS_FILL_BLOCK_ROWS`, `rs_indirect_info_fill`, `push.devaddr_info`, `push.devaddr_dwords`, `push.dword`.
- **Dependencies:** `config.h`, `bufref.h`, `push.h`; uses extended multiply for byte offset computation.
- **Integration role:** Used for padding key storage and zeroing histogram/partition-related areas before scatter phases.
- **Risks/study notes:** Assumes alignment and bounded key counts; relies on `dword_offset_*` correctness from `init.comp`.

### `histogram.comp`
- **Purpose:** Builds per-pass radix histograms from input keyvals.
- **Important symbols/config:** `RS_KEYVAL_DWORDS` (mandatory), `RS_HISTOGRAM_PASS` macro-unrolled sequence, optional `RS_HISTOGRAM_ENABLE_BITFIELD_EXTRACT`, optional `RS_HISTOGRAM_DISABLE_SMEM_HISTOGRAM`.
- **Dependencies:** Subgroup and scalar layout extensions; `config.h`, `bufref.h`, `push.h`.
- **Integration role:** Produces coarse histograms consumed later by prefix/scatter stages.
- **Risks/study notes:** Hard-requires `RS_RADIX_LOG2 == 8`; macro-heavy flow can be hard to debug; shared-memory and no-shared-memory variants must stay behaviorally aligned.

### `init.comp`
- **Purpose:** Computes dispatch sizes and fill ranges, writes `rs_indirect_info` for downstream indirect dispatches.
- **Important symbols/config:** `RS_COUNT_RU_BLOCKS`, `RS_COUNT_RD_BLOCKS`, `rs_indirect_info.{pad,zero,dispatch}`, `push.passes`.
- **Dependencies:** `config.h`, `bufref.h`, `push.h`; reads count buffer, writes indirect info buffer.
- **Integration role:** Planning stage for the whole radix-sort sequence (pad fill, zero fill, histogram dispatch, scatter dispatch).
- **Risks/study notes:** Several arithmetic assumptions (`RS_MAX_KEYVALS`, dword math) and layout assumptions for internal scratch memory map.

### `meson.build`
- **Purpose:** Build manifest for compiling GLSL shaders to embedded SPIR-V headers.
- **Important symbols/config:** `radix_sort_shaders` matrix, `-DRS_KEYVAL_DWORDS={2,3}`, `custom_target(... .spv.h)`.
- **Dependencies:** `glslang` tool, include dependency list (`bufref.h`, `push.h`, `scatter.glsl`, etc.).
- **Integration role:** Generates all shader variants (`init`, `fill`, `histogram`, `prefix`, `scatter_*_{even,odd}`) used by runtime.
- **Risks/study notes:** Variant coverage is explicit and manual; adding new key sizes/passes requires synchronized updates here.

### `prefix.comp`
- **Purpose:** Runs exclusive prefix scan over 256-bin histograms for each pass/workgroup.
- **Important symbols/config:** `RS_PREFIX_WORKGROUP_SIZE_ID`, `RS_PREFIX_SUBGROUP_SIZE_LOG2`, `RS_PREFIX_LOAD/STORE`, `rs_prefix()`.
- **Dependencies:** `config.h`, `bufref.h`, `push.h`, `prefix_limits.h`, `prefix.h`.
- **Integration role:** Converts histogram counts to starting offsets used by scatter addressing.
- **Risks/study notes:** Correctness depends on subgroup/workgroup shape assumptions and reverse pass indexing logic (`RS_KEYVAL_SIZE - 1 - gl_WorkGroupID.x`).

### `prefix.h`
- **Purpose:** Shared prefix-scan implementation over 256 bins, supporting single-subgroup and multi-subgroup workgroups.
- **Important symbols/config:** Required defines (`RS_PREFIX_ARGS`, `RS_PREFIX_LOAD/STORE`, `RS_PREFIX_LIMITS`), optional `RS_PREFIX_DISABLE_COMPONENTS_IN_REGISTERS`.
- **Dependencies:** Requires caller-provided shared-memory macros (`RS_PREFIX_SWEEP*`) and subgroup operations.
- **Integration role:** Reused by `prefix.comp` and `scatter.glsl` (for local histogram prefix in scatter).
- **Risks/study notes:** Complex specialization tree for subgroup sizes 4/8/16+/128; easy to regress with config changes.

### `prefix_limits.h`
- **Purpose:** Compile-time sizing/offset formulas for prefix sweeps and temporary storage.
- **Important symbols/config:** `RS_SWEEP_0/1/2_SIZE`, `RS_SWEEP_SIZE`, `RS_S0_PASSES`, `RS_S1_PASSES`.
- **Dependencies:** Assumes `RS_RADIX_SIZE`, `RS_WORKGROUP_SIZE`, `RS_SUBGROUP_SIZE`, `RS_WORKGROUP_SUBGROUPS` are defined by includer.
- **Integration role:** Shared limit contract for both standalone prefix stage and scatter’s embedded prefix path.
- **Risks/study notes:** Implicitly assumes power-of-two shapes and compatible ratios; bad specialization can invalidate array sizing.

### `push.h`
- **Purpose:** Cross-language ABI contract for push constants, indirect structs, radix constants, and partition status encoding.
- **Important symbols/config:** `RS_MAX_KEYVALS`, `RS_RADIX_LOG2/RS_RADIX_SIZE`, `RS_PARTITION_STATUS_*`, `RS_STRUCT_PUSH_*`, `RS_STRUCT_INDIRECT_INFO*`.
- **Dependencies:** GLSL mode (`VULKAN`) vs C/C++ mode generates matching struct layouts.
- **Integration role:** Core host-device interface for all shader stages.
- **Risks/study notes:** ABI drift risk is high if host/device definitions diverge; top 2 bits as status caps usable counts to 30 bits.

### `scatter.glsl`
- **Purpose:** Main scatter kernel logic for one radix pass, including local histogram/rank, lookback prefix propagation, optional reorder, and global writeout.
- **Important symbols/config:** Required `RS_KEYVAL_DWORDS`, `RS_SCATTER_KEYVAL_DWORD_BASE`, partition status macros, optional toggles (`...DISABLE_REORDER`, `...ENABLE_NV_MATCH`, etc.), `RS_SCATTER_NONSEQUENTIAL_DISPATCH`.
- **Dependencies:** `config.h`, `bufref.h`, `push.h`, `prefix_limits.h`, `prefix.h`; heavy subgroup, atomic, and memory-semantics extension usage.
- **Integration role:** Performance-critical stage moving keyvals between even/odd buffers per pass and maintaining partition state for decoupled lookback.
- **Risks/study notes:** Most complex file; spin-wait loops on partition status, memory ordering correctness, and many configuration branches create high verification burden.

### `scatter_0_even.comp`
- **Purpose:** Specializes scatter for dword base 0, even-pass status encoding, even->odd buffer direction.
- **Important symbols/config:** `RS_SCATTER_KEYVAL_DWORD_BASE 0`, `RS_PARTITION_STATUS_*_EVEN`, `RS_DEVADDR_KEYVALS_IN/OUT`.
- **Dependencies:** Includes `scatter.glsl`.
- **Integration role:** One concrete pipeline variant for pass set targeting low dword.
- **Risks/study notes:** Thin wrapper; correctness tied to macro wiring consistency.

### `scatter_0_odd.comp`
- **Purpose:** Specializes scatter for dword base 0, odd-pass status encoding, odd->even direction.
- **Important symbols/config:** `RS_PARTITION_STATUS_*_ODD`, swapped in/out addresses.
- **Dependencies:** Includes `scatter.glsl`.
- **Integration role:** Alternating ping-pong counterpart to `scatter_0_even`.
- **Risks/study notes:** Same macro-contract sensitivity as other wrappers.

### `scatter_1_even.comp`
- **Purpose:** Specializes scatter for dword base 1, even-pass status, even->odd.
- **Important symbols/config:** `RS_SCATTER_KEYVAL_DWORD_BASE 1`, even status macros.
- **Dependencies:** Includes `scatter.glsl`.
- **Integration role:** Used for next 32-bit lane in 64/96-bit key variants.
- **Risks/study notes:** Wrapper must remain synchronized with pass scheduling logic on host side.

### `scatter_1_odd.comp`
- **Purpose:** Specializes scatter for dword base 1, odd-pass status, odd->even.
- **Important symbols/config:** dword base 1 + odd status macros + swapped buffer direction.
- **Dependencies:** Includes `scatter.glsl`.
- **Integration role:** Odd-pass partner for dword lane 1.
- **Risks/study notes:** Same as above; low local complexity, high integration coupling.

### `scatter_2_even.comp`
- **Purpose:** Specializes scatter for dword base 2 (96-bit keys), even-pass status, even->odd.
- **Important symbols/config:** `RS_SCATTER_KEYVAL_DWORD_BASE 2`, even status macros.
- **Dependencies:** Includes `scatter.glsl`; only meaningful with `RS_KEYVAL_DWORDS=3`.
- **Integration role:** Third-lane pass variant for 96-bit sort path.
- **Risks/study notes:** Variant exists only for u96 pipeline; host variant selection must match key width.

### `scatter_2_odd.comp`
- **Purpose:** Specializes scatter for dword base 2 (96-bit keys), odd-pass status, odd->even.
- **Important symbols/config:** dword base 2 + odd statuses + odd->even routing.
- **Dependencies:** Includes `scatter.glsl`; used in u96 builds.
- **Integration role:** Odd-pass companion for final dword lane in 96-bit mode.
- **Risks/study notes:** Same wrapper-level risks; main behavior inherited from `scatter.glsl`.


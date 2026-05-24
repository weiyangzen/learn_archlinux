# Research: sources/gaming/vkd3d-proton/tests/shaders/robustness/oob_behavior_vectorized_byte_address_16bit_write.cs_6_2.enable-16bit-types.hlsl

Source group: `group-018385-9e67711cbe04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [buffers_oob_behavior.cs_5_1.cs_6_0.hlsl](/home/sansha/Github/learn_archlinux/sources/gaming/vkd3d-proton/tests/shaders/robustness/buffers_oob_behavior.cs_5_1.cs_6_0.hlsl)
- Purpose: Initializes multiple typed UAV structured buffers and raw byte-address UAVs with deterministic patterns for later OOB/robustness validation.
- Important symbols/configuration: `RWUint1..4` arrays (`u0..u15`), `BAB[16]` (`u16`), single-thread gate `if (idx == 0)`, `Store/Store2/Store3/Store4` offset math.
- Dependencies: HLSL UAV typing rules, register packing expectations, host-side descriptor/buffer setup matching declared sizes.
- Integration role: Baseline writer shader feeding follow-up tests that read/validate behavior under robust access or descriptor reinterpretation.
- Risks: No bounds checks in shader; correctness depends entirely on host allocating enough elements/bytes for all loops.
- Study notes: Pay attention to indexing formulae (`4*i + 4*j`, `4*j + i`) to decode expected golden outputs.

### [null_descriptor_mismatch_type.cs_5_1.hlsl](/home/sansha/Github/learn_archlinux/sources/gaming/vkd3d-proton/tests/shaders/robustness/null_descriptor_mismatch_type.cs_5_1.hlsl)
- Purpose: Probes null/mismatched descriptor handling across raw, typed buffer, texture, and constant-buffer descriptor arrays.
- Important symbols/configuration: Descriptor arrays across `space0..space3`; result accumulator `res` with decimal-place flags (`+1000`, `+10000`, ...).
- Dependencies: Descriptor indexing by `thr`, shader model 5.1 descriptor indexing semantics, host dispatch and descriptor table population.
- Integration role: Produces compact per-thread bitmask-like outcome in `RWOut` for test harness interpretation.
- Risks: If dispatch thread count exceeds descriptor array provisioning, behavior may mix intended null tests with accidental OOB indexing.
- Study notes: Each magnitude maps to one resource class; decode `RWOut[thr]` by subtracting powers to identify which reads were non-zero.

### [oob_behavior_vectorized_byte_address_16bit_read.cs_6_2.enable-16bit-types.hlsl](/home/sansha/Github/learn_archlinux/sources/gaming/vkd3d-proton/tests/shaders/robustness/oob_behavior_vectorized_byte_address_16bit_read.cs_6_2.enable-16bit-types.hlsl)
- Purpose: Reads vectorized 16-bit values (`uint16_t{1..4}`) from byte-address buffers and writes to segmented regions in a writeback buffer.
- Important symbols/configuration: SM 6.2 + `enable-16bit-types`; guards `2/4/6/8 * thr < 48`; destination base offsets `4*64..7*64`.
- Dependencies: Native 16-bit typed load/store support for `RWByteAddressBuffer`, DXIL path for templated `Load<T>/Store<T>`.
- Integration role: Validates vector-width-dependent OOB clamping/zeroing behavior for 16-bit typed byte-address reads.
- Risks: Misaligned assumptions can differ by backend; only low `thr` lanes execute due to `<48` guards.
- Study notes: Destination regions are intentionally disjoint to compare scalar vs vec2/3/4 behavior in one pass.

### [oob_behavior_vectorized_byte_address_16bit_write.cs_6_2.enable-16bit-types.hlsl](/home/sansha/Github/learn_archlinux/sources/gaming/vkd3d-proton/tests/shaders/robustness/oob_behavior_vectorized_byte_address_16bit_write.cs_6_2.enable-16bit-types.hlsl)
- Purpose: Fills 16-bit byte-address UAVs with deterministic scalar/vector sequences.
- Important symbols/configuration: `WriteShort1..4` at `u6..u9`; stores at byte strides `2/4/6/8 * thr`.
- Dependencies: Same 16-bit feature requirements as companion read shader.
- Integration role: Data generator for subsequent read/robustness validation shaders.
- Risks: Full 64-thread writes assume destination buffers sized for worst-case vectorized write extents.
- Study notes: Value patterns (`k*thr + lane`) allow quick detection of lane ordering and truncation issues.

### [oob_behavior_vectorized_byte_address_32bit_read.cs_6_0.hlsl](/home/sansha/Github/learn_archlinux/sources/gaming/vkd3d-proton/tests/shaders/robustness/oob_behavior_vectorized_byte_address_32bit_read.cs_6_0.hlsl)
- Purpose: Reads 32-bit scalar/vector data from byte-address UAVs under partial-thread guards and writes consolidated output.
- Important symbols/configuration: `WriteUint1..4` (`u2..u5`), writeback `u1`, guard thresholds against `48`, segmented destinations at `0`, `64`, `128`, `192`.
- Dependencies: SM 6.0 typed `Load<T>/Store<T>` support on byte-address buffers.
- Integration role: Main 32-bit vectorized read robustness probe for dispatch-thread-indexed path.
- Risks: Behavior interpretation depends on host knowing which lanes were active for each vector width.
- Study notes: Guard equations progressively reduce active lanes as vector width grows, isolating OOB edge behavior.

### [oob_behavior_vectorized_byte_address_32bit_read_smem.cs_6_0.hlsl](/home/sansha/Github/learn_archlinux/sources/gaming/vkd3d-proton/tests/shaders/robustness/oob_behavior_vectorized_byte_address_32bit_read_smem.cs_6_0.hlsl)
- Purpose: Same read pattern as prior file but indexes with `SV_GroupID` and single-thread group size.
- Important symbols/configuration: `[numthreads(1,1,1)]`, `thr : SV_GroupID`, destination bases `8*64..11*64`.
- Dependencies: Correct host dispatch dimensions (group count now drives `thr`), same byte-address typed ops.
- Integration role: Separates system-value/source effects (group ID vs dispatch thread ID) in robustness coverage.
- Risks: Misconfigured dispatch grid can make this test appear empty or non-comparable with thread-ID variant.
- Study notes: Output written to different writeback windows to coexist with other scenarios in one buffer.

### [oob_behavior_vectorized_byte_address_32bit_write.cs_6_0.hlsl](/home/sansha/Github/learn_archlinux/sources/gaming/vkd3d-proton/tests/shaders/robustness/oob_behavior_vectorized_byte_address_32bit_write.cs_6_0.hlsl)
- Purpose: Seeds 32-bit byte-address buffers with scalar/vector patterns.
- Important symbols/configuration: `Store<uint{1..4}>` at strides `4/8/12/16 * thr`; 64-thread dispatch.
- Dependencies: Byte-address UAV typed store support and sufficient backing allocation.
- Integration role: Producer stage for 32-bit read/OOB tests.
- Risks: Any mismatch in expected byte layout propagates to all downstream validation.
- Study notes: Vector patterns are lane-distinct and monotonic, useful for debugging swizzle/packing errors.

### [oob_behavior_vectorized_structured_16bit_write.cs_6_2.enable-16bit-types.hlsl](/home/sansha/Github/learn_archlinux/sources/gaming/vkd3d-proton/tests/shaders/robustness/oob_behavior_vectorized_structured_16bit_write.cs_6_2.enable-16bit-types.hlsl)
- Purpose: Writes full and partial-lane 16-bit structured-buffer patterns.
- Important symbols/configuration: Full buffers `Writeback1..4`; partial buffers `WritebackPartial2..4`; indexing via `thr / N` and component `thr % N`.
- Dependencies: SM 6.2 16-bit types, structured buffer element/component write semantics.
- Integration role: Tests vectorized structured writes plus sub-component updates that stress element packing/aliasing behavior.
- Risks: Partial writes can expose backend bugs in read-modify-write of packed elements.
- Study notes: Partial buffers intentionally map many threads onto one struct element, each thread targeting a different lane.

### [undefined_read_typed_buffer_as_untyped.cs_5_1.cs_6_0.hlsl](/home/sansha/Github/learn_archlinux/sources/gaming/vkd3d-proton/tests/shaders/robustness/undefined_read_typed_buffer_as_untyped.cs_5_1.cs_6_0.hlsl)
- Purpose: Creates mixed writes where half the threads write structured UAVs and half write raw UAVs, using non-uniform descriptor indexing.
- Important symbols/configuration: `Bufs[32]` at `u0`, `RawBufs[32]` at `u32`, `NonUniformResourceIndex`, branch at `thr < 32`.
- Dependencies: Descriptor indexing support (SM 5.1+/6.0), correct descriptor heap layout contiguous across register ranges.
- Integration role: Feeds aliasing/undefined-read tests that reinterpret typed vs raw data.
- Risks: Undefined behavior by design; results may vary across drivers/backends and should be treated as characterization, not strict portability.
- Study notes: Thread partition cleanly separates writer modes, useful when correlating output anomalies.

### [undefined_structured_raw_alias.cs_5_0.cs_6_0.hlsl](/home/sansha/Github/learn_archlinux/sources/gaming/vkd3d-proton/tests/shaders/robustness/undefined_structured_raw_alias.cs_5_0.cs_6_0.hlsl)
- Purpose: Exercises descriptor aliasing by accessing structured resources as raw and raw resources as structured.
- Important symbols/configuration: SRV raw + structured arrays (`t0..t15`), UAV raw + structured arrays (`u0..u15`), tag operation `| (thr << 24)`.
- Dependencies: Raw/structured descriptor creation in host code and consistent element/byte extents.
- Integration role: Core undefined-alias robustness scenario spanning both SRV and UAV paths.
- Risks: Explicitly undefined reinterpretation; outcome instability is expected and backend-specific.
- Study notes: High-byte thread tag helps detect whether loaded payload originates from expected index/lane.

### [undefined_structured_raw_read_typed.cs_5_0.cs_6_0.hlsl](/home/sansha/Github/learn_archlinux/sources/gaming/vkd3d-proton/tests/shaders/robustness/undefined_structured_raw_read_typed.cs_5_0.cs_6_0.hlsl)
- Purpose: Reads buffers declared as typed `Buffer<T>` (uint/float, width 1..4) and writes normalized `uint4` outputs.
- Important symbols/configuration: `SRV0..SRV7` pairs, `asuint` on float paths, swizzles `.xxxx/.xyyy/.xyzz`, `UAVStruct[16]`.
- Dependencies: Typed buffer load semantics, format interpretation for float vs uint views, dispatch 64 threads.
- Integration role: Characterizes behavior when underlying resource/view typing may not match expected data provenance.
- Risks: Test name and comment indicate intentionally undefined scenarios; strict bitwise expectations may not hold cross-platform.
- Study notes: Parallel uint/float paths allow side-by-side comparison of reinterpretation effects.

### [undefined_typed_read_structured_raw.cs_5_0.cs_6_0.hlsl](/home/sansha/Github/learn_archlinux/sources/gaming/vkd3d-proton/tests/shaders/robustness/undefined_typed_read_structured_raw.cs_5_0.cs_6_0.hlsl)
- Purpose: Reads raw byte-address and structured SRVs, expands to `uint4`, and writes to 16 UAV output slots.
- Important symbols/configuration: `SRVRaw[8]` and `SRVStruct{1..4}` arrays, vector load widths 1..4 via swizzles, `UAVs[16]`.
- Dependencies: Raw load alignment (`4/8/12/16 * thr`), structured element indexing correctness.
- Integration role: Companion characterization to previous file, covering “typed read of structured/raw” direction.
- Risks: If host aliases incompatible views, behavior is undefined and may vary by compiler/backend.
- Study notes: Output slot mapping (`0..7` raw-derived, `8..15` structured-derived) is clean for differential analysis.


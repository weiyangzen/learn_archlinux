# Research: sources/gaming/vkd3d-proton/tests/shaders/render_target/headers/srgb_unorm_mismatch_ps.h

Source group: `group-018382-8989b656364b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `rt_mask_24.h`
- **Purpose/Symbols:** Precompiled DXBC PS for RT mask `24`; exports `rt_mask_24_code_dxbc` + `rt_mask_24_dxbc`; writes `SV_Target3`, `SV_Target4`.
- **Dependencies/Integration:** Uses `DWORD` and `D3D12_SHADER_BYTECODE`; intended to be selected as `rt_masks[24]` through `rt_mask_combined.h`.
- **Risks/Study notes:** Opaque blob; validate bit-to-target mapping and constant-write pattern after regeneration.

### `rt_mask_240.h`
- **Purpose/Symbols:** RT mask `240` variant; symbols `rt_mask_240_code_dxbc`, `rt_mask_240_dxbc`; writes `SV_Target4..7`.
- **Dependencies/Integration:** Same D3D12 bytecode wrapper pattern; consumed via combined mask table.
- **Risks/Study notes:** Easy to mis-read high-bit masks; verify indices 4/5/6/7 are all declared in OSGN.

### `rt_mask_241.h`
- **Purpose/Symbols:** RT mask `241`; writes `SV_Target0`, `4`, `5`, `6`, `7`.
- **Dependencies/Integration:** Static DXBC blob wrapped as `D3D12_SHADER_BYTECODE`; indexed in `rt_masks`.
- **Risks/Study notes:** Mixed low/high bits increase chance of slot-order regressions when regenerating.

### `rt_mask_242.h`
- **Purpose/Symbols:** RT mask `242`; writes `SV_Target1`, `4`, `5`, `6`, `7`.
- **Dependencies/Integration:** Same generated-header contract as other `rt_mask_*`.
- **Risks/Study notes:** Verify `SV_Target1` write survives backend translation with MRT enabled.

### `rt_mask_243.h`
- **Purpose/Symbols:** RT mask `243`; writes `SV_Target0`, `1`, `4`, `5`, `6`, `7`.
- **Dependencies/Integration:** Selected via `rt_masks[243]` in render-target tests.
- **Risks/Study notes:** Dense mask set; check no omitted output declaration in OSGN chunk.

### `rt_mask_244.h`
- **Purpose/Symbols:** RT mask `244`; writes `SV_Target2`, `4`, `5`, `6`, `7`.
- **Dependencies/Integration:** Standard generated DXBC + `UNUSED_ARRAY_ATTR`.
- **Risks/Study notes:** Target2 + high targets is a common edge case for attachment routing.

### `rt_mask_245.h`
- **Purpose/Symbols:** RT mask `245`; writes `SV_Target0`, `2`, `4`, `5`, `6`, `7`.
- **Dependencies/Integration:** Combined-table indexed shader variant.
- **Risks/Study notes:** Non-contiguous lower targets make validation snapshots valuable.

### `rt_mask_246.h`
- **Purpose/Symbols:** RT mask `246`; writes `SV_Target1`, `2`, `4`, `5`, `6`, `7`.
- **Dependencies/Integration:** Same static-bytecode packaging as peers.
- **Risks/Study notes:** Confirm dual lower targets (1/2) are preserved under driver optimizations.

### `rt_mask_247.h`
- **Purpose/Symbols:** RT mask `247`; writes `SV_Target0`, `1`, `2`, `4`, `5`, `6`, `7`.
- **Dependencies/Integration:** Used as high-density MRT coverage case.
- **Risks/Study notes:** Near-full mask; subtle ordering bugs can hide if tests only check one attachment.

### `rt_mask_248.h`
- **Purpose/Symbols:** RT mask `248`; writes `SV_Target3`, `4`, `5`, `6`, `7`.
- **Dependencies/Integration:** Included through `rt_mask_combined.h`.
- **Risks/Study notes:** Verify slot3 path plus high-bank outputs.

### `rt_mask_249.h`
- **Purpose/Symbols:** RT mask `249`; writes `SV_Target0`, `3`, `4`, `5`, `6`, `7`.
- **Dependencies/Integration:** Same generated DXBC wrapper usage.
- **Risks/Study notes:** Sparse lower mask with dense high mask can expose PS output remap bugs.

### `rt_mask_25.h`
- **Purpose/Symbols:** RT mask `25`; writes `SV_Target0`, `3`, `4`.
- **Dependencies/Integration:** Indexed variant in mask table.
- **Risks/Study notes:** Crosses 0/3/4 boundary; useful for checking contiguous-assumption bugs.

### `rt_mask_250.h`
- **Purpose/Symbols:** RT mask `250`; writes `SV_Target1`, `3`, `4`, `5`, `6`, `7`.
- **Dependencies/Integration:** Static DXBC buffer wrapped into `D3D12_SHADER_BYTECODE`.
- **Risks/Study notes:** Ensure slot1 survives when slot0 is absent.

### `rt_mask_251.h`
- **Purpose/Symbols:** RT mask `251`; writes `SV_Target0`, `1`, `3`, `4`, `5`, `6`, `7`.
- **Dependencies/Integration:** Selected from `rt_masks[251]`.
- **Risks/Study notes:** High output count; confirm all declarations match writes.

### `rt_mask_252.h`
- **Purpose/Symbols:** RT mask `252`; writes `SV_Target2`, `3`, `4`, `5`, `6`, `7`.
- **Dependencies/Integration:** Generated header integrated by include list.
- **Risks/Study notes:** Missing slots 0/1 should remain untouched; good negative-check case.

### `rt_mask_253.h`
- **Purpose/Symbols:** RT mask `253`; writes `SV_Target0`, `2`, `3`, `4`, `5`, `6`, `7`.
- **Dependencies/Integration:** One entry in prebuilt MRT shader bank.
- **Risks/Study notes:** Verify slot0 + 2 coexistence and no implicit slot1 writes.

### `rt_mask_254.h`
- **Purpose/Symbols:** RT mask `254`; writes `SV_Target1`, `2`, `3`, `4`, `5`, `6`, `7`.
- **Dependencies/Integration:** Same RT mask shader selection path.
- **Risks/Study notes:** Large mask without slot0 helps catch off-by-one index bugs.

### `rt_mask_255.h`
- **Purpose/Symbols:** RT mask `255` full variant; writes `SV_Target0..7`.
- **Dependencies/Integration:** Max-MRT test payload, indexed by mask value.
- **Risks/Study notes:** Most important stress case for full attachment fan-out.

### `rt_mask_26.h`
- **Purpose/Symbols:** RT mask `26`; writes `SV_Target1`, `3`, `4`.
- **Dependencies/Integration:** Standard generated PS wrapper.
- **Risks/Study notes:** Non-zero start mask checks proper handling of absent slot0.

### `rt_mask_27.h`
- **Purpose/Symbols:** RT mask `27`; writes `SV_Target0`, `1`, `3`, `4`.
- **Dependencies/Integration:** Included and indexed from combined table.
- **Risks/Study notes:** Mixed low pair + higher pair exposes declaration ordering assumptions.

### `rt_mask_28.h`
- **Purpose/Symbols:** RT mask `28`; writes `SV_Target2`, `3`, `4`.
- **Dependencies/Integration:** Same bytecode integration pattern.
- **Risks/Study notes:** Consecutive 2/3/4 useful for middle-range MRT validation.

### `rt_mask_29.h`
- **Purpose/Symbols:** RT mask `29`; writes `SV_Target0`, `2`, `3`, `4`.
- **Dependencies/Integration:** RT mask bank member.
- **Risks/Study notes:** Hole at slot1 should remain stable across compilers/drivers.

### `rt_mask_3.h`
- **Purpose/Symbols:** RT mask `3`; writes `SV_Target0`, `SV_Target1`.
- **Dependencies/Integration:** Low-mask baseline variant.
- **Risks/Study notes:** Basic 2-target case is a regression sentinel for MRT enablement.

### `rt_mask_30.h`
- **Purpose/Symbols:** RT mask `30`; writes `SV_Target1`, `2`, `3`, `4`.
- **Dependencies/Integration:** Generated header consumed by table index.
- **Risks/Study notes:** Tests contiguous group that excludes slot0.

### `rt_mask_31.h`
- **Purpose/Symbols:** RT mask `31`; writes `SV_Target0..4`.
- **Dependencies/Integration:** Common “lower 5 outputs” variant in bank.
- **Risks/Study notes:** Good for checking incremental attachment count scaling.

### `rt_mask_32.h`
- **Purpose/Symbols:** RT mask `32`; writes only `SV_Target5`.
- **Dependencies/Integration:** Single-output high-slot variant.
- **Risks/Study notes:** High-index singleton can catch fixed-lower-slot assumptions.

### `rt_mask_33.h`
- **Purpose/Symbols:** RT mask `33`; writes `SV_Target0`, `5`.
- **Dependencies/Integration:** Selected via `rt_masks[33]`.
- **Risks/Study notes:** Non-contiguous pair; verify no writes to 1..4.

### `rt_mask_34.h`
- **Purpose/Symbols:** RT mask `34`; writes `SV_Target1`, `5`.
- **Dependencies/Integration:** Standard static bytecode section.
- **Risks/Study notes:** Slot1 + high slot tests remap correctness.

### `rt_mask_35.h`
- **Purpose/Symbols:** RT mask `35`; writes `SV_Target0`, `1`, `5`.
- **Dependencies/Integration:** Part of autogenerated MRT coverage set.
- **Risks/Study notes:** Tri-output sparse case; watch for declaration compaction issues.

### `rt_mask_36.h`
- **Purpose/Symbols:** RT mask `36`; writes `SV_Target2`, `5`.
- **Dependencies/Integration:** Same generation/inclusion flow.
- **Risks/Study notes:** Mid-slot + high-slot pair checks indexing math.

### `rt_mask_37.h`
- **Purpose/Symbols:** RT mask `37`; writes `SV_Target0`, `2`, `5`.
- **Dependencies/Integration:** Bank entry for mask-index lookup.
- **Risks/Study notes:** Sparse writes are easy to break with aggressive dead-output elimination.

### `rt_mask_38.h`
- **Purpose/Symbols:** RT mask `38`; writes `SV_Target1`, `2`, `5`.
- **Dependencies/Integration:** Wrapped as `D3D12_SHADER_BYTECODE`.
- **Risks/Study notes:** Validate untouched slots remain unchanged.

### `rt_mask_39.h`
- **Purpose/Symbols:** RT mask `39`; writes `SV_Target0`, `1`, `2`, `5`.
- **Dependencies/Integration:** Included in combined header list.
- **Risks/Study notes:** Four-output sparse pattern is useful for state-cache correctness tests.

### `rt_mask_4.h`
- **Purpose/Symbols:** RT mask `4`; writes only `SV_Target2`.
- **Dependencies/Integration:** Single-slot low-bank shader variant.
- **Risks/Study notes:** Should prove independent write capability of slot2.

### `rt_mask_40.h`
- **Purpose/Symbols:** RT mask `40`; writes `SV_Target3`, `5`.
- **Dependencies/Integration:** Selected from global `rt_masks`.
- **Risks/Study notes:** Pair avoids slots 0..2; catches index-base assumptions.

### `rt_mask_41.h`
- **Purpose/Symbols:** RT mask `41`; writes `SV_Target0`, `3`, `5`.
- **Dependencies/Integration:** Autogenerated DXBC wrapped in static descriptor.
- **Risks/Study notes:** Disjoint triad useful for attachment routing checks.

### `rt_mask_42.h`
- **Purpose/Symbols:** RT mask `42`; writes `SV_Target1`, `3`, `5`.
- **Dependencies/Integration:** Same loader contract as other masks.
- **Risks/Study notes:** Confirm slot1 emission and slot0 absence.

### `rt_mask_43.h`
- **Purpose/Symbols:** RT mask `43`; writes `SV_Target0`, `1`, `3`, `5`.
- **Dependencies/Integration:** Combined-header inclusion entry.
- **Risks/Study notes:** Alternating-slot layout can expose packing bugs.

### `rt_mask_44.h`
- **Purpose/Symbols:** RT mask `44`; writes `SV_Target2`, `3`, `5`.
- **Dependencies/Integration:** Normal static bytecode object.
- **Risks/Study notes:** Middle/high mix should preserve output ordering.

### `rt_mask_45.h`
- **Purpose/Symbols:** RT mask `45`; writes `SV_Target0`, `2`, `3`, `5`.
- **Dependencies/Integration:** Indexed mask shader in test bank.
- **Risks/Study notes:** Hole at slot1 intentionally exercises sparse output metadata.

### `rt_mask_46.h`
- **Purpose/Symbols:** RT mask `46`; writes `SV_Target1`, `2`, `3`, `5`.
- **Dependencies/Integration:** Same generated wrapper layout.
- **Risks/Study notes:** Verifies contiguous 1..3 plus disjoint 5 behavior.

### `rt_mask_47.h`
- **Purpose/Symbols:** RT mask `47`; writes `SV_Target0`, `1`, `2`, `3`, `5`.
- **Dependencies/Integration:** Part of expanded MRT mask matrix.
- **Risks/Study notes:** 5 outputs with a single hole (slot4) is a strong edge case.

### `rt_mask_48.h`
- **Purpose/Symbols:** RT mask `48`; writes `SV_Target4`, `5`.
- **Dependencies/Integration:** High-bank pair in shader table.
- **Risks/Study notes:** Ensures RT4 path works even without lower RTs.

### `rt_mask_49.h`
- **Purpose/Symbols:** RT mask `49`; writes `SV_Target0`, `4`, `5`.
- **Dependencies/Integration:** Selected via integer mask index.
- **Risks/Study notes:** Very sparse with high slots; good for null-attachment interactions.

### `rt_mask_5.h`
- **Purpose/Symbols:** RT mask `5`; writes `SV_Target0`, `2`.
- **Dependencies/Integration:** Baseline low-slot sparse variant.
- **Risks/Study notes:** Confirms slot1 can remain absent without side effects.

### `rt_mask_50.h`
- **Purpose/Symbols:** RT mask `50`; writes `SV_Target1`, `4`, `5`.
- **Dependencies/Integration:** Generated PS bytecode wrapper.
- **Risks/Study notes:** Mixed low/high triplet checks output remapping logic.

### `rt_mask_51.h`
- **Purpose/Symbols:** RT mask `51`; writes `SV_Target0`, `1`, `4`, `5`.
- **Dependencies/Integration:** Included and indexed in `rt_masks`.
- **Risks/Study notes:** Two low + two high outputs may reveal attachment ordering mistakes.

### `rt_mask_52.h`
- **Purpose/Symbols:** RT mask `52`; writes `SV_Target2`, `4`, `5`.
- **Dependencies/Integration:** Same static descriptor pattern.
- **Risks/Study notes:** Ensure slot2 participates correctly when slot0/1 absent.

### `rt_mask_53.h`
- **Purpose/Symbols:** RT mask `53`; writes `SV_Target0`, `2`, `4`, `5`.
- **Dependencies/Integration:** Shader-bank member for RT mask tests.
- **Risks/Study notes:** Sparse 4-output layout can be mishandled by aggressive optimization passes.

### `rt_mask_54.h`
- **Purpose/Symbols:** RT mask `54`; writes `SV_Target1`, `2`, `4`, `5`.
- **Dependencies/Integration:** Referenced by combined array.
- **Risks/Study notes:** Validate correct declaration/write sync across four targets.

### `rt_mask_55.h`
- **Purpose/Symbols:** RT mask `55`; writes `SV_Target0`, `1`, `2`, `4`, `5`.
- **Dependencies/Integration:** Higher-coverage variant in generated set.
- **Risks/Study notes:** Missing slot3 with many enabled neighbors is useful for robustness checks.

### `rt_mask_56.h`
- **Purpose/Symbols:** RT mask `56`; writes `SV_Target3`, `4`, `5`.
- **Dependencies/Integration:** Standard autogenerated header content.
- **Risks/Study notes:** Starts at slot3; good for non-zero-base MRT path validation.

### `rt_mask_57.h`
- **Purpose/Symbols:** RT mask `57`; writes `SV_Target0`, `3`, `4`, `5`.
- **Dependencies/Integration:** Indexed shader variant.
- **Risks/Study notes:** Confirms mixed low/high outputs with 3-target cluster.

### `rt_mask_58.h`
- **Purpose/Symbols:** RT mask `58`; writes `SV_Target1`, `3`, `4`, `5`.
- **Dependencies/Integration:** Included in `rt_mask_combined.h`.
- **Risks/Study notes:** Missing slot0 should stay intentionally unwritten.

### `rt_mask_59.h`
- **Purpose/Symbols:** RT mask `59`; writes `SV_Target0`, `1`, `3`, `4`, `5`.
- **Dependencies/Integration:** Part of full 0..255 mask bank.
- **Risks/Study notes:** Multi-output sparse layout tests attachment table integrity.

### `rt_mask_6.h`
- **Purpose/Symbols:** RT mask `6`; writes `SV_Target1`, `2`.
- **Dependencies/Integration:** Low-bank 2-slot variant.
- **Risks/Study notes:** Confirms slot0 exclusion handling.

### `rt_mask_60.h`
- **Purpose/Symbols:** RT mask `60`; writes `SV_Target2`, `3`, `4`, `5`.
- **Dependencies/Integration:** Generated DXBC wrapper in mask table.
- **Risks/Study notes:** Contiguous mid/high run verifies output indexing offsets.

### `rt_mask_61.h`
- **Purpose/Symbols:** RT mask `61`; writes `SV_Target0`, `2`, `3`, `4`, `5`.
- **Dependencies/Integration:** Loaded via `rt_masks[61]`.
- **Risks/Study notes:** Hole at slot1 should persist.

### `rt_mask_62.h`
- **Purpose/Symbols:** RT mask `62`; writes `SV_Target1`, `2`, `3`, `4`, `5`.
- **Dependencies/Integration:** Same generated-header lifecycle.
- **Risks/Study notes:** Five outputs without slot0 catches off-by-one assumptions.

### `rt_mask_63.h`
- **Purpose/Symbols:** RT mask `63`; writes `SV_Target0..5`.
- **Dependencies/Integration:** Dense lower-6 coverage variant.
- **Risks/Study notes:** Key stress case before enabling slot6/7.

### `rt_mask_64.h`
- **Purpose/Symbols:** RT mask `64`; writes only `SV_Target6`.
- **Dependencies/Integration:** High-slot singleton variant in mask bank.
- **Risks/Study notes:** Useful to verify RT6 path independently.

### `rt_mask_65.h`
- **Purpose/Symbols:** RT mask `65`; writes `SV_Target0`, `6`.
- **Dependencies/Integration:** Referenced in combined lookup array.
- **Risks/Study notes:** Disjoint low/high pair is a classic routing edge case.

### `rt_mask_66.h`
- **Purpose/Symbols:** RT mask `66`; writes `SV_Target1`, `6`.
- **Dependencies/Integration:** Same static DXBC packaging.
- **Risks/Study notes:** Checks slot1 + RT6 coexistence.

### `rt_mask_67.h`
- **Purpose/Symbols:** RT mask `67`; writes `SV_Target0`, `1`, `6`.
- **Dependencies/Integration:** Generated mask shader entry.
- **Risks/Study notes:** Sparse triple ensures no accidental writes to 2..5.

### `rt_mask_68.h`
- **Purpose/Symbols:** RT mask `68`; writes `SV_Target2`, `6`.
- **Dependencies/Integration:** Included by combined header.
- **Risks/Study notes:** Mid-slot + RT6 mapping check.

### `rt_mask_69.h`
- **Purpose/Symbols:** RT mask `69`; writes `SV_Target0`, `2`, `6`.
- **Dependencies/Integration:** Indexed by mask value in table.
- **Risks/Study notes:** Confirms high target writes can coexist with sparse low writes.

### `rt_mask_7.h`
- **Purpose/Symbols:** RT mask `7`; writes `SV_Target0`, `1`, `2`.
- **Dependencies/Integration:** Low contiguous tri-output baseline.
- **Risks/Study notes:** Foundational case for early MRT sanity.

### `rt_mask_70.h`
- **Purpose/Symbols:** RT mask `70`; writes `SV_Target1`, `2`, `6`.
- **Dependencies/Integration:** Standard generated-bytecode wrapper.
- **Risks/Study notes:** Ensure missing slot0 and present slot6 are both respected.

### `rt_mask_71.h`
- **Purpose/Symbols:** RT mask `71`; writes `SV_Target0`, `1`, `2`, `6`.
- **Dependencies/Integration:** Part of generated permutation set.
- **Risks/Study notes:** 3 low + 1 high target distribution is good for descriptor indexing checks.

### `rt_mask_72.h`
- **Purpose/Symbols:** RT mask `72`; writes `SV_Target3`, `6`.
- **Dependencies/Integration:** Included in combined rt mask registry.
- **Risks/Study notes:** Non-overlapping pair can expose per-slot enable mask bugs.

### `rt_mask_73.h`
- **Purpose/Symbols:** RT mask `73`; writes `SV_Target0`, `3`, `6`.
- **Dependencies/Integration:** Lookup entry `rt_masks[73]`.
- **Risks/Study notes:** Sparse output declarations need careful validation after regeneration.

### `rt_mask_74.h`
- **Purpose/Symbols:** RT mask `74`; writes `SV_Target1`, `3`, `6`.
- **Dependencies/Integration:** Same static constant + wrapper pattern.
- **Risks/Study notes:** Slot1 routing plus high slot6 is a targeted edge case.

### `rt_mask_75.h`
- **Purpose/Symbols:** RT mask `75`; writes `SV_Target0`, `1`, `3`, `6`.
- **Dependencies/Integration:** Generated and indexed in mask table.
- **Risks/Study notes:** Alternating enabled slots can reveal swizzle/remap mistakes.

### `rt_mask_76.h`
- **Purpose/Symbols:** RT mask `76`; writes `SV_Target2`, `3`, `6`.
- **Dependencies/Integration:** Part of MRT mask permutation bank.
- **Risks/Study notes:** Ensure RT2/3 block and RT6 are all emitted.

### `rt_mask_77.h`
- **Purpose/Symbols:** RT mask `77`; writes `SV_Target0`, `2`, `3`, `6`.
- **Dependencies/Integration:** Included via generated combined header.
- **Risks/Study notes:** Gap at slot1 should remain stable.

### `rt_mask_78.h`
- **Purpose/Symbols:** RT mask `78`; writes `SV_Target1`, `2`, `3`, `6`.
- **Dependencies/Integration:** Wrapped DXBC used by tests.
- **Risks/Study notes:** Good case for checking 1..3 group + higher slot.

### `rt_mask_79.h`
- **Purpose/Symbols:** RT mask `79`; writes `SV_Target0`, `1`, `2`, `3`, `6`.
- **Dependencies/Integration:** Mask-indexed shader entry.
- **Risks/Study notes:** Dense lower block plus RT6 checks larger attachment masks.

### `rt_mask_8.h`
- **Purpose/Symbols:** RT mask `8`; writes only `SV_Target3`.
- **Dependencies/Integration:** Low singleton upper-of-lower-nibble variant.
- **Risks/Study notes:** Validates independent slot3 path.

### `rt_mask_80.h`
- **Purpose/Symbols:** RT mask `80`; writes `SV_Target4`, `6`.
- **Dependencies/Integration:** Generated header + bytecode object.
- **Risks/Study notes:** High/high pair useful for attachment-index corner cases.

### `rt_mask_81.h`
- **Purpose/Symbols:** RT mask `81`; writes `SV_Target0`, `4`, `6`.
- **Dependencies/Integration:** Included in `rt_masks` array.
- **Risks/Study notes:** Low + two high slots should remain sparse and explicit.

### `rt_mask_82.h`
- **Purpose/Symbols:** RT mask `82`; writes `SV_Target1`, `4`, `6`.
- **Dependencies/Integration:** Same generated inclusion workflow.
- **Risks/Study notes:** Confirms slot1 and slots 4/6 declarations align.

### `rt_mask_83.h`
- **Purpose/Symbols:** RT mask `83`; writes `SV_Target0`, `1`, `4`, `6`.
- **Dependencies/Integration:** Variant consumed by RT test harness.
- **Risks/Study notes:** Dual low and dual high combination catches cross-bank mapping bugs.

### `rt_mask_84.h`
- **Purpose/Symbols:** RT mask `84`; writes `SV_Target2`, `4`, `6`.
- **Dependencies/Integration:** Static D3D12 bytecode object.
- **Risks/Study notes:** Ensure no implicit writes to 0/1/3/5.

### `rt_mask_85.h`
- **Purpose/Symbols:** RT mask `85`; writes `SV_Target0`, `2`, `4`, `6`.
- **Dependencies/Integration:** Included via generated combined header.
- **Risks/Study notes:** Sparse quartet is sensitive to optimizer dead-output transformations.

### `rt_mask_86.h`
- **Purpose/Symbols:** RT mask `86`; writes `SV_Target1`, `2`, `4`, `6`.
- **Dependencies/Integration:** Retrieved by index in `rt_masks`.
- **Risks/Study notes:** Check declaration ordering under mixed slot groups.

### `rt_mask_87.h`
- **Purpose/Symbols:** RT mask `87`; writes `SV_Target0`, `1`, `2`, `4`, `6`.
- **Dependencies/Integration:** Member of autogenerated MRT permutations.
- **Risks/Study notes:** Slot3 and slot5 intentionally absent; good negative assertions.

### `rt_mask_88.h`
- **Purpose/Symbols:** RT mask `88`; writes `SV_Target3`, `4`, `6`.
- **Dependencies/Integration:** Standard generated header pattern.
- **Risks/Study notes:** Verifies slot3/4 adjacency plus high slot6.

### `rt_mask_89.h`
- **Purpose/Symbols:** RT mask `89`; writes `SV_Target0`, `3`, `4`, `6`.
- **Dependencies/Integration:** Indexed by mask value in combined array.
- **Risks/Study notes:** Mixed low + high triplet tests attachment state packing.

### `rt_mask_9.h`
- **Purpose/Symbols:** RT mask `9`; writes `SV_Target0`, `3`.
- **Dependencies/Integration:** Simple sparse low mask variant.
- **Risks/Study notes:** Useful minimal non-contiguous baseline.

### `rt_mask_90.h`
- **Purpose/Symbols:** RT mask `90`; writes `SV_Target1`, `3`, `4`, `6`.
- **Dependencies/Integration:** Autogenerated static DXBC object.
- **Risks/Study notes:** Ensure slot1 path intact while slot0 absent.

### `rt_mask_91.h`
- **Purpose/Symbols:** RT mask `91`; writes `SV_Target0`, `1`, `3`, `4`, `6`.
- **Dependencies/Integration:** Combined-table lookup entry.
- **Risks/Study notes:** Dense sparse blend; confirm five declarations and writes stay in sync.

### `rt_mask_92.h`
- **Purpose/Symbols:** RT mask `92`; writes `SV_Target2`, `3`, `4`, `6`.
- **Dependencies/Integration:** One autogenerated permutation.
- **Risks/Study notes:** Mid-range contiguous + high slot is a useful attachment-binding test.

### `rt_mask_93.h`
- **Purpose/Symbols:** RT mask `93`; writes `SV_Target0`, `2`, `3`, `4`, `6`.
- **Dependencies/Integration:** Selected through `rt_masks[93]`.
- **Risks/Study notes:** Ensure slot1/5 remain untouched.

### `rt_mask_94.h`
- **Purpose/Symbols:** RT mask `94`; writes `SV_Target1`, `2`, `3`, `4`, `6`.
- **Dependencies/Integration:** Generated DXBC + static wrapper.
- **Risks/Study notes:** Five-output variant helps validate descriptor write masks.

### `rt_mask_95.h`
- **Purpose/Symbols:** RT mask `95`; writes `SV_Target0`, `1`, `2`, `3`, `4`, `6`.
- **Dependencies/Integration:** High-coverage permutation in table.
- **Risks/Study notes:** Large output set with missing slot5 is strong regression detector.

### `rt_mask_96.h`
- **Purpose/Symbols:** RT mask `96`; writes `SV_Target5`, `6`.
- **Dependencies/Integration:** High-slot pair variant.
- **Risks/Study notes:** Ensures upper bank outputs operate without lower-bank outputs.

### `rt_mask_97.h`
- **Purpose/Symbols:** RT mask `97`; writes `SV_Target0`, `5`, `6`.
- **Dependencies/Integration:** Included in combined mask array.
- **Risks/Study notes:** Sparse high-pair + low slot is sensitive to output compaction bugs.

### `rt_mask_98.h`
- **Purpose/Symbols:** RT mask `98`; writes `SV_Target1`, `5`, `6`.
- **Dependencies/Integration:** Same generated inclusion mechanism.
- **Risks/Study notes:** Validate correct handling of slot1 with upper slots only.

### `rt_mask_99.h`
- **Purpose/Symbols:** RT mask `99`; writes `SV_Target0`, `1`, `5`, `6`.
- **Dependencies/Integration:** Bank entry for mask-indexed shader choice.
- **Risks/Study notes:** Non-contiguous quartet useful for checking per-slot enable masks.

### `rt_mask_combined.h`
- **Purpose:** Aggregates all `rt_mask_0.h` … `rt_mask_255.h` headers and exposes `rt_masks[]` lookup table.
- **Important symbols/configuration:** `#pragma once`, exhaustive include list, `static const D3D12_SHADER_BYTECODE *rt_masks[]` indexed by mask integer.
- **Dependencies/Integration:** Central integration point for render-target mask tests; decouples runtime from file-level symbol names.
- **Risks:** Manual edits are risky; this file is autogenerated (`generate_rt_mask.py`), and include/index drift would mis-map masks.
- **Study notes:** Treat as generated index artifact; validate generation script determinism and table order invariants.

### `srgb_unorm_mismatch_ps.h`
- **Purpose:** Pixel shader DXBC for testing sRGB/UNORM mismatch behavior in render-target writes.
- **Important symbols/configuration:** `srgb_unorm_mismatch_ps_code_dxbc`, `srgb_unorm_mismatch_ps_dxbc`; contains arithmetic/branch-like instruction sequence and single `SV_Target` output.
- **Dependencies/Integration:** Paired with `srgb_unorm_mismatch_vs` in a targeted format-conversion correctness test.
- **Risks:** Binary-only shader makes intent opaque; color-space edge tests are sensitive to driver-specific conversions.
- **Study notes:** Best analyzed by disassembling DXBC to HLSL-like IR to confirm expected transfer function path.

### `srgb_unorm_mismatch_vs.h`
- **Purpose:** Vertex shader DXBC companion for the sRGB/UNORM mismatch test.
- **Important symbols/configuration:** `srgb_unorm_mismatch_vs_code_dxbc`, `srgb_unorm_mismatch_vs_dxbc`; input includes `SV_VertexID`, output `SV_Position`.
- **Dependencies/Integration:** Builds test geometry/projection feeding the mismatch pixel shader.
- **Risks:** Coordinate setup errors could invalidate PS-side conclusions.
- **Study notes:** Disassemble to verify clip-space triangle/quad generation from vertex ID math.

### `vs_flat_color.h`
- **Purpose:** Vertex shader producing simple geometry for flat-color render target tests.
- **Important symbols/configuration:** `vs_flat_color_code_dxbc`, `vs_flat_color_dxbc`; uses `SV_VertexID` to synthesize positions.
- **Dependencies/Integration:** Reusable VS for tests where PS behavior (not varying interpolation) is under test.
- **Risks:** Hardcoded vertex-ID math can be brittle if draw topology assumptions change.
- **Study notes:** Confirm emitted clip-space coordinates and winding in disassembly.

### `vs_gradient.h`
- **Purpose:** Vertex shader that outputs both position and varying coordinates for gradient-style tests.
- **Important symbols/configuration:** `vs_gradient_code_dxbc`, `vs_gradient_dxbc`; output signature includes `SV_Position` plus extra varying (e.g., TEXCOORD).
- **Dependencies/Integration:** Supports tests needing interpolation across the primitive.
- **Risks:** If varying semantics/order change, PS linkage can silently break.
- **Study notes:** Inspect OSGN linkage to ensure semantic indices match consuming PS expectations.

### `vs_no_attachments.h`
- **Purpose:** Vertex shader for scenarios with no color attachments, including array-indexed render target layer behavior.
- **Important symbols/configuration:** `vs_no_attachments_code_dxbc`, `vs_no_attachments_dxbc`; input includes `SV_VertexID` and `SV_InstanceID`; output includes `SV_Position` and `SV_RenderTargetArrayIndex`.
- **Dependencies/Integration:** Likely used to validate pipeline behavior when color RT count is zero or when rendering to layered targets.
- **Risks:** Layer index semantics are easy to mishandle across backends; no-attachment paths are less exercised.
- **Study notes:** Validate `SV_RenderTargetArrayIndex` write path and instance-to-layer mapping in backend translation.


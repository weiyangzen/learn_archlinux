# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/dsp/test_dsp_r2_precr_sra_r_ph_w.c

Source group: `group-036932-320ffbd1cd02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/dsp/Makefile`
- **Purpose:** Builds and runs MIPS DSP ASE TCG user-mode tests as standalone binaries.
- **Key config/symbols:** `CROSS=mips64el-unknown-linux-gnu-`, `SIM=qemu-mipsel`, `SIM_FLAGS=-cpu 74Kf`, `CFLAGS` enables `-mdsp -mdspr2`, little-endian O32 static linking.
- **Dependencies/integration:** Requires cross GCC toolchain + QEMU user emulator with 74Kf CPU model; `check` iterates `$(TESTCASES)` and executes each binary.
- **Risks/study notes:** Large explicit testcase list is brittle; static linking can fail if toolchain lacks static libs; no per-test isolation/reporting beyond process exit.

### FILE: `.../test_dsp_r1_absq_s_ph.c`
- Tests `absq_s.ph` packed halfword saturating absolute value; checks normal and `0x8000` saturation case.
- Uses inline asm + `assert`; integrates as pass/fail functional regression.
- Risk: only 2 vectors; no explicit DSP flag validation.

### FILE: `.../test_dsp_r1_absq_s_w.c`
- Tests `absq_s.w` word saturating abs including `INT_MIN -> INT_MAX`.
- Validates arithmetic results only.
- Risk: no DSP outflag check; limited operand coverage.

### FILE: `.../test_dsp_r1_addq_ph.c`
- Tests `addq.ph` packed halfword add and verifies DSP outflag via `rddsp` bit 20.
- Key symbols: `rs/rt/rd/dsp`, mixed overflow and non-overflow vectors.
- Risk: assumes specific outflag stickiness semantics without reset between all cases.

### FILE: `.../test_dsp_r1_addq_s_ph.c`
- Tests saturating packed halfword add `addq_s.ph` across positive/negative saturation cases.
- Reads `dsp` outflag bit 20 after saturating operations.
- Risk: repeated asserts rely on persistent DSP state unless overwritten by instruction behavior.

### FILE: `.../test_dsp_r1_addq_s_w.c`
- Tests saturating word add `addq_s.w` for normal and ±overflow.
- Integration: direct instruction-result regression.
- Risk: no `rddsp` flag assertions for saturation side effects.

### FILE: `.../test_dsp_r1_addsc.c`
- Tests `addsc` and carry/condition behavior via `rddsp` bit 13.
- Uses multi-output asm block combining arithmetic + DSP readback.
- Risk: narrow vectors; unclear portability of inline asm constraints.

### FILE: `.../test_dsp_r1_addu_qb.c`
- Tests `addu.qb` packed byte unsigned add with wrap and outflag bit 20 checks.
- Integration role: validates byte-lane arithmetic and DSP flag setting.
- Risk: does not reset DSP control between cases.

### FILE: `.../test_dsp_r1_addu_s_qb.c`
- Tests saturating unsigned byte add `addu_s.qb`, checking result and outflag bit 20.
- Dependencies: DSP ASE + `rddsp`.
- Risk: always expects outflag=1, so non-saturating-path behavior is not covered.

### FILE: `.../test_dsp_r1_addwc.c`
- Tests `addwc` with injected DSP carry via `wrdsp`; validates output and overflow flag.
- Important symbols: `dspi` input DSP state, `dspo` output.
- Risk: bitfield meaning is implicit; readability depends on DSP spec familiarity.

### FILE: `.../test_dsp_r1_bitrev.c`
- Tests `bitrev` transformation for one operand.
- Minimal dependency: inline asm + assert only.
- Risk: single test vector; no boundary patterns.

### FILE: `.../test_dsp_r1_bposge32.c`
- Tests branch-on-DSP-position `bposge32` control flow by preloading DSP with `wrdsp`.
- Integration: validates branch semantics in translated control flow.
- Risk: branch delay-slot nuances are architecture-specific; only two position values tested.

### FILE: `.../test_dsp_r1_cmp_eq_ph.c`
- Tests `cmp.eq.ph` condition bits in DSPControl (`rddsp`, bits 24..25 mask `0x03`).
- Purpose: verify packed halfword compare flag encoding.
- Risk: only equality extremes (all false/all true).

### FILE: `.../test_dsp_r1_cmp_le_ph.c`
- Tests `cmp.le.ph` and extracted condition mask from DSPControl.
- Integration: compare instruction + side-effect flags.
- Risk: limited mixed-lane cases.

### FILE: `.../test_dsp_r1_cmp_lt_ph.c`
- Tests strict less-than packed halfword compare via DSP condition bits.
- Risk: only two vectors; no signed-edge lane tests like `0x8000`.

### FILE: `.../test_dsp_r1_cmpgu_eq_qb.c`
- Tests `cmpgu.eq.qb` returning lane mask directly in `rd`.
- Checks partial and full match masks (`0x02`, `0x0F`).
- Risk: no DSP flag cross-check.

### FILE: `.../test_dsp_r1_cmpgu_le_qb.c`
- Tests unsigned-byte `<=` compare mask via `cmpgu.le.qb`.
- Integration: lane-wise compare decode.
- Risk: no corner values `0x00/0xFF` matrix coverage.

### FILE: `.../test_dsp_r1_cmpgu_lt_qb.c`
- Tests unsigned-byte `<` compare mask.
- Purpose: validate direct mask result paths (mixed true/false, all false).
- Risk: lacks randomized lane combinations.

### FILE: `.../test_dsp_r1_cmpu_eq_qb.c`
- Tests `cmpu.eq.qb` where result is in DSP condition bits (`rddsp>>24`).
- Integration: complements `cmpgu_*` direct-result style.
- Risk: no explicit DSP reset between compares.

### FILE: `.../test_dsp_r1_cmpu_le_qb.c`
- Tests `cmpu.le.qb` condition bits behavior.
- Both vectors expect `0x0F` true mask.
- Risk: does not test false outcomes.

### FILE: `.../test_dsp_r1_cmpu_lt_qb.c`
- Tests `cmpu.lt.qb` condition bits with mixed and equal vectors.
- Key output: nibble mask in DSPControl.
- Risk: narrow data diversity.

### FILE: `.../test_dsp_r1_dpaq_s_w_ph.c`
- Tests accumulator op `dpaq_s.w.ph` on `$ac1`; validates HI/LO and outflag bit 17.
- Dependencies: `mthi/mtlo/mfhi/mflo/rddsp`.
- Risk: single vector only.

### FILE: `.../test_dsp_r1_dpaq_sa_l_w.c`
- Extensive tests for `dpaq_sa.l.w` saturation/accumulation paths and outflag bit 17.
- Includes preloaded accumulators and explicit `wrdsp $0` resets.
- Risk: dense cases but hard to maintain due magic constants and repeated blocks.

### FILE: `.../test_dsp_r1_dpau_h_qbl.c`
- Tests `dpau.h.qbl` accumulate on low-byte lanes into `$ac1`.
- Verifies final HI/LO only.
- Risk: no overflow/flag checks.

### FILE: `.../test_dsp_r1_dpau_h_qbr.c`
- Tests `dpau.h.qbr` (alternate byte selection) accumulator behavior.
- Integration: lane-selection correctness.
- Risk: single input pair.

### FILE: `.../test_dsp_r1_dpsq_s_w_ph.c`
- Tests `dpsq_s.w.ph` subtract/accumulate into `$ac1` across two vectors.
- Validates precise HI/LO arithmetic.
- Risk: no DSP flag verification.

### FILE: `.../test_dsp_r1_dpsq_sa_l_w.c`
- Tests `dpsq_sa.l.w` with non-sat and sat paths; validates outflag bit 17 + HI/LO.
- Integration: critical for saturating accumulator semantics.
- Risk: only two scenarios.

### FILE: `.../test_dsp_r1_dpsu_h_qbl.c`
- Tests `dpsu.h.qbl` accumulator subtraction result.
- Minimal one-vector arithmetic regression.
- Risk: no flag/edge validation.

### FILE: `.../test_dsp_r1_dpsu_h_qbr.c`
- Tests `dpsu.h.qbr` variant lane selection.
- Purpose: verify qbr behavior differs from qbl.
- Risk: single vector.

### FILE: `.../test_dsp_r1_extp.c`
- Tests `extp` extraction with DSP pos/EFI interactions; uses `wrdsp` masks.
- Checks extracted value and EFI bit (bit 14).
- Risk: mixed use of full/partial `wrdsp` masks may hide dependence on prior state.

### FILE: `.../test_dsp_r1_extpdp.c`
- Tests `extpdp` plus position update (`pos=dsp&0x3F`) and EFI behavior.
- Includes zero case expecting `dsp==0x3F`.
- Risk: bitfield interpretation encoded inline, not documented.

### FILE: `.../test_dsp_r1_extpdpv.c`
- Variable-shift form `extpdpv`; validates pos and EFI.
- Dependencies: register shift operand `rs`.
- Risk: no large shift or sign-edge cases.

### FILE: `.../test_dsp_r1_extpv.c`
- Variable extraction `extpv`; checks value and EFI bit.
- Integration: complements immediate-form extp tests.
- Risk: only one `ac` shift value used.

### FILE: `.../test_dsp_r1_extr_r_w.c`
- Tests `extr_r.w` rounded extract from accumulator with saturation flag bit 23.
- Explicit DSP clear between cases via `wrdsp`.
- Risk: good coverage; still no negative shift immediates (not applicable in ISA).

### FILE: `.../test_dsp_r1_extr_rs_w.c`
- Tests `extr_rs.w` rounded+saturating extract, including INT_MIN/overflow behavior.
- Verifies bit 23 saturation indicator.
- Risk: repetitive boilerplate could hide copy/paste mistakes.

### FILE: `.../test_dsp_r1_extr_s_h.c`
- Tests `extr_s.h` saturated halfword extraction, both sat and non-sat.
- Clears DSP before some cases; checks outflag bit 23.
- Risk: mixed decimal/hex immediates reduce consistency.

### FILE: `.../test_dsp_r1_extr_w.c`
- Tests non-rounded `extr.w` with flag bit 23 behavior.
- Includes max positive and all-ones vectors.
- Risk: no direct validation of rounding difference versus `_r` variant.

### FILE: `.../test_dsp_r1_extrv_r_w.c`
- Tests variable-shift rounded extract `extrv_r.w`.
- Uses `wrdsp ... 0x01` and checks outflag bit 23.
- Risk: no `rs` beyond 31.

### FILE: `.../test_dsp_r1_extrv_rs_w.c`
- Tests variable-shift rounded+saturating extract `extrv_rs.w`.
- Covers sat and non-sat flows.
- Risk: `dsp` initial value not always explicitly reset before first use.

### FILE: `.../test_dsp_r1_extrv_s_h.c`
- Tests variable-shift saturated halfword extract `extrv_s.h`.
- Checks outflag bit 23 across several shifts.
- Risk: depends on prior DSP writes; partial-mask writes may preserve stale fields.

### FILE: `.../test_dsp_r1_extrv_w.c`
- Tests variable-shift `extrv.w` non-saturating extract.
- Includes resets and flag checks.
- Risk: fewer edge cases than fixed-immediate counterpart set.

### FILE: `.../test_dsp_r1_insv.c`
- Tests `insv` bitfield insertion driven by DSP `msb/lsb` control fields.
- Key config: `wrdsp %2,0x03` to set insertion control.
- Risk: control-field semantics implicit; no invalid-range tests.

### FILE: `.../test_dsp_r1_lbux.c`
- Tests indexed unsigned-byte load `lbux` from in-memory word.
- Dependencies: host endianness assumed little-endian target compile flags.
- Risk: pointer cast to `unsigned long` may be width-sensitive across ABIs.

### FILE: `.../test_dsp_r1_lhx.c`
- Tests indexed halfword signed load `lhx` and sign extension.
- Integration: memory access semantics under DSP ASE.
- Risk: depends on alignment/endian assumptions.

### FILE: `.../test_dsp_r1_lwx.c`
- Tests indexed word load `lwx`.
- Very simple correctness check.
- Risk: no unaligned/index offset scenarios.

### FILE: `.../test_dsp_r1_madd.c`
- Tests `madd` accumulation into `$ac1`.
- Verifies both HI/LO outputs.
- Risk: only tiny positive operands.

### FILE: `.../test_dsp_r1_maddu.c`
- Intended to test `maddu`, but asm uses `madd` (likely copy/paste defect).
- Integration risk: unsigned variant is effectively untested.
- Study note: compare with ISA/manual and patch opcode to `maddu`.

### FILE: `.../test_dsp_r1_main.c`
- Minimal smoke binary printing "hello world".
- Not a DSP semantic test; likely sanity compile/run artifact.
- Risk: can mask missing functional coverage if treated as real testcase.

### FILE: `.../test_dsp_r1_maq_s_w_phl.c`
- Tests `maq_s.w.phl` accumulator op and outflag bit 17 in saturation case.
- Contains non-sat and sat vector.
- Risk: no DSP reset before second case (relies on instruction behavior).

### FILE: `.../test_dsp_r1_maq_s_w_phr.c`
- Same as above for `.phr` lane selection.
- Verifies HI/LO + outflag.
- Risk: duplicated structure; easy drift across phl/phr tests.

### FILE: `.../test_dsp_r1_maq_sa_w_phl.c`
- Tests saturating accumulate `maq_sa.w.phl`; validates sat result and flag.
- Uses explicit saturated expected `0x7fffffff`.
- Risk: only one sat scenario.

### FILE: `.../test_dsp_r1_maq_sa_w_phr.c`
- `.phr` variant of saturating accumulate test.
- Confirms same saturation semantics with right halfword selection.
- Risk: no non-saturating control case in file.

### FILE: `.../test_dsp_r1_mfhi.c`
- Tests `mthi` then `mfhi` data path for `$ac1`.
- Purpose: register transfer correctness.
- Risk: trivial; no independence from other accumulators.

### FILE: `.../test_dsp_r1_mflo.c`
- File name suggests `mflo`, but asm uses `mthi`/`mfhi` (likely defect).
- Risk: LO-path remains untested here.
- Study note: should probably be `mtlo` + `mflo`.

### FILE: `.../test_dsp_r1_modsub.c`
- Tests `modsub` behavior with two operand patterns.
- Integration: verifies low-level arithmetic primitive.
- Risk: no DSP flag or edge-case checks.

### FILE: `.../test_dsp_r1_msub.c`
- Tests signed `msub` accumulator update.
- Checks deterministic HI/LO result.
- Risk: no overflow/flag validation.

### FILE: `.../test_dsp_r1_msubu.c`
- Tests unsigned `msubu`.
- Similar structure to `msub`; validates HI/LO only.
- Risk: only one vector.

### FILE: `.../test_dsp_r1_mthi.c`
- Tests writing accumulator HI via `mthi` and reading back.
- Purpose: transfer path correctness.
- Risk: single constant.

### FILE: `.../test_dsp_r1_mthlip.c`
- Tests `mthlip` effects on HI/LO and DSP pos field (`dsp & 0x3F`).
- Includes two initial `dsp` position values.
- Risk: no EFI/outflag checks.

### FILE: `.../test_dsp_r1_mtlo.c`
- File name suggests `mtlo`, but asm again uses `mthi`/`mfhi` (likely defect).
- Risk: LO write/read path not actually tested.
- Study note: likely intended `mtlo` + `mflo`.

### FILE: `.../test_dsp_r1_muleq_s_w_phl.c`
- Tests `muleq_s.w.phl` with sat and non-sat-like values; checks flag bit 21.
- Integration: multiply-equal saturating semantics.
- Risk: expected flag=1 for both vectors; may miss clear-flag path.

### FILE: `.../test_dsp_r1_muleq_s_w_phr.c`
- `.phr` counterpart of above.
- Validates value + bit21 outflag.
- Risk: same limited flag diversity.

### FILE: `.../test_dsp_r1_muleu_s_ph_qbl.c`
- Tests `muleu_s.ph.qbl` saturating unsigned multiply with bit21 check.
- Single vector.
- Risk: very narrow.

### FILE: `.../test_dsp_r1_muleu_s_ph_qbr.c`
- Tests `.qbr` variant for lane selection.
- Checks saturated result and outflag.
- Risk: only one operand pair.

### FILE: `.../test_dsp_r1_mulq_rs_ph.c`
- Tests `mulq_rs.ph` and bit21 saturation/rounding flag across two vectors.
- Uses `wrdsp $0` reset each case.
- Risk: no cases with mixed-lane overflow asymmetry.

### FILE: `.../test_dsp_r1_mult.c`
- Tests `mult $ac1, rs, rt` HI/LO result.
- Integration: baseline multiply-accumulator semantics.
- Risk: no negative operands.

### FILE: `.../test_dsp_r1_multu.c`
- Tests unsigned `multu` into `$ac1`.
- Same vector as signed test, so signed/unsigned distinction not stressed.
- Risk: weak differential coverage.

### FILE: `.../test_dsp_r1_packrl_ph.c`
- Tests `packrl.ph` recombination of halfwords from `rs/rt`.
- Single vector lane-order sanity test.
- Risk: no sign/overflow relevance.

### FILE: `.../test_dsp_r1_pick_ph.c`
- Tests `pick.ph` selection controlled by DSP condition bits (`wrdsp ... 0x10`).
- Covers mixed/all-rs/all-rt selection patterns.
- Risk: mask meaning implicit; no explicit `rddsp` verification.

### FILE: `.../test_dsp_r1_pick_qb.c`
- Tests byte-granularity selection `pick.qb` with mask extremes.
- Integration: condition-bit-controlled lane mux.
- Risk: no partial alternating mask case beyond all-0/all-1.

### FILE: `.../test_dsp_r1_preceq_w_phl.c`
- Tests `preceq.w.phl` pack/extend behavior.
- Single deterministic vector.
- Risk: no negative/edge halfword values.

### FILE: `.../test_dsp_r1_preceq_w_phr.c`
- Tests `.phr` variant.
- Purpose: right-half extraction path.
- Risk: minimal coverage.

### FILE: `.../test_dsp_r1_precequ_ph_qbl.c`
- Tests `precequ.ph.qbl` unsigned extension/packing.
- Integration: lane-selection transform correctness.
- Risk: one vector only.

### FILE: `.../test_dsp_r1_precequ_ph_qbla.c`
- Tests `.qbla` variant.
- Confirms alternate byte placement.
- Risk: no cross-check against other variants programmatically.

### FILE: `.../test_dsp_r1_precequ_ph_qbr.c`
- Tests `.qbr` variant output shape.
- Risk: single fixture.

### FILE: `.../test_dsp_r1_precequ_ph_qbra.c`
- Tests `.qbra` variant.
- Integration: completes variant family.
- Risk: expected constants are opaque without ISA table.

### FILE: `.../test_dsp_r1_preceu_ph_qbl.c`
- Tests signed/unsigned extraction form `preceu.ph.qbl`.
- Single mapping vector.
- Risk: no sign-boundary values.

### FILE: `.../test_dsp_r1_preceu_ph_qbla.c`
- Variant `.qbla` test.
- Purpose: byte-source permutation correctness.
- Risk: minimal breadth.

### FILE: `.../test_dsp_r1_preceu_ph_qbr.c`
- Variant `.qbr` test.
- Risk: single case.

### FILE: `.../test_dsp_r1_preceu_ph_qbra.c`
- Variant `.qbra` test.
- Risk: single case.

### FILE: `.../test_dsp_r1_precrq_ph_w.c`
- Tests `precrq.ph.w` lane pack from words.
- One expected packed result.
- Risk: no saturation/rounding variants.

### FILE: `.../test_dsp_r1_precrq_qb_ph.c`
- Tests `precrq.qb.ph` byte pack from halfwords.
- Integration: packing primitive correctness.
- Risk: only one vector.

### FILE: `.../test_dsp_r1_precrq_rs_ph_w.c`
- Tests rounded+saturating `precrq_rs.ph.w`; checks outflag bit 22.
- Covers normal and saturation cases with DSP reset.
- Risk: no explicit flag-clear validation after sat.

### FILE: `.../test_dsp_r1_precrqu_s_qb_ph.c`
- Tests saturating unsigned pack `precrqu_s.qb.ph` and outflag bit 22.
- Single vector with saturation.
- Risk: lacks non-sat comparison.

### FILE: `.../test_dsp_r1_raddu_w_qb.c`
- Tests reduction add of bytes `raddu.w.qb`.
- Purpose: horizontal sum correctness.
- Risk: single input.

### FILE: `.../test_dsp_r1_rddsp.c`
- Tests `wrdsp/rddsp` field readback with mask `0x3F`.
- Verifies ccond/outflag/efi/c/scount/pos decomposition.
- Risk: code sets `c_o` from bit 14 (same as `efi`), likely bug (should be bit 13).

### FILE: `.../test_dsp_r1_repl_ph.c`
- Tests immediate replicate halfword `repl.ph`.
- Two immediates tested.
- Risk: no sign-extension boundary discussion.

### FILE: `.../test_dsp_r1_repl_qb.c`
- Tests immediate replicate byte `repl.qb`.
- Single case.
- Risk: minimal.

### FILE: `.../test_dsp_r1_replv_ph.c`
- Tests variable replicate halfword `replv.ph` from low 16 bits.
- Risk: one vector.

### FILE: `.../test_dsp_r1_replv_qb.c`
- Tests variable replicate byte `replv.qb` from low 8 bits.
- Risk: one vector.

### FILE: `.../test_dsp_r1_shilo.c`
- Tests `shilo` on 64-bit accumulator with positive and negative shift immediates.
- Verifies HI/LO transformation.
- Risk: no out-of-range shift behavior.

### FILE: `.../test_dsp_r1_shilov.c`
- Variable-shift version `shilov`.
- Includes `rs=0xffffffff` to represent -1 shift.
- Risk: dependence on how shift amount is masked/interpreted.

### FILE: `.../test_dsp_r1_shll_ph.c`
- Tests lane-wise left shift `shll.ph` and outflag bit 22.
- Covers several shifts including max useful.
- Risk: all cases expect outflag=1 except none; limited clear-path checks.

### FILE: `.../test_dsp_r1_shll_qb.c`
- Tests `shll.qb` with 0,3,7 shifts and outflag checks.
- Integration: byte-lane shift overflow behavior.
- Risk: no negative tests on stale DSP outflag.

### FILE: `.../test_dsp_r1_shll_s_ph.c`
- Tests saturating left shift halfword `shll_s.ph`.
- Checks sat result and outflag bit22.
- Risk: one case only.

### FILE: `.../test_dsp_r1_shll_s_w.c`
- Tests saturating word shift with zero/sat-positive/sat-negative behavior.
- Reads outflag bit22.
- Risk: good basics; no random vectors.

### FILE: `.../test_dsp_r1_shllv_ph.c`
- Variable shift `shllv.ph`, verifies normal and overflow cases.
- Uses `rs` for shift amount.
- Risk: only two shift values.

### FILE: `.../test_dsp_r1_shllv_qb.c`
- Variable shift `shllv.qb` tests.
- Note: computes `resultdsp` but never asserts it; only `rd` checked.
- Risk: missing flag assertion reduces coverage.

### FILE: `.../test_dsp_r1_shllv_s_ph.c`
- Variable saturating shift `shllv_s.ph` with and without saturation.
- Checks outflag bit22.
- Risk: limited vector count.

### FILE: `.../test_dsp_r1_shllv_s_w.c`
- Variable saturating word shift.
- Risk: second case expects `resultdsp=0x01` even shift=0; likely stale-flag dependency not validated explicitly.

### FILE: `.../test_dsp_r1_shra_ph.c`
- Tests arithmetic right shift halfword immediate.
- Includes shift 3 and 0.
- Risk: no rounding/flag variant here.

### FILE: `.../test_dsp_r1_shra_r_ph.c`
- Tests rounded arithmetic right shift halfword.
- Confirms difference vs non-rounded path.
- Risk: minimal vectors.

### FILE: `.../test_dsp_r1_shra_r_w.c`
- Tests rounded arithmetic right shift word.
- Includes no-shift baseline.
- Risk: no extreme negative values beyond one constant.

### FILE: `.../test_dsp_r1_shrav_ph.c`
- Tests variable arithmetic right shift halfword.
- Two shift values.
- Risk: no large shift mask behavior.

### FILE: `.../test_dsp_r1_shrav_r_ph.c`
- Tests variable rounded halfword shift.
- Integration: variable+rounding path.
- Risk: minimal coverage.

### FILE: `.../test_dsp_r1_shrav_r_w.c`
- Tests variable rounded word shift.
- Includes zero-shift identity case.
- Risk: no DSP side-effect checks.

### FILE: `.../test_dsp_r1_shrl_qb.c`
- Tests logical right shift byte lanes immediate.
- Confirms shift 5 and identity shift 0.
- Risk: one base constant only.

### FILE: `.../test_dsp_r1_shrlv_qb.c`
- Variable version `shrlv.qb`.
- Purpose: lane-wise logical shift by register.
- Risk: no high shift values.

### FILE: `.../test_dsp_r1_subq_ph.c`
- Tests `subq.ph` with outflag bit20 extraction.
- Covers non-overflow and overflow-like case.
- Risk: only two vectors.

### FILE: `.../test_dsp_r1_subq_s_ph.c`
- Tests saturating packed halfword subtract with multiple sat outcomes.
- Resets DSP each case.
- Risk: no non-sat control in same file.

### FILE: `.../test_dsp_r1_subq_s_w.c`
- Tests saturating word subtract across sat/non-sat/equal edges.
- Checks outflag bit20 each case.
- Risk: reasonable but still deterministic-only.

### FILE: `.../test_dsp_r1_subu_qb.c`
- Tests unsigned byte subtract `subu.qb` and outflag bit20.
- Single vector.
- Risk: no no-borrow case.

### FILE: `.../test_dsp_r1_subu_s_qb.c`
- Tests saturating unsigned byte subtract `subu_s.qb`.
- Checks saturated zeros in some lanes + flag.
- Risk: one vector only.

### FILE: `.../test_dsp_r1_wrdsp.c`
- Tests `wrdsp/rddsp` write-read semantics and ccond truncation (`&0x0F`).
- Similar structure to `rddsp` test.
- Risk: same likely bit decode bug for `c_o` (uses bit14 instead of bit13).

### FILE: `.../test_dsp_r2_absq_s_qb.c`
- DSP R2: tests `absq_s.qb` and saturation outflag bit20.
- Covers non-sat and sat.
- Risk: small vector set.

### FILE: `.../test_dsp_r2_addqh_ph.c`
- Tests `addqh.ph` half-add packed halfword.
- Two vectors including signed values.
- Risk: no edge-case validation around rounding thresholds.

### FILE: `.../test_dsp_r2_addqh_r_ph.c`
- Tests rounded variant `addqh_r.ph`.
- Confirms behavior difference with odd LSB inputs.
- Risk: limited vectors.

### FILE: `.../test_dsp_r2_addqh_r_w.c`
- Tests rounded half-add word.
- Includes positive and negative pair.
- Risk: no overflow boundaries.

### FILE: `.../test_dsp_r2_addqh_w.c`
- Tests non-rounded half-add word.
- Integration: complements `_r` variant.
- Risk: limited.

### FILE: `.../test_dsp_r2_addu_ph.c`
- Tests R2 `addu.ph` with and without outflag bit20 event.
- Uses `rddsp` in second case.
- Risk: no explicit DSP reset before flagged case.

### FILE: `.../test_dsp_r2_addu_s_ph.c`
- Tests saturating `addu_s.ph` and flag.
- One non-sat, one sat-style case.
- Risk: narrow lane combinations.

### FILE: `.../test_dsp_r2_adduh_qb.c`
- Tests unsigned byte half-add `adduh.qb`.
- Two vectors.
- Risk: no direct rounding-variant comparison in-file.

### FILE: `.../test_dsp_r2_adduh_r_qb.c`
- Tests rounded unsigned byte half-add `adduh_r.qb`.
- Integration: verifies `_r` behavior.
- Risk: minimal cases.

### FILE: `.../test_dsp_r2_append.c`
- Tests bit append operation `append` with immediates 1 and 4.
- Uses `"+r"(rt)` in-place destination semantics.
- Risk: only low immediate values.

### FILE: `.../test_dsp_r2_balign.c`
- Tests byte align/merge `balign` with shift 1 and 3.
- Integration: lane/byte shuffle correctness.
- Risk: no shift 0 or max case.

### FILE: `.../test_dsp_r2_cmpgdu_eq_qb.c`
- Tests compare-and-write-mask `cmpgdu.eq.qb`, cross-checks `rd` and DSP ccond nibble.
- Purpose: verifies both architectural result channels agree.
- Risk: no explicit DSP clear.

### FILE: `.../test_dsp_r2_cmpgdu_le_qb.c`
- Tests `cmpgdu.le.qb` similarly (`rd` + DSP nibble).
- Includes full-true and mixed mask.
- Risk: limited lane diversity.

### FILE: `.../test_dsp_r2_cmpgdu_lt_qb.c`
- Tests `cmpgdu.lt.qb` mixed and equal cases.
- Integration: strict-lt semantics.
- Risk: only two vectors.

### FILE: `.../test_dsp_r2_dpa_w_ph.c`
- Tests `dpa.w.ph` accumulator add across signed patterns.
- Checks HI/LO only.
- Risk: no DSP flag checks.

### FILE: `.../test_dsp_r2_dpaqx_s_w_ph.c`
- Tests `dpaqx_s.w.ph` and outflag bit17.
- Includes note about sticky outflag persistence across cases.
- Risk: intentionally depends on sticky state; can hide incorrect clearing behavior unless separately tested.

### FILE: `.../test_dsp_r2_dpaqx_sa_w_ph.c`
- Tests saturating `dpaqx_sa.w.ph` with explicit DSP reset via `wrdsp`.
- Verifies saturation to `0x7fffffff` and flag.
- Risk: uses `assert(dsp >> 17 == ...)` style without masking lower bits.

### FILE: `.../test_dsp_r2_dpax_w_ph.c`
- Tests `dpax.w.ph` accumulator arithmetic with sign behavior.
- Two vectors.
- Risk: no flag path coverage.

### FILE: `.../test_dsp_r2_dps_w_ph.c`
- Tests subtract form `dps.w.ph` on accumulator.
- Validates deterministic HI/LO.
- Risk: no corner overflow checks.

### FILE: `.../test_dsp_r2_dpsqx_s_w_ph.c`
- Tests `dpsqx_s.w.ph` and outflag bit17 across non-sat/sat scenarios.
- Integration: subtract+cross+saturation path.
- Risk: limited cases.

### FILE: `.../test_dsp_r2_dpsqx_sa_w_ph.c`
- Tests saturating subtract variant `dpsqx_sa.w.ph`.
- Covers positive and negative saturation outputs.
- Risk: constants opaque; no comments for derivation.

### FILE: `.../test_dsp_r2_dpsx_w_ph.c`
- Tests `dpsx.w.ph` cross subtract accumulate result.
- Single vector.
- Risk: thin coverage.

### FILE: `.../test_dsp_r2_mul_ph.c`
- Tests packed halfword multiply `mul.ph` with outflag bit21 and DSP reset path.
- Covers overflow and non-overflow vector.
- Risk: expected hex formatting inconsistent but functional.

### FILE: `.../test_dsp_r2_mul_s_ph.c`
- Tests saturating packed multiply `mul_s.ph` with sat and non-sat cases.
- Includes explicit DSP clear before final case.
- Risk: no per-lane independent assertions.

### FILE: `.../test_dsp_r2_mulq_rs_w.c`
- Tests rounded+saturating word multiply `mulq_rs.w`; checks sat flag for `INT_MIN*INT_MIN`.
- Risk: only two cases.

### FILE: `.../test_dsp_r2_mulq_s_ph.c`
- Tests saturating packed halfword multiply `mulq_s.ph`.
- Includes non-sat and sat flag case.
- Risk: no DSP reset between cases.

### FILE: `.../test_dsp_r2_mulq_s_w.c`
- Tests saturating word multiply `mulq_s.w`.
- Similar structure to `_rs` variant but without rounding emphasis.
- Risk: limited differential coverage.

### FILE: `.../test_dsp_r2_mulsa_w_ph.c`
- Tests multiply-subtract-accumulate `mulsa.w.ph` into `$ac1`.
- Validates HI/LO expected arithmetic.
- Risk: no flags, one vector.

### FILE: `.../test_dsp_r2_mulsaq_s_w_ph.c`
- Tests saturating/quantized accumulate `mulsaq_s.w.ph`.
- Single deterministic accumulator check.
- Risk: saturation flag not checked.

### FILE: `.../test_dsp_r2_precr_qb_ph.c`
- Tests R2 `precr.qb.ph` packing transform.
- One vector.
- Risk: minimal breadth.

### FILE: `.../test_dsp_r2_precr_sra_ph_w.c`
- Tests `precr_sra.ph.w` immediate shifts 0 and 31.
- Uses in-place `rt`.
- Risk: no mid-range shifts.

### FILE: `.../test_dsp_r2_precr_sra_r_ph_w.c`
- Rounded variant `precr_sra_r.ph.w`.
- Same vectors as non-rounded.
- Risk: vectors may not expose rounding difference clearly.

### FILE: `.../test_dsp_r2_prepend.c`
- Tests `prepend` with shift 0 and 15.
- Purpose: bit concatenation correctness.
- Risk: no large-edge immediate beyond tested.

### FILE: `.../test_dsp_r2_shra_qb.c`
- Tests arithmetic right shift on byte lanes `shra.qb`.
- Includes positive and negative byte patterns.
- Risk: no variable-shift form in this file.

### FILE: `.../test_dsp_r2_shra_r_qb.c`
- Tests rounded byte arithmetic right shift `_r` variant.
- Confirms rounding effect.
- Risk: only shift=3.

### FILE: `.../test_dsp_r2_shrav_qb.c`
- Variable shift `shrav.qb`.
- Two vectors mirror immediate tests.
- Risk: only one shift amount.

### FILE: `.../test_dsp_r2_shrav_r_qb.c`
- Variable rounded shift `shrav_r.qb`.
- Confirms expected rounded outputs.
- Risk: no shift=0 identity case.

### FILE: `.../test_dsp_r2_shrl_ph.c`
- Tests logical right shift halfword `shrl.ph` immediate.
- Single vector.
- Risk: minimal coverage.

### FILE: `.../test_dsp_r2_shrlv_ph.c`
- Variable logical right shift halfword.
- Single vector and shift value.
- Risk: thin.

### FILE: `.../test_dsp_r2_subqh_ph.c`
- Tests half subtract packed halfword `subqh.ph`.
- Single vector.
- Risk: no rounding/edge checks.

### FILE: `.../test_dsp_r2_subqh_r_ph.c`
- Tests rounded half subtract `subqh_r.ph`.
- Single vector.
- Risk: no additional validation.

### FILE: `.../test_dsp_r2_subqh_r_w.c`
- Tests rounded half subtract word `subqh_r.w`.
- Single vector.
- Risk: narrow.

### FILE: `.../test_dsp_r2_subqh_w.c`
- Tests non-rounded half subtract word.
- Single vector.
- Risk: minimal.

### FILE: `.../test_dsp_r2_subu_ph.c`
- Tests unsigned halfword subtract `subu.ph` with and without borrow flag bit20.
- Integration: lane arithmetic + DSP outflag.
- Risk: only two vectors.

### FILE: `.../test_dsp_r2_subu_s_ph.c`
- Tests saturating unsigned halfword subtract.
- Checks result and outflag.
- Risk: one vector only.

### FILE: `.../test_dsp_r2_subuh_qb.c`
- Tests unsigned byte half-subtract `subuh.qb`.
- Single vector.
- Risk: minimal.

### FILE: `.../test_dsp_r2_subuh_r_qb.c`
- Tests rounded variant `subuh_r.qb` with two vectors.
- Integration: confirms rounding semantics.
- Risk: no flag behavior (if any) validated.

---

## Cross-file study notes (for this group)
- Most tests are **single-file self-contained ISA probes**: inline asm + constant vectors + `assert`, intended for TCG translation regression.
- DSP flag bits used repeatedly:
  - bit 20: add/sub overflow/borrow style flags in many lane ops.
  - bit 21: multiply saturation flags.
  - bit 22: shift/pack saturation flags.
  - bit 23: extract saturation/overflow.
  - bit 17: accumulator saturation/outflag in `dpa*/dps*`.
  - bits 24+ : compare condition masks.
- Recurrent risks:
  - likely copy/paste defects (`maddu`, `mflo`, `mtlo` tests appear mismatched to filenames/opcodes),
  - sticky DSPControl state can leak between cases if not reset,
  - sparse vectors may miss translator corner bugs.
- Integration role in repo: this directory is a **broad opcode conformance matrix** for MIPS DSP r1/r2 user-mode under `qemu-mipsel -cpu 74Kf`.


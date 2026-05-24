# Research: sources/graphics/mesa/src/intel/executor/examples/gfx30.scalar_reg.lua

Source group: `group-021526-e519d8340d14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/intel/executor/examples/bfi.lua`
- **Purpose:** Minimal validation of `bfi1`/`bfi2` emission and behavior by comparing GPU result to a Lua bit-manipulation model.
- **Important symbols/config:** `devinfo.verx10 < 110` gate (requires Gfx11+), `BFI_simulation(a,b,c,d)` reference implementation (`width/offset` masked to 5 bits), `BFI()` shader using `@read/@write`.
- **Dependencies:** Runtime-provided `devinfo`, `execute`, Lua bitwise operators, `dump/print`.
- **Integration role:** ISA bring-up/regression example for bitfield insert sequence in executor.
- **Risks:** Header comment says BFI may exist on Gfx9 but script hard-fails before Gfx11, so coverage gap; edge cases like `width=0` and `width=31` depend on shift semantics.
- **Study notes:** `bfi1` computes control/intermediate (`g5`), `bfi2` applies insertion with source payload/masked destination.

## FILE: `sources/graphics/mesa/src/intel/executor/examples/bfloat.lua`
- **Purpose:** Demonstrates practical BF16 dataflow constraints and workarounds on Intel ISA.
- **Important symbols/config:** Uses packed/unpacked BF moves, `add` with `-0.0f` (`0x80000000`) for F->BF conversion preserving NaN and `-0.0`, `shl ... 16` as BF->F bit expansion workaround, final expected lane outputs `{0,4,8,...,28}`.
- **Dependencies:** `execute`, `dump`, assembler pseudo-ops/macros.
- **Integration role:** Behavioral documentation test for BF16 operand legality and conversion patterns.
- **Risks:** Relies on instruction-specific quirks (unsupported direct BF<->F conversions); could break if assembler/hardware support changes.
- **Study notes:** Key rule shown: non-DPAS ops need packed BF and at least one non-BF operand.

## FILE: `sources/graphics/mesa/src/intel/executor/examples/dp4a.lua`
- **Purpose:** Reproduces PRM DP4A scalar example in SIMD form.
- **Important symbols/config:** `devinfo.ver < 12` gate, Lua `DP4A(a,b,c)` oracle, assembly `dp4a(8)` over packed bytes from `0x0102037F`, accumulator seed `50`.
- **Dependencies:** `devinfo`, `execute`.
- **Integration role:** Sanity check that DP4A arithmetic matches documented dot-product accumulation.
- **Risks:** Uses `UD` types while semantic intent is signed/char4-like from comments; interpretation assumptions matter.
- **Study notes:** Expected scalar lane result is `16193`.

## FILE: `sources/graphics/mesa/src/intel/executor/examples/dpas.bf_f.lua`
- **Purpose:** DPAS matrix multiply-add example with BF16 inputs and FP32 accumulate/output.
- **Important symbols/config:** Gates `has_dpas` and `has_bfloat16`; dimensions `M=8`, `K=16`, `N=16 on ver>=20 else 8`; `dpas.8x8(exec_size)` where `exec_size` is `16` or `8`.
- **Dependencies:** `mod/gen` (GRF load/write codegen), `mod/matrix` (matrix creation/layout conversion), `execute`.
- **Integration role:** Reference for BF16 cooperative-style matrix layout and DPAS invocation contract.
- **Risks:** Correctness depends on `to_interleaved_row_major(2)` layout; silent wrong answers if packing/layout mismatched.
- **Study notes:** `B` is diagonal with BF16 one, so output should resemble passthrough of `A` (plus `C=0`) within tile bounds.

## FILE: `sources/graphics/mesa/src/intel/executor/examples/dpas.hf_f.lua`
- **Purpose:** Same DPAS pipeline as BF case, but with FP16 (`HF`) inputs and FP32 output.
- **Important symbols/config:** Only `has_dpas` gate; `one_hf=0x3c00`; `to_interleaved_row_major(2)`; `dpas.8x8(16|8)` chosen by `devinfo.ver >= 20`.
- **Dependencies:** `mod/gen`, `mod/matrix`, `execute`.
- **Integration role:** FP16 variant reference for DPAS usage and data packing.
- **Risks:** Same interleaved-layout sensitivity as BF example; no explicit numeric verification beyond printed matrix.
- **Study notes:** Useful A/B comparison against BF script to isolate datatype effects.

## FILE: `sources/graphics/mesa/src/intel/executor/examples/dpas.ub_ud.lua`
- **Purpose:** Integer DPAS path: unsigned-byte multiplicands with unsigned-dword accumulate/output.
- **Important symbols/config:** `K=32`, packing factor effectively `4` via `to_interleaved_row_major(4)`, `dpas.8x8(16|8)` by hardware generation.
- **Dependencies:** `mod/gen`, `mod/matrix`, `execute`.
- **Integration role:** Covers non-floating DPAS mode and its different K/packing requirements.
- **Risks:** Wider K and packing increase risk of layout or stride mistakes; script prints result without hard assertion.
- **Study notes:** Mirrors HF/BF structure, so differences are primarily type and packing-factor related.

## FILE: `sources/graphics/mesa/src/intel/executor/examples/gfx30.scalar_reg.lua`
- **Purpose:** Demonstrates Xe3 scalar ARF (`s0`) semantics and SEND payload indirection.
- **Important symbols/config:** `devinfo.ver < 30` gate; scalar destination restricted to `mov`; alignment/offset behavior; `r[s0.16]` byte-indexed register list for SEND; expected first 4 words checked.
- **Dependencies:** `execute`, `dump`, hardware support for scalar ARF and SEND forms.
- **Integration role:** Feature probe/example for new scalar register programming model and message payload gathering.
- **Risks:** Highly generation-specific and instruction-restriction-sensitive; SEND descriptors are opaque and fragile if encoding assumptions drift.
- **Study notes:** Script highlights contrast: `s0.N` in `mov` uses scalar elements, but `r[s0.byte_offset]` for SEND uses byte indexing.

## FILE: `sources/graphics/mesa/src/intel/executor/examples/help_example.lua`
- **Purpose:** Minimal tutorial example matching executor help text.
- **Important symbols/config:** Initializes memory at index `42`, reads it, adds lane id (`@id g3`) via SIMD `add(8)`, writes back.
- **Dependencies:** `execute`, `dump`.
- **Integration role:** Onboarding sample for pseudo-instructions `@mov/@read/@id/@write/@eot`.
- **Risks:** No assertions; intended illustrative rather than strict test.
- **Study notes:** Good first script to understand executor data model (sparse input map keyed by indices).

## FILE: `sources/graphics/mesa/src/intel/executor/examples/matmul.lua`
- **Purpose:** CLI tool for DPAS-backed matrix multiplication `D = A*B + C` with formats `HF/F`, `BF/F`, `UB/UD`, plus optional Octave verification.
- **Important symbols/config:**  
  `devinfo.has_dpas` gate; dynamic `exec_size` (`16` for Gfx20+, else `8`); `packing_factor` (`2` for HF/BF, `4` for UB); max-dimension limits derived from hardware+format; file parser with dimension consistency checks; encoding via `mod/fp`; DPAS source generation via `mod/gen`; optional verification via `which octave` and temporary files.
- **Dependencies:** `mod/gen`, `mod/matrix`, `mod/fp`, `execute`, shell `octave` (optional).
- **Integration role:** Most complete example; acts as functional harness, format validator, and semi-reference implementation for DPAS matrix data preparation.
- **Risks:**  
  Input parsing uses `tonumber` (raw-float-hex expectation in help may be ambiguous); verification tolerance is coarse and HF/BF verification is approximate (explicit TODO notes); relies on `os.tmpname` and shell invocation; duplicate `local exec_size` declaration could confuse maintenance.
- **Study notes:** Core learning points are matrix zero-padding strategy, interleaved B layout, and format-dependent encode/decode path before/after DPAS.

## FILE: `sources/graphics/mesa/src/intel/executor/examples/nop.lua`
- **Purpose:** Smallest possible executor program (`nop` then `@eot`).
- **Important symbols/config:** No inputs/outputs; only instruction stream.
- **Dependencies:** `execute`.
- **Integration role:** Smoke test for parser/execution pipeline.
- **Risks:** No observable output, so limited diagnostic value.
- **Study notes:** Useful to isolate startup/assembly failures from data-path issues.

## FILE: `sources/graphics/mesa/src/intel/executor/examples/srnd_edge_cases.lua`
- **Purpose:** Edge-case validation for stochastic rounding (`srnd`) from F32 to HF16 and back.
- **Important symbols/config:** `devinfo.ver >= 20` requirement; curated inputs: `±0`, `±FLT_MAX`, smallest normal, NaN, `±inf`; random source register initialized to constant `42`; expected bit patterns asserted.
- **Dependencies:** `execute`, `dump`.
- **Integration role:** Deterministic correctness test around exceptional IEEE values under `srnd`.
- **Risks:** Assumes deterministic handling for chosen random source and special values; behavior could differ across implementations if spec interpretation changes.
- **Study notes:** Documents that `FLT_MAX` overflows to HF infinity and tiny normals underflow to zero.

## FILE: `sources/graphics/mesa/src/intel/executor/examples/srnd_randomized.lua`
- **Purpose:** Statistical experiment for stochastic rounding bias/distribution.
- **Important symbols/config:** `N=64` samples, fixed F32 value near halfway (`1.0007`), random data buffer from `math.randomseed(os.time())`, counts outputs equal to `0x3C01` (up) vs `0x3C00` (down).
- **Dependencies:** `execute`, Lua RNG/time, `dump`.
- **Integration role:** Non-deterministic quality check that rounding splits between neighboring HF encodings.
- **Risks:** Non-reproducible due to time-based seed; small sample size; `math.random(1 << 32)` may have Lua-implementation limits.
- **Study notes:** Script can be toggled to alternate input (`1.0003`) to probe different rounding behavior.

## FILE: `sources/graphics/mesa/src/intel/executor/examples/test.lua`
- **Purpose:** Basic read-modify-write vector test over 8 dwords.
- **Important symbols/config:** Initializes `data[i]=i*4`; shader reads by id pointer, adds `0x100`, writes back.
- **Dependencies:** `execute`, `dump`.
- **Integration role:** Core sanity check for memory read/write and SIMD ALU path.
- **Risks:** No explicit pass/fail assertion.
- **Study notes:** Similar structure to help example but with contiguous initialized data.

## FILE: `sources/graphics/mesa/src/intel/executor/examples/test_matmul.sh`
- **Purpose:** Batch runner for `matmul.lua` across multiple data formats/sizes, including rectangular/small cases.
- **Important symbols/config:** Requires `executor` in `PATH`; `set -e`; heavy use of process substitution with inline matrices; runs UB/UD, HF/F, BF/F scenarios; prints “All tests passed!” at end.
- **Dependencies:** Bash, `executor`, `matmul.lua`; optional Octave indirectly via `matmul.lua`.
- **Integration role:** Convenience regression script to exercise matrix parser, dimension checks, format encoders, and DPAS execution.
- **Risks:** Environment-dependent (`bash` features, process substitution, executor availability); no golden-file diff beyond `matmul.lua` internal behavior.
- **Study notes:** Includes both max-ish tiles and tiny matrices (`echo "22"`/`echo "1"`), useful for padding/dimension-path coverage.


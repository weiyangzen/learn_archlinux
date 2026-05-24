# Research: sources/graphics/mesa/src/freedreno/computerator/examples/stg_ldg_offset.asm

Source group: `group-020917-b0963a52ab12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/freedreno/computerator/examples/branch.asm`
- **Purpose:** Minimal branch/control-flow example: initialize a value, conditionally overwrite it when invocation id `r0.x > 0`, then store per-thread result.
- **Important symbols/config:** `@localsize 16,1,1`, `@buf 16`, `@invocationid(r0.x)`, `@branchstack 1`, predicate `p0.x`, `br !p0.x, #endif`.
- **Dependencies:** Relies on assembler support for predicate compare/branch, branch stack declaration, and buffer store opcode `stib...u32.1`.
- **Integration role:** Serves as a correctness probe for basic branching and predicate inversion behavior in `computerator`/Freedreno ISA tooling.
- **Risks:** Assumes one branch stack entry is sufficient; if branch handling changes, this is an early regression detector. No synchronization issues due to per-invocation independent writes.
- **Study notes:** Compare output index `0` vs `1..15` to validate taken/not-taken paths (`0x87654321` only at invocation 0, otherwise `0x12345678`).

### `sources/graphics/mesa/src/freedreno/computerator/examples/buf-init.asm`
- **Purpose:** Demonstrates buffer initialization via `@buf` literal data and in-kernel load/modify/store.
- **Important symbols/config:** `@localsize 8,1,1`, `@buf 8 1..8`, `ldib...u32.4`, `(sy)add.u ... +5`, `stib...u32.4`.
- **Dependencies:** Depends on typed 4-component buffer load/store forms and immediate buffer backing by `computerator`.
- **Integration role:** Quick sanity test for host-provided initial buffer contents and vectorized memory ops.
- **Risks:** Uses `.4` accesses with thread index as coordinate; layout assumptions are implicit and ISA-specific.
- **Study notes:** Expected transformed sequence is original values offset by `+5` per component path actually loaded/stored.

### `sources/graphics/mesa/src/freedreno/computerator/examples/early_preamble.asm`
- **Purpose:** Exercises early preamble execution (`shps`/`shpe`) to populate constants before main body runs.
- **Important symbols/config:** `@earlypreamble`, labels `l_preamble_end`, `stc.u32 c[0], r48.x, 4`, later reads from `(r)c0.x`.
- **Dependencies:** Requires hardware/toolchain support for shader preamble instructions and constant file writes.
- **Integration role:** Validates preamble-to-main data handoff and uniform-like constant staging.
- **Risks:** Timing/order sensitive; missing or broken preamble semantics would produce wrong constant replication.
- **Study notes:** Main phase repeatedly moves `c0.x` into `r1.x`; output should reflect preamble-written constant lane.

### `sources/graphics/mesa/src/freedreno/computerator/examples/invocationid.asm`
- **Purpose:** Basic smoke test that invocation id plumbing works and can be used as store index/data.
- **Important symbols/config:** `@invocationid(r0.x)`, `mov r0.y, r0.x`, `stib...u32.1 r0.x, r0.y, 0`.
- **Dependencies:** Depends on builtin mapping of invocation id and scalar untyped store.
- **Integration role:** Canonical “thread id echo” program often used to validate dispatch and indexing.
- **Risks:** Minimal; mostly detects severe ABI/register mapping issues.
- **Study notes:** For `@localsize 32`, expect buffer entries `0..31` written with matching values.

### `sources/graphics/mesa/src/freedreno/computerator/examples/localmem.asm`
- **Purpose:** Demonstrates local/shared memory (`@localmem`) write then read across control-flow join.
- **Important symbols/config:** `@localmem 4`, `getone #l_all`, `stlw.u32 l[...]`, `(jp)ldlw.u32 ...`, `@branchstack 1`.
- **Dependencies:** Requires local memory opcodes and one-thread path control primitive (`getone`).
- **Integration role:** Validates LDS/shared-memory path plus control-flow reconvergence behavior.
- **Risks:** Potential race/undefined behavior if assumptions about which lane executes `getone` differ; no explicit barrier besides control semantics.
- **Study notes:** Intended pattern: one invocation stores `5` to local memory, all invocations load same slot and write to output.

### `sources/graphics/mesa/src/freedreno/computerator/examples/pvtmem.asm`
- **Purpose:** Tests private memory (`@pvtmem`) round-trip store/load for a single invocation.
- **Important symbols/config:** `@pvtmem 4`, `stp.u32 p[...]`, `ldp.u32`, final global store.
- **Dependencies:** Depends on private-memory backing and addressing syntax `p[r0.x + 0]`.
- **Integration role:** Isolates private spill/scratch path independent of shared/global memory complexity.
- **Risks:** Very narrow coverage (single offset, one value); won’t expose alignment/stride corner cases.
- **Study notes:** Expected output is `0x12345678`, proving pvtmem store/load fidelity.

### `sources/graphics/mesa/src/freedreno/computerator/examples/simple.asm`
- **Purpose:** Mixed instruction sample touching constants, arithmetic, conversions, address register use, indirect register read, and store.
- **Important symbols/config:** `cov.u32s16 hr4.x, r2.x`, `mova a0.x, hr4.x`, `(ul)mov ... r<a0.x>`, then `stib`.
- **Dependencies:** Requires half-register file (`hr*`), address register `a0`, and indirect register indexing support.
- **Integration role:** Broad “does many core datapath features still assemble/execute” example.
- **Risks:** Indirect register read is architecture-sensitive; subtle hazards if register indexing rules change.
- **Study notes:** With `c0.x/c0.y` both zero, indirect index becomes 0, so `r<a0.x>` should resolve to `r0.x` at that point.

### `sources/graphics/mesa/src/freedreno/computerator/examples/stg_ldg_offset.asm`
- **Purpose:** Validates global memory (`stg/ldg`) with computed address expressions and offsets.
- **Important symbols/config:** `@buf 128 (c2.x)` exposes base via constants, address form `g[r1.x+r0.y<<4+2<<2]`.
- **Dependencies:** Depends on address-generation semantics, global memory instructions, and const-fed base pointer.
- **Integration role:** Regression test for complex address lowering and read-modify-write in global space.
- **Risks:** Address expression precedence/encoding mistakes can silently target wrong locations.
- **Study notes:** Flow: write `0xff` at slot+2, read back, increment, store to slot+1.

### `sources/graphics/mesa/src/freedreno/computerator/examples/test-flut.sh`
- **Purpose:** Scripted generator/runner for float-literal (`add.f`) behavior across full and half forms.
- **Important symbols/config:** `gen_shader`, mode switch (`full` vs `half`), conversion op choice (`mov.u32u32` vs `cov.u16u32`), loop `seq 0 16`.
- **Dependencies:** Bash, local `./computerator` binary, assembler accepting stdin.
- **Integration role:** Lightweight fuzz-like sweep over immediates to spot literal/conversion encoding issues.
- **Risks:** No automatic pass/fail parser; human inspection or `-d` output interpretation needed.
- **Study notes:** Good starting point for extending literal edge-case coverage (NaN/Inf/negative/subnormal style immediates).

### `sources/graphics/mesa/src/freedreno/computerator/examples/test-opcodes.sh`
- **Purpose:** Differential test harness for folded half/full widening/narrowing across many opcode templates.
- **Important symbols/config:** Instruction template arrays (`f2f_instrs`, `f2i_instrs`, `i2i_instrs`), `expand_test`, `check_results`.
- **Dependencies:** Bash utilities (`grep`, `head`, `xargs`, `cut`, `sleep`), `./computerator`.
- **Integration role:** Core correctness net for precision-conversion folding in assembler/backend execution.
- **Risks:** Parsing is fragile (assumes first tabbed output line format); comments note known timing flakiness requiring `sleep 0.1`.
- **Study notes:** Control-vs-test matrix is solid; adding explicit exit-on-fail or structured output would improve CI use.

### `sources/graphics/mesa/src/freedreno/computerator/examples/test-regfile.sh`
- **Purpose:** Empirical probe for register file pressure effects on wave scheduling/occupancy.
- **Important symbols/config:** Uses `getwid.u32` (a6xx+), varies highest live register via `r$n.w`, compares logs with `diff`.
- **Dependencies:** Bash, `./computerator`, hardware support for `getwid`.
- **Integration role:** Performance/architecture characterization helper rather than pure functional test.
- **Risks:** Hardware-specific and heuristic; relies on stable runtime behavior and textual output determinism.
- **Study notes:** Breakpoint `Changes at rN` approximates where register footprint alters wave residency.

### `sources/graphics/mesa/src/freedreno/computerator/examples/ubo.asm`
- **Purpose:** Demonstrates two UBO bindings plus early preamble copy of UBO0 into constants, then combines with UBO1 data.
- **Important symbols/config:** `@ubo` declarations, `@earlypreamble`, `ldc.4.k.imm c[a1.x], 0, 0`, main `ldc.offset0.4.imm r1.x, 0, 1`, add with `c0.x`.
- **Dependencies:** Requires UBO loader instructions, preamble control, constant-file writes, and vector store.
- **Integration role:** Validates UBO access paths and preamble-mediated constant staging in one sample.
- **Risks:** Semantics of `a1`/constant addressing are easy to misread; portability across ISA generations may vary.
- **Study notes:** Conceptually computes `UBO1 + UBO0_lane0` per component before writing output buffer.


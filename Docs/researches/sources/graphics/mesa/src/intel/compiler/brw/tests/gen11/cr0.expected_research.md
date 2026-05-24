# Research: sources/graphics/mesa/src/intel/compiler/brw/tests/gen11/cr0.expected

Source group: `group-021486-9f3a4752a61d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/compiler/brw/tests/gen11/cr0.asm`
- **Purpose:** Assembly test input validating Gen11 encoding of `and`/`or` operations targeting the special control register `cr0`.
- **Important symbols/configuration:** Uses `cr0<1>UD` destination, `cr0<0,1,0>UD` source, immediate UD masks/constants, and `{ align1 1N switch }` control options.
- **Dependencies:** Depends on Intel BRW assembler/parser support for special-register operands, immediate encoding, and instruction options (`align1`, `switch`).
- **Integration role:** Source side of an assembler golden test; output bytes are checked against `cr0.expected`.
- **Risks:** Very encoding-sensitive; any backend change in control-register handling or option bits can break golden output. Bit-mask intent is implicit and easy to misread.
- **Study notes:** The `and` masks clear specific `cr0` bits (`0x480`, `0x80`, `0x30`, `0x400` patterns), while `or` sets `0x400`, `0x30`, `0x80`, covering complementary bit-manipulation cases.

### `sources/graphics/mesa/src/intel/compiler/brw/tests/gen11/cr0.expected`
- **Purpose:** Golden machine-code bytes expected from assembling `cr0.asm`.
- **Important symbols/configuration:** 7 instruction encodings, one per line, each 16 bytes. Immediate values appear in little-endian byte order at the tail.
- **Dependencies:** Consumed by BRW test harness that assembles `.asm` and byte-compares with `.expected`.
- **Integration role:** Regression lock for Gen11 `cr0` instruction encoding and option bits.
- **Risks:** Brittle to legitimate encoding refactors (if encoding format changes intentionally, this file must be updated in sync).
- **Study notes:** First four lines start with `05` (`and`), last three with `06` (`or`), matching operation-class expectations from `cr0.asm`.

### `sources/graphics/mesa/src/intel/compiler/brw/tests/gen11/rol.asm`
- **Purpose:** Assembly test case for Gen11 `rol` (rotate-left) vector instruction encoding.
- **Important symbols/configuration:** `rol(16)` with destination `g3<1>UD`, source data `g2<0,1,0>UD`, rotate amount from `g2.1<0,1,0>UD`, `{ align1 1H }`.
- **Dependencies:** Requires assembler support for ternary-like rotate form using register-provided rotate counts and SIMD16 regioning.
- **Integration role:** Input for a single-instruction golden test paired with `rol.expected`.
- **Risks:** Subregister source (`g2.1`) and SIMD width/options are common failure points in encoder changes.
- **Study notes:** Useful minimal case for opcode discrimination versus `ror`, since operands/options are otherwise identical.

### `sources/graphics/mesa/src/intel/compiler/brw/tests/gen11/rol.expected`
- **Purpose:** Golden encoded bytes for `rol.asm`.
- **Important symbols/configuration:** Single 16-byte instruction line.
- **Dependencies:** Used by the same assembler test comparator flow as other `.expected` files.
- **Integration role:** Ensures stable Gen11 `rol` opcode/field encoding.
- **Risks:** Any opcode-table adjustments can invalidate this exact byte pattern.
- **Study notes:** Compare directly with `ror.expected`; most fields match except opcode-identifying byte(s).

### `sources/graphics/mesa/src/intel/compiler/brw/tests/gen11/ror.asm`
- **Purpose:** Assembly test case for Gen11 `ror` (rotate-right) encoding.
- **Important symbols/configuration:** Same operand/config shape as `rol.asm`: `ror(16) g3 <- g2, g2.1` with `{ align1 1H }`.
- **Dependencies:** Depends on encoder correctly selecting `ror` opcode while preserving identical operand/regioning semantics.
- **Integration role:** Companion input to validate rotate-direction opcode distinction.
- **Risks:** Easy for decoder/encoder logic to conflate `rol`/`ror` if opcode mapping regresses.
- **Study notes:** Strong A/B test against `rol.asm` because only mnemonic differs.

### `sources/graphics/mesa/src/intel/compiler/brw/tests/gen11/ror.expected`
- **Purpose:** Golden encoded bytes for `ror.asm`.
- **Important symbols/configuration:** Single 16-byte encoding line.
- **Dependencies:** Verified by byte-for-byte assembler test harness.
- **Integration role:** Confirms correct Gen11 `ror` opcode emission.
- **Risks:** Small, focused test; good for opcode regressions but does not cover broader rotate edge cases.
- **Study notes:** Diff vs `rol.expected` highlights opcode difference (`0e` vs `0f` leading byte), with other fields aligned to shared operands/options.


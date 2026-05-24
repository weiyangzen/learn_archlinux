# Research: sources/virtualization-containers/qemu/tests/decode/err_pattern_group_overlap1.decode

Source group: `group-036820-83e0b93a1cdc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/decode/err_argset1.decode`
- **Purpose:** Negative test for duplicate argset member names.
- **Important symbols/config:** `&args a a` (same member repeated).
- **Dependencies/integration:** Parsed by `scripts/decodetree.py` under `meson.build` `err_tests`; expected to fail.
- **Risks/study notes:** Confirms argset schema uniqueness validation.

### `sources/virtualization-containers/qemu/tests/decode/err_argset2.decode`
- **Purpose:** Negative test for invalid argset member identifier.
- **Important symbols/config:** `&args a b c d0 0e` (`0e` starts with digit; invalid name).
- **Dependencies/integration:** Error-path test in decodetree suite.
- **Risks/study notes:** Guards tokenizer/identifier rules for arg members.

### `sources/virtualization-containers/qemu/tests/decode/err_field1.decode`
- **Purpose:** Negative test for malformed field declaration syntax.
- **Important symbols/config:** `%field asdf` (missing valid bit spec form).
- **Dependencies/integration:** `err_tests` decode grammar validation.
- **Risks/study notes:** Ensures strict `%field` grammar enforcement.

### `sources/virtualization-containers/qemu/tests/decode/err_field10.decode`
- **Purpose:** Negative test for format referencing undefined field.
- **Important symbols/config:** `%field1 field2:3` then `@fmt ... %field1`; `field2` is never defined.
- **Dependencies/integration:** Validates symbol resolution across `%field`, `@fmt`, and pattern lines.
- **Risks/study notes:** Prevents late-bound undefined subfield references.

### `sources/virtualization-containers/qemu/tests/decode/err_field2.decode`
- **Purpose:** Negative test for invalid field width.
- **Important symbols/config:** `%field 0:33` (exceeds 32-bit instruction width assumption).
- **Dependencies/integration:** Width-check error path in parser/validator.
- **Risks/study notes:** Confirms bounds checks on slice width.

### `sources/virtualization-containers/qemu/tests/decode/err_field3.decode`
- **Purpose:** Negative test for invalid field position+width combination.
- **Important symbols/config:** `%field 31:2` (overruns available bits).
- **Dependencies/integration:** Field-range validator.
- **Risks/study notes:** Prevents out-of-range extraction definitions.

### `sources/virtualization-containers/qemu/tests/decode/err_field4.decode`
- **Purpose:** Negative test for duplicate field names.
- **Important symbols/config:** Two `%field 0:1` declarations with same name.
- **Dependencies/integration:** Symbol table uniqueness checks.
- **Risks/study notes:** Ensures deterministic field lookup.

### `sources/virtualization-containers/qemu/tests/decode/err_field5.decode`
- **Purpose:** Negative test for duplicate field function specifier.
- **Important symbols/config:** `%field 0:1 !function=a !function=a`.
- **Dependencies/integration:** Option parsing for field metadata.
- **Risks/study notes:** Catches repeated attributes early.

### `sources/virtualization-containers/qemu/tests/decode/err_field6.decode`
- **Purpose:** Negative test for empty `%field` (no bit sources).
- **Important symbols/config:** `%field` only.
- **Dependencies/integration:** Minimal declaration sanity checks.
- **Risks/study notes:** Prevents zero-definition fields entering later phases.

### `sources/virtualization-containers/qemu/tests/decode/err_field7.decode`
- **Purpose:** Negative test for cyclic field definitions.
- **Important symbols/config:** `%field1 field2:3`, `%field2 field1:4`.
- **Dependencies/integration:** Dependency graph cycle detection for derived fields.
- **Risks/study notes:** Avoids infinite recursion during expansion.

### `sources/virtualization-containers/qemu/tests/decode/err_field8.decode`
- **Purpose:** Negative test for pattern referencing undefined field.
- **Important symbols/config:** Pattern assigns `f1=%field1`; `%field1` depends on undefined `field2`.
- **Dependencies/integration:** Cross-resolution between argsets, formats, and pattern assignments.
- **Risks/study notes:** Detects unresolved indirect refs in pattern bind phase.

### `sources/virtualization-containers/qemu/tests/decode/err_field9.decode`
- **Purpose:** Negative test for unsupported cross format/pattern mutual dependency.
- **Important symbols/config:** `%refa a:3`, `%refc c:4`; format defines `c` and uses `%refa`; pattern defines `a` and uses `%refc`.
- **Dependencies/integration:** Tests evaluator limitations, not just syntax.
- **Risks/study notes:** Documents known unsupported dependency topology.

### `sources/virtualization-containers/qemu/tests/decode/err_init1.decode`
- **Purpose:** Negative test for uninitialized arg member.
- **Important symbols/config:** `&args a b`; pattern only sets `b:8`.
- **Dependencies/integration:** Argset completeness checks in pattern instantiation.
- **Risks/study notes:** Prevents partially initialized decode operands.

### `sources/virtualization-containers/qemu/tests/decode/err_init2.decode`
- **Purpose:** Negative test for member initialized twice in same pattern.
- **Important symbols/config:** `a` set via `a:8` and explicit `a=1`.
- **Dependencies/integration:** Duplicate assignment detection.
- **Risks/study notes:** Avoids ambiguous operand values.

### `sources/virtualization-containers/qemu/tests/decode/err_init3.decode`
- **Purpose:** Negative test for duplicate initialization across format+pattern.
- **Important symbols/config:** `@format ... a:16`; pattern also has `a:16`.
- **Dependencies/integration:** Merge logic between `@format` and instruction line.
- **Risks/study notes:** Ensures single-source assignment discipline.

### `sources/virtualization-containers/qemu/tests/decode/err_init4.decode`
- **Purpose:** Negative test for missing required member after format+pattern composition.
- **Important symbols/config:** `&args a b`; format provides `a`; pattern provides none for `b`.
- **Dependencies/integration:** Post-merge completeness validation.
- **Risks/study notes:** Catches omissions masked by format reuse.

### `sources/virtualization-containers/qemu/tests/decode/err_overlap1.decode`
- **Purpose:** Negative test for field overlapping fixed bits.
- **Important symbols/config:** `%field 0:1` with fully fixed `insn ...0000`.
- **Dependencies/integration:** Bit-ownership conflict checks.
- **Risks/study notes:** Prevents simultaneous fixed/variable claims on same bit.

### `sources/virtualization-containers/qemu/tests/decode/err_overlap2.decode`
- **Purpose:** Negative test for overlap via format-defined field.
- **Important symbols/config:** `@format ... fld:1`; pattern fully fixed zeros.
- **Dependencies/integration:** Conflict detection across format + pattern layers.
- **Risks/study notes:** Ensures composed masks remain consistent.

### `sources/virtualization-containers/qemu/tests/decode/err_overlap3.decode`
- **Purpose:** Negative test for field overlapping unspecified bits (`-`).
- **Important symbols/config:** `%field 0:1`; pattern ends with `--------`.
- **Dependencies/integration:** Semantics of `-` (unspecified/unavailable) versus variable captures.
- **Risks/study notes:** Guards ambiguous “don’t care” usage.

### `sources/virtualization-containers/qemu/tests/decode/err_overlap4.decode`
- **Purpose:** Negative test for fixed bits overlapping unspecified bits through format.
- **Important symbols/config:** `@format ... .......-`; pattern fixes all bits.
- **Dependencies/integration:** Unknown/fixed bit conflict in composed templates.
- **Risks/study notes:** Ensures `-` constraints are respected globally.

### `sources/virtualization-containers/qemu/tests/decode/err_overlap5.decode`
- **Purpose:** Negative test for overlapping subfields inside one field.
- **Important symbols/config:** `%field 3:5 0:5` overlaps bit ranges.
- **Dependencies/integration:** Internal sub-slice overlap validator.
- **Risks/study notes:** Prevents invalid multi-part field composition.

### `sources/virtualization-containers/qemu/tests/decode/err_overlap6.decode`
- **Purpose:** Negative test for fixed-bit conflict with format fixed bit.
- **Important symbols/config:** `@format ... .......1`; pattern fixes final bit to `0`.
- **Dependencies/integration:** Literal-bit consistency checks.
- **Risks/study notes:** Detects contradictory constants early.

### `sources/virtualization-containers/qemu/tests/decode/err_overlap7.decode`
- **Purpose:** Negative test for duplicate/overlapping patterns.
- **Important symbols/config:** `insn1` and `insn2` have identical full bit patterns.
- **Dependencies/integration:** Pattern exclusivity/collision detection.
- **Risks/study notes:** Avoids decode ambiguity between instructions.

### `sources/virtualization-containers/qemu/tests/decode/err_overlap8.decode`
- **Purpose:** Negative test for unspecified-bit marker misuse (`.` vs `-`).
- **Important symbols/config:** Pattern tail `...0000000.`.
- **Dependencies/integration:** Lexer/parser semantics for wildcard markers.
- **Risks/study notes:** Clarifies strict distinction between “field bit” and “unspecified bit”.

### `sources/virtualization-containers/qemu/tests/decode/err_overlap9.decode`
- **Purpose:** Negative test for `.` vs `-` misuse with format indirection.
- **Important symbols/config:** `@format ... b:7 .` then pattern with `........` portions.
- **Dependencies/integration:** Marker semantics across format and instruction usage.
- **Risks/study notes:** Prevents hidden conflicts when formats abstract bit layout.

### `sources/virtualization-containers/qemu/tests/decode/err_pattern_group_empty.decode`
- **Purpose:** Negative test for empty pattern group rejection.
- **Important symbols/config:** `{ }` with no entries.
- **Dependencies/integration:** Group-structure validator.
- **Risks/study notes:** Disallows meaningless grouping nodes.

### `sources/virtualization-containers/qemu/tests/decode/err_pattern_group_ident1.decode`
- **Purpose:** Negative test for group indentation rules.
- **Important symbols/config:** Group with 4-space indentation where parser expects specific style.
- **Dependencies/integration:** Whitespace-sensitive parser path for grouped patterns.
- **Risks/study notes:** Important because grouping syntax depends on indentation discipline.

### `sources/virtualization-containers/qemu/tests/decode/err_pattern_group_ident2.decode`
- **Purpose:** Negative test for comment indentation inside group.
- **Important symbols/config:** Non-indented comment line within indented group block.
- **Dependencies/integration:** Group lexer handling of comments/indent tokens.
- **Risks/study notes:** Prevents comments from silently breaking parse state.

### `sources/virtualization-containers/qemu/tests/decode/err_pattern_group_nest1.decode`
- **Purpose:** Negative test for mismatched group delimiters.
- **Important symbols/config:** Opens `[` but closes `}` inside nested block.
- **Dependencies/integration:** Bracket/brace matching in nested groups.
- **Risks/study notes:** Ensures robust nesting parser error reporting.

### `sources/virtualization-containers/qemu/tests/decode/err_pattern_group_nest2.decode`
- **Purpose:** Negative test for unclosed nested group delimiters.
- **Important symbols/config:** Starts `{ [` and never closes.
- **Dependencies/integration:** EOF handling for unterminated groups.
- **Risks/study notes:** Confirms parser doesn’t accept incomplete grammar.

### `sources/virtualization-containers/qemu/tests/decode/err_pattern_group_nest3.decode`
- **Purpose:** Negative test for overlap inside exclusive (`[ ]`) group.
- **Important symbols/config:** `sub1`/`sub2` patterns overlap while placed in exclusive group.
- **Dependencies/integration:** Group semantics validator (exclusive alternatives must not overlap).
- **Risks/study notes:** Critical for decode determinism in grouped alternatives.

### `sources/virtualization-containers/qemu/tests/decode/err_pattern_group_overlap1.decode`
- **Purpose:** Negative test for overlap between top-level and grouped patterns.
- **Important symbols/config:** `one` full fixed zeros; group members `two`/`three` partially overlap same space.
- **Dependencies/integration:** Global overlap detection across scope boundaries.
- **Risks/study notes:** Ensures grouping does not bypass collision checks.

### `sources/virtualization-containers/qemu/tests/decode/err_width1.decode`
- **Purpose:** Negative test for too many explicit bits.
- **Important symbols/config:** 33 fixed bits in one pattern string.
- **Dependencies/integration:** Instruction-width validator.
- **Risks/study notes:** Guards architecture word-size assumptions.

### `sources/virtualization-containers/qemu/tests/decode/err_width2.decode`
- **Purpose:** Negative test for too few explicit bits.
- **Important symbols/config:** 31 fixed bits.
- **Dependencies/integration:** Completeness check for pattern bit width.
- **Risks/study notes:** Prevents under-specified decode patterns.

### `sources/virtualization-containers/qemu/tests/decode/err_width3.decode`
- **Purpose:** Negative test for composite width overflow.
- **Important symbols/config:** `0 s:32` totals 33 bits.
- **Dependencies/integration:** Width accounting across literals + named slices.
- **Risks/study notes:** Verifies parser counts all token contributions.

### `sources/virtualization-containers/qemu/tests/decode/err_width4.decode`
- **Purpose:** Negative test for composite width underflow.
- **Important symbols/config:** `0 s:30` totals 31 bits.
- **Dependencies/integration:** Same width accounting path as `err_width3`.
- **Risks/study notes:** Ensures consistent underflow diagnostics.

### `sources/virtualization-containers/qemu/tests/decode/meson.build`
- **Purpose:** Registers decode test matrix (error and success cases).
- **Important symbols/config:** `err_tests`, `succ_tests`, `suite='decodetree'`; runs `scripts/decodetree.py` with `--test-for-error` for negative cases and `--output-null` for all.
- **Dependencies/integration:** Meson test harness + Python script path via `find_program`.
- **Risks/study notes:** This file is the canonical inclusion list; missing filenames here means tests won’t run.

### `sources/virtualization-containers/qemu/tests/decode/succ_argset_type1.decode`
- **Purpose:** Positive test for typed argset members.
- **Important symbols/config:** `&asdf b:bool c:uint64_t a` mixes typed and untyped members.
- **Dependencies/integration:** Argset type parser path.
- **Risks/study notes:** Confirms type annotations are accepted in arg declarations.

### `sources/virtualization-containers/qemu/tests/decode/succ_function.decode`
- **Purpose:** Positive test for field function specifier usage.
- **Important symbols/config:** `%foo !function=foo`; pattern consumes `%foo`.
- **Dependencies/integration:** Links decode field handling with generated helper function interface.
- **Risks/study notes:** Validates function-backed field extraction syntax.

### `sources/virtualization-containers/qemu/tests/decode/succ_ident1.decode`
- **Purpose:** Positive test for numeric-leading identifiers.
- **Important symbols/config:** `%1f`, `%2f`, `%3f`, `&3arg`, `@3arg`, `3insn`.
- **Dependencies/integration:** Identifier lexer/parser acceptance rules.
- **Risks/study notes:** Complements `err_argset2` by showing allowed identifier forms in this DSL.

### `sources/virtualization-containers/qemu/tests/decode/succ_infer1.decode`
- **Purpose:** Positive test for inferred argument wiring in realistic pattern.
- **Important symbols/config:** `&rprr_load ...`; `@rprr_load` and `LD1Q` reuse extracted fields.
- **Dependencies/integration:** Field inference between format and instruction declarations.
- **Risks/study notes:** Demonstrates non-trivial operand mapping typical of ISA decode files.

### `sources/virtualization-containers/qemu/tests/decode/succ_named_field.decode`
- **Purpose:** Positive test for named-field references across pattern/format boundaries.
- **Important symbols/config:** `%imm_sz 8:8 sz:3`, `%foo 0:16 alpha:4`, `@foo`, `@bar`, and `alpha`/`imm` cross-assignments.
- **Dependencies/integration:** Named field scope resolution and indirection semantics.
- **Risks/study notes:** Key reference case for legal cross-level field reuse (contrast with error cyclic cases).

### `sources/virtualization-containers/qemu/tests/decode/succ_pattern_group_nest1.decode`
- **Purpose:** Positive test for deep nested inclusive grouping.
- **Important symbols/config:** Nested `{}` with `top/sub1/sub2/sub3/sub4` and `%sub*` fields.
- **Dependencies/integration:** Group parser/validator under deep nesting.
- **Risks/study notes:** Regression guard for parser stack depth and inherited constraints.

### `sources/virtualization-containers/qemu/tests/decode/succ_pattern_group_nest2.decode`
- **Purpose:** Positive test where grouped pattern fully overlaps another within valid semantics.
- **Important symbols/config:** Group containing `top` fixed pattern and `sub4` all-variable pattern.
- **Dependencies/integration:** Overlap rules for non-exclusive groups.
- **Risks/study notes:** Distinguishes allowed overlap from exclusive-group violations.

### `sources/virtualization-containers/qemu/tests/decode/succ_pattern_group_nest3.decode`
- **Purpose:** Positive test for exclusive subgroup plus sibling pattern.
- **Important symbols/config:** `[` group with `sub1/sub2/sub3` disambiguated by opcode prefix; sibling `sub4`.
- **Dependencies/integration:** Exclusive-alternative validation and mixed nesting.
- **Risks/study notes:** Ensures exclusive group succeeds when alternatives are non-overlapping.

### `sources/virtualization-containers/qemu/tests/decode/succ_pattern_group_nest4.decode`
- **Purpose:** Positive test for very deep nesting with single-item groups.
- **Important symbols/config:** Alternating `{` and `[` wrappers around single `sub1`.
- **Dependencies/integration:** Edge-case group normalization and parser robustness.
- **Risks/study notes:** Confirms parser handles degenerate single-element nested groups cleanly.


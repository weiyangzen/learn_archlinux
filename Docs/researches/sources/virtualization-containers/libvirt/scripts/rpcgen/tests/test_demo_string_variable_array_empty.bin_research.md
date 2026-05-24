# Research: sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_string_variable_array_empty.bin

Source group: `group-029575-5846a28a2073`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/demo.c`
- Purpose: Generated XDR marshalling/unmarshalling implementation for all types declared in `demo.x`.
- Important symbols/config: `xdr_*` functions for each type; `xdr_*_clear` wrappers call `xdr_free`; union discriminators (`type`) drive `switch` behavior; bounded arrays use hard limits (e.g., 5, 11, 47).
- Dependencies: RPC/XDR runtime (`xdr_int`, `xdr_array`, `xdr_pointer`, etc.), type declarations from `demo.h`.
- Integration role: Golden generated source used by `test_generator.py` and runtime behavior exercised by `test_demo.c`.
- Risks: Wrong discriminator values in `xdr_TestUnionNoDefault` fail hard (`default: return FALSE`); size bounds are strict and intentionally reject overflow inputs.
- Study notes: Good reference for mapping XDR IDL constructs (scalar/pointer/fixed/variable array/union/default/void default) to C marshalling code.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/demo.h`
- Purpose: Generated C declarations/types corresponding to `demo.x`.
- Important symbols/config: typedef families (`Scalar`, `Pointer`, `FixedArray`, `VariableArray`), constants `TestConstDec/Hex/Oct`, big aggregate `TestStructAllTypes`, cleanup macros `G_DEFINE_AUTO_CLEANUP_CLEAR_FUNC`.
- Dependencies: GLib cleanup macro support, RPC types (`bool_t`, `XDR`, `u_int`, `int64_t`).
- Integration role: Consumed by `test_demo.c`; used as expected-output golden file in `test_generator.py`.
- Risks: ABI/layout sensitivity if generator output changes; cleanup macro usage assumes matching `xdr_*_clear` semantics.
- Study notes: Shows how RPC typedef forms become concrete C declarations and how libvirt wires auto-cleanup ergonomics.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/demo.x`
- Purpose: Source XDR IDL fixture covering most grammar/features for generator/parser tests.
- Important symbols/config: enums, structs, unions (with/without default), pointers, fixed/variable arrays, constants in decimal/hex/octal, and comprehensive `TestStructAllTypes`.
- Dependencies: Parsed by internal `rpcgen` parser/generator.
- Integration role: Single canonical spec that produces `demo.h`/`demo.c` and drives runtime binary fixtures.
- Risks: Any grammar change impacts many generated artifacts and binary expectations.
- Study notes: Best “full-spectrum” spec for understanding supported XDR feature coverage in this test suite.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/meson.build`
- Purpose: Build/test wiring for rpcgen tests in Meson.
- Important symbols/config: `rpcgen_tests` Python tests list; `XDRPROC_T_3ARGS` conditional flag; `test_demo` executable with `abs_srcdir` define.
- Dependencies: `xdr_dep`, `glib_dep`, relaxed frame-limit flags.
- Integration role: Ensures both Python unit tests and C round-trip binary test run in CI.
- Risks: Platform-specific XDR signature mismatch if `XDRPROC_T_3ARGS` detection is wrong.
- Study notes: `abs_srcdir` is essential for loading golden `.bin` files at runtime.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/simple.x`
- Purpose: Minimal RFC4506-derived fixture for lexer/parser correctness.
- Important symbols/config: constants (`MAX*`), enum `filekind`, discriminated union `filetype`, struct `file`.
- Dependencies: Consumed by `test_lexer.py` and `test_parser.py`.
- Integration role: Stable, human-readable grammar baseline separate from complex `demo.x`.
- Risks: Token position assertions in lexer tests are brittle to whitespace edits.
- Study notes: Use this file first when tracing parser AST expectations.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo.c`
- Purpose: C runtime conformance test for generated XDR code and golden wire-format bytes.
- Important symbols/config: `test_xdr()` 3-step flow (encode vs golden, decode, re-encode), `VIR_TEST_REGENERATE_OUTPUT`, `XDRPROC` macro for 2-arg/3-arg proc signatures.
- Dependencies: GLib test framework, RPC XDR runtime, generated `demo.h` and included `demo.c`, many `.bin` golden files.
- Integration role: Validates both functional round-trip behavior and exact wire encoding stability.
- Risks: Includes `demo.c` directly (unusual but intentional); golden files require manual regen when expected output changes; overflow tests rely on expected failure paths.
- Study notes: Core behavioral oracle for generator output; covers null pointers, bounds checks, union defaults, and composite type recursion.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_enum.bin`
- Purpose: Golden XDR bytes for `/xdr/enum`.
- Important symbols/config: Encodes `TEST_ENUM_TWO` as 32-bit network-order integer.
- Dependencies: Compared by `test_demo.c`.
- Integration role: Detects enum encoding regressions.
- Risks: Breaks on any enum wire representation change.
- Study notes: Smallest scalar enum fixture.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_enum_fixed_array.bin`
- Purpose: Golden bytes for fixed enum array encoding.
- Important symbols/config: Sequence of 13 enum elements (with padding/ordering as XDR ints).
- Dependencies: `xdr_TestEnumFixedArray`.
- Integration role: Verifies vector serialization order/length.
- Risks: Array length mismatch immediately flags generator/runtime drift.
- Study notes: Useful for checking fixed-array element count semantics.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_enum_pointer_null.bin`
- Purpose: Golden bytes for null enum pointer.
- Important symbols/config: Presence flag `0` only.
- Dependencies: `xdr_pointer` behavior.
- Integration role: Validates nullable-pointer wire contract.
- Risks: Sensitive to pointer marker conventions.
- Study notes: Pattern repeats for other `*_pointer_null.bin` files.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_enum_pointer_set.bin`
- Purpose: Golden bytes for non-null enum pointer.
- Important symbols/config: Presence flag `1` + enum payload.
- Dependencies: `xdr_pointer`, `xdr_TestEnum`.
- Integration role: Confirms pointer marker + nested value encoding.
- Risks: Nested codec changes cascade here.
- Study notes: Canonical non-null pointer encoding sample.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_enum_scalar.bin`
- Purpose: Golden bytes for enum scalar typedef.
- Important symbols/config: Same payload shape as base enum.
- Dependencies: `xdr_TestEnumScalar`.
- Integration role: Ensures typedef aliasing doesn’t alter wire form.
- Risks: Low; mainly guards generator wrapper logic.
- Study notes: Confirms scalar typedef pass-through behavior.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_enum_variable_array_empty.bin`
- Purpose: Golden bytes for empty enum variable array.
- Important symbols/config: Length field `0`, no payload.
- Dependencies: `xdr_array`.
- Integration role: Validates empty dynamic array handling.
- Risks: Decoder/encoder disagreement on empty allocation behavior.
- Study notes: Length-prefix-only baseline.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_enum_variable_array_set.bin`
- Purpose: Golden bytes for non-empty enum variable array.
- Important symbols/config: Length `3` + three enum values.
- Dependencies: `xdr_array`, `xdr_TestEnum`.
- Integration role: Checks bounded dynamic array encode path.
- Risks: Max-bound logic changes may alter accept/reject behavior.
- Study notes: Contrast with overflow test (no golden file because expected fail).

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_int_fixed_array.bin`
- Purpose: Golden bytes for fixed int array.
- Important symbols/config: Three int values in XDR 32-bit big-endian.
- Dependencies: `xdr_vector`.
- Integration role: Verifies numeric fixed-array serialization.
- Risks: Endianness/width assumptions if runtime changes.
- Study notes: Good for manual byte-level sanity checks.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_int_pointer_null.bin`
- Purpose: Golden bytes for null int pointer.
- Important symbols/config: Presence flag only.
- Dependencies: `xdr_pointer`.
- Integration role: Null pointer branch coverage.
- Risks: Same as other pointer-null fixtures.
- Study notes: Minimal nullable-scalar sample.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_int_pointer_set.bin`
- Purpose: Golden bytes for set int pointer.
- Important symbols/config: Presence flag + int payload.
- Dependencies: `xdr_pointer`, `xdr_int`.
- Integration role: Nested pointer/scalar composition check.
- Risks: Runtime pointer handling regressions.
- Study notes: Compare directly with scalar fixture + marker.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_int_scalar.bin`
- Purpose: Golden bytes for int scalar.
- Important symbols/config: One encoded int (`1729`).
- Dependencies: `xdr_int`.
- Integration role: Primitive baseline regression guard.
- Risks: Very low.
- Study notes: Anchor fixture for many derivative cases.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_int_variable_array_empty.bin`
- Purpose: Golden bytes for empty int var array.
- Important symbols/config: Length=0 only.
- Dependencies: `xdr_array`.
- Integration role: Validates empty dynamic-int array path.
- Risks: Allocation semantics differences could affect decode state, not bytes.
- Study notes: Mirrors enum/string/opaque empty cases.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_int_variable_array_set.bin`
- Purpose: Golden bytes for set int var array.
- Important symbols/config: Length `3` + ints `1729,0,87539319`.
- Dependencies: `xdr_array`, `xdr_int`.
- Integration role: Confirms bounded array serialization with mixed values.
- Risks: Bound checks and element codec coupling.
- Study notes: Overflow sibling test is runtime-fail only.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_opaque_fixed_array.bin`
- Purpose: Golden bytes for fixed opaque[9].
- Important symbols/config: Raw 9-byte payload plus XDR padding to 4-byte boundary.
- Dependencies: `xdr_opaque`.
- Integration role: Validates byte-opaque handling and padding.
- Risks: Padding bugs are common regression surface.
- Study notes: Best small fixture for XDR padding behavior.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_opaque_variable_array_empty.bin`
- Purpose: Golden bytes for empty opaque variable array.
- Important symbols/config: Length field only.
- Dependencies: `xdr_bytes`.
- Integration role: Empty bytes vector behavior check.
- Risks: Low.
- Study notes: Length-prefix idiom identical across variable arrays.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_opaque_variable_array_set.bin`
- Purpose: Golden bytes for non-empty opaque var array.
- Important symbols/config: Length `3`, payload bytes, XDR pad byte(s).
- Dependencies: `xdr_bytes`.
- Integration role: Confirms raw-byte array encoding and padding.
- Risks: Padding/length off-by-one defects.
- Study notes: Useful for debugging byte-oriented interop issues.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_string_variable_array_empty.bin`
- Purpose: Golden bytes for empty bounded string.
- Important symbols/config: Length `0`.
- Dependencies: `xdr_string`.
- Integration role: String edge-case encoding.
- Risks: Runtime may treat NULL vs empty differently internally.
- Study notes: Represents empty but valid string, not null pointer.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_string_variable_array_set.bin`
- Purpose: Golden bytes for string `"taxis"` with max len 7.
- Important symbols/config: Length `5`, ASCII bytes, XDR padding.
- Dependencies: `xdr_string`.
- Integration role: Validates bounded string encode/decode.
- Risks: Tight coupling to max-length constraint in IDL.
- Study notes: Good fixture for string length + padding inspection.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_struct.bin`
- Purpose: Golden bytes for simple struct of two chars.
- Important symbols/config: Each `char` encoded via `xdr_char` as 4-byte XDR integer.
- Dependencies: `xdr_TestStruct`.
- Integration role: Verifies struct field ordering and char handling.
- Risks: Char signedness quirks across platforms.
- Study notes: Explains why output is larger than 2 bytes.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_struct_fixed_array.bin`
- Purpose: Golden bytes for fixed array of `TestStruct` length 17.
- Important symbols/config: Flattened sequence of struct element encodings.
- Dependencies: `xdr_vector`, `xdr_TestStruct`.
- Integration role: Detects ordering/length regressions in nested fixed arrays.
- Risks: Large fixture is brittle and hard to inspect manually.
- Study notes: Use alongside macro initializers in `test_demo.c` to map positions.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_struct_pointer_null.bin`
- Purpose: Golden null marker for struct pointer.
- Important symbols/config: `0` presence flag.
- Dependencies: `xdr_pointer`.
- Integration role: Null nested-struct path.
- Risks: Low.
- Study notes: Matches generic pointer-null pattern.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_struct_pointer_set.bin`
- Purpose: Golden bytes for non-null struct pointer.
- Important symbols/config: Presence `1` + serialized `TestStruct`.
- Dependencies: `xdr_pointer`, `xdr_TestStruct`.
- Integration role: Confirms pointer wrapper around composite type.
- Risks: Composite codec changes propagate here.
- Study notes: Good pointer+struct reference fixture.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_struct_scalar.bin`
- Purpose: Golden bytes for struct typedef scalar.
- Important symbols/config: Same payload as base struct fixture.
- Dependencies: `xdr_TestStructScalar`.
- Integration role: Ensures typedef wrapper preserves wire form.
- Risks: Low.
- Study notes: Alias-equivalence regression check.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_struct_variable_array_empty.bin`
- Purpose: Golden bytes for empty variable array of structs.
- Important symbols/config: Length=0.
- Dependencies: `xdr_array`.
- Integration role: Empty nested-struct dynamic array behavior.
- Risks: Decode allocation behavior differences (bytes remain stable).
- Study notes: Baseline for dynamic composite containers.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_struct_variable_array_set.bin`
- Purpose: Golden bytes for 3-element struct variable array.
- Important symbols/config: Length prefix + 3 serialized structs.
- Dependencies: `xdr_array`, `xdr_TestStruct`.
- Integration role: Nested dynamic container correctness.
- Risks: Size-bound and nested type coupling.
- Study notes: Pair with overflow runtime-fail test for bounds enforcement context.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_test_struct_all_types.bin`
- Purpose: Golden full-wire snapshot for `TestStructAllTypes` (largest integration fixture).
- Important symbols/config: Encodes nearly every supported primitive/container/union/pointer combination.
- Dependencies: Entire generated codec stack and constants from `demo.x`.
- Integration role: End-to-end regression sentinel for ordering, padding, bounds, and nested recursion.
- Risks: Very hard to diff manually; any intentional spec/codegen change requires regenerating this large artifact.
- Study notes: Treat as “system-level golden” for serializer determinism.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_union_case.bin`
- Purpose: Golden bytes for union with explicit case match (`type=20`, `i1`).
- Important symbols/config: Discriminator first, then selected arm payload.
- Dependencies: `xdr_TestUnion`.
- Integration role: Verifies normal union case branch.
- Risks: Discriminator handling bugs immediately break this fixture.
- Study notes: Baseline union encoding sample.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_union_default.bin`
- Purpose: Golden bytes for union default arm (`type` unmatched, `i3` used).
- Important symbols/config: Non-matching discriminator preserved; default payload encoded.
- Dependencies: `xdr_TestUnion` default branch.
- Integration role: Guards default-arm behavior.
- Risks: If default semantics change, backward compatibility impact.
- Study notes: Distinct from “void default” union behavior.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_union_fixed_array.bin`
- Purpose: Golden bytes for fixed array of unions.
- Important symbols/config: Sequence of union records (each with discriminator + payload).
- Dependencies: `xdr_vector`, `xdr_TestUnion`.
- Integration role: Stresses repeated union encoding.
- Risks: Large/binary-hard-to-read fixture; subtle branch errors can hide.
- Study notes: Useful when validating deterministic ordering in mixed union cases.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_union_no_default_case.bin`
- Purpose: Golden bytes for union-without-default valid case (`type=22`).
- Important symbols/config: Encodes allowed branch only.
- Dependencies: `xdr_TestUnionNoDefault`.
- Integration role: Complements runtime fail test for unknown discriminator.
- Risks: No-default unions are strict; invalid type causes marshal failure.
- Study notes: Encodes success path only; fail path intentionally has no golden file.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_union_pointer_null.bin`
- Purpose: Golden null marker for union pointer.
- Important symbols/config: Presence flag `0`.
- Dependencies: `xdr_pointer`.
- Integration role: Nullable union pointer edge case.
- Risks: Low.
- Study notes: Same pointer-null canonical pattern.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_union_pointer_set.bin`
- Purpose: Golden bytes for non-null union pointer.
- Important symbols/config: Presence marker + nested union encoding.
- Dependencies: `xdr_pointer`, `xdr_TestUnion`.
- Integration role: Pointer-wrapped union correctness.
- Risks: Double-layer branch interactions.
- Study notes: Helps debug pointer + discriminator composition.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_union_scalar.bin`
- Purpose: Golden bytes for union scalar typedef.
- Important symbols/config: Matches base union case payload.
- Dependencies: `xdr_TestUnionScalar`.
- Integration role: Typedef wrapper regression guard.
- Risks: Low.
- Study notes: Alias passthrough check for unions.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_union_variable_array_empty.bin`
- Purpose: Golden bytes for empty union variable array.
- Important symbols/config: Length=0.
- Dependencies: `xdr_array`.
- Integration role: Empty dynamic union-container case.
- Risks: Low.
- Study notes: Length-only fixture.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_union_variable_array_set.bin`
- Purpose: Golden bytes for 3-element union variable array.
- Important symbols/config: Length prefix + each union entry encoded with discriminator/payload.
- Dependencies: `xdr_array`, `xdr_TestUnion`.
- Integration role: Dynamic collection of discriminated unions.
- Risks: Bound/branch interactions; overflow test handled separately via expected failure.
- Study notes: Good sample for mixed union array wire structure.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_union_void_default_case.bin`
- Purpose: Golden bytes for union with `default: void` using matched case (`type=21`).
- Important symbols/config: Discriminator + payload for explicit arm.
- Dependencies: `xdr_TestUnionVoidDefault`.
- Integration role: Validates case branch in void-default union.
- Risks: Confusion between default-int and default-void union semantics.
- Study notes: Compare with `_default_default.bin` to see payload omission.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_demo_union_void_default_default.bin`
- Purpose: Golden bytes for void-default union when discriminator hits default.
- Important symbols/config: Discriminator only; no payload.
- Dependencies: `xdr_TestUnionVoidDefault` default branch.
- Integration role: Confirms default-void serializes no arm data.
- Risks: Any accidental payload emission would break compatibility.
- Study notes: Important edge behavior for discriminated unions.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_generator.py`
- Purpose: Python golden-output tests for code generator (header and source).
- Important symbols/config: `XDRParser`, declaration/implementation generators, env toggle `VIR_TEST_REGENERATE_OUTPUT`.
- Dependencies: `rpcgen.parser`, `rpcgen.generator`, fixture files `demo.x`, `demo.h`, `demo.c`.
- Integration role: Locks generator textual output to expected checked-in artifacts.
- Risks: Snapshot-style assertions are brittle but intentional for deterministic codegen.
- Study notes: Primary place to regenerate expected generated files when grammar/generator changes.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_lexer.py`
- Purpose: Exact-token regression test for lexer on `simple.x`.
- Important symbols/config: Asserts full token stream including line/column and token subclasses.
- Dependencies: `rpcgen.lexer` token classes and lexer.
- Integration role: Ensures lexical stability before parser/generator layers.
- Risks: Very whitespace/comment-position sensitive; edits to fixture layout can fail test without semantic change.
- Study notes: Useful for debugging tokenization offsets and punctuation handling.

### `sources/virtualization-containers/libvirt/scripts/rpcgen/tests/test_parser.py`
- Purpose: AST-structure regression test for parser on `simple.x`.
- Important symbols/config: Constructs expected `XDRSpecification` with constant/enum/union/struct nodes and compares via `str()`.
- Dependencies: `rpcgen.ast` node classes, `rpcgen.parser`.
- Integration role: Validates semantic parse tree construction independent of code generation.
- Risks: `str()`-based equality may mask differences not represented in string form.
- Study notes: Clean example of how parser maps XDR grammar constructs into internal AST objects.


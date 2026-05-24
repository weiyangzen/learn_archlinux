# Research: sources/graphics/mesa/src/intel/decoder/tests/genxml_test.c

Source group: `group-021518-d9316338ca33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/decoder/tests/gentest.xml`

**Purpose**
- Defines a minimal GenXML test spec (`gen="9"`, `name="SKL"`) used to generate pack structs/functions and to drive decoder-side field iteration tests.

**Important symbols / configuration**
- `STRUCT_TWO_LEVELS` (`length="8"`): nested `<group>` layout (`count=4` outer, `count=8` inner) with `byte` fields; exercises multi-dimensional group expansion.
- `TEST_DWORD_FIELDS` (`length="4"`): fields spread across multiple dwords and bit ranges, including a single-bit bool; exercises cross-dword extraction and type handling.
- `TEST_OFFSET_BITS` (`length="6"`): group with `offset_bits="16"` and `size="16"` starting at `dword=1`; exercises non-default group offset stepping.
- `TEST_STRUCT` (`length="2"`): packed fields in one dword + byte array group in another; exercises mixed scalar + repeated subfields.

**Dependencies**
- Consumed by Mesa Intel GenXML tooling to produce `gentest_pack.h` and by Intel decoder metadata loader (`intel_spec_*`) at runtime.

**Integration role**
- Serves as controlled input fixture for `genxml_test.c`, validating that generated packers and decoder iterators agree on naming, indexing, and bit placement.

**Risks**
- Test correctness depends on exact generator semantics for `size`, `dword`, `offset_bits`; schema/tool behavior changes could silently alter expected field names/indexing.
- Tight coupling to naming conventions (e.g., `byte[i][j]`, `data[i]`) used by iterator output.

**Study notes**
- Compare this XML directly with generated `gentest_pack.h` to confirm array dimensionality and stride derivation.
- `length` values imply total dword footprint and are central to buffer sizing in tests.

---

## `sources/graphics/mesa/src/intel/decoder/tests/genxml_test.c`

**Purpose**
- End-to-end unit test that packs generated Gen9 test structs into dword arrays, decodes them via Intel decoder APIs, and asserts round-trip value fidelity.

**Important symbols / configuration**
- `#undef NDEBUG`: forces `assert()` checks active even in release-like builds.
- `quiet` flag + `-quiet` CLI switch: suppresses human-readable decode output.
- Gen pack integration macros:
  - `__gen_user_data`, `__gen_combine_address`, `__gen_address_type`
  - Includes generated `gentest_pack.h`.
- Test functions:
  - `test_struct`
  - `test_two_levels`
  - `test_dword_fields`
  - `test_offset_bits`
- Decoder APIs used:
  - `intel_spec_load_filename`, `intel_spec_find_struct`, `intel_print_group`
  - `intel_field_iterator_init`, `intel_field_iterator_next`
  - `intel_spec_destroy`

**Dependencies**
- Standard C libs (`stdio`, `stdint`, `stdbool`, `assert`, `strcmp`, `sscanf`).
- Intel decoder interface (`intel_decoder.h`).
- Build-time generated header (`gentest_pack.h`) from `gentest.xml`.
- Build-provided `GENXML_DIR` / `GENXML_FILE` macros.

**Integration role**
- Verifies consistency between two independent paths:
  1. Generated pack code (`GFX9_*_pack`) from GenXML.
  2. Runtime decoder/spec traversal and field naming.
- Catches regressions in field bit extraction, group indexing, and multi-level group flattening.

**Risks**
- No null-check after `intel_spec_load_filename`; load failure would propagate into tests.
- Parsing iterator names with `sscanf` is brittle if naming format changes.
- Test coverage is targeted, not exhaustive (few structs/field types, no negative/error-path assertions).
- Assumes iterator traversal exposes every expected field exactly once; no explicit “seen set” verification.

**Study notes**
- Round-trip pattern is reusable: initialize struct -> pack -> iterate decoded fields -> assert equality.
- `offset_bits` behavior is validated indirectly via `data[i]` indexing in `test_offset_bits`.
- Useful anchor when studying Intel decoder field iterator naming conventions and generated pack ABI.


## CHUNK Notes: `sources/gaming/wine/dlls/ntdll/tests/generated.c` (bytes `262144-278190`)

### Purpose
This chunk is the tail of a generated ABI/layout conformance test file. It validates Win32/NT typedef and struct packing assumptions (size, alignment, field offsets, signedness), then registers/runs all per-type checks through `test_pack()` and `START_TEST(generated)`.

### Important symbols and configuration
- `test_pack_<TYPE>()` functions: one function per type alias/struct (e.g., `RECT`, `POINT`, `LPARAM`, `WPARAM`, `FARPROC`).
- Assertion macros used repeatedly:
  - `TEST_TYPE_SIZE`, `TEST_TYPE_ALIGN`
  - `TEST_FIELD_SIZE`, `TEST_FIELD_ALIGN`, `TEST_FIELD_OFFSET`
  - `TEST_TARGET_SIZE`, `TEST_TARGET_ALIGN`
  - `TEST_TYPE_SIGNED`, `TEST_TYPE_UNSIGNED`
- `#endif /* _WIN64 */` appears in this chunk, so these shown expectations are in a 32-bit-specific conditional region (pointer-like types asserted as 4 bytes).
- `test_pack()` is a master dispatcher that calls hundreds of generated `test_pack_*` functions in fixed order.
- `START_TEST(generated)` is the Wine test entry point; it runs only `test_pack()`.

### Dependencies
- Wine test framework (`START_TEST`, assertion/reporting behavior behind `TEST_*` macros).
- Windows/Wine header typedefs and structs (NT, PE/COFF, security, handle/pointer aliases).
- Preprocessor architecture switches (`_WIN64`) controlling expected ABI values.

### Integration role
- Acts as a broad ABI regression net for `ntdll`-related type contracts.
- Guards compatibility with Windows binary layout expectations across many domains:
  - basic scalar aliases,
  - GUI geometry structs (`POINT`, `RECT`, `SIZE`),
  - security descriptors/ACL/SID families,
  - PE image header families.

### Risks / fragility
- High sensitivity to architecture/config mismatch: wrong `_WIN64` path or packing pragmas can cause widespread failures.
- Generated file risk: manual edits may be overwritten; source generator must be updated instead.
- Large monolithic dispatcher means failures can be noisy and expensive to triage without targeted filtering.
- If upstream headers change typedef definitions, this test may fail even when runtime behavior is otherwise unaffected.

### Study notes
- Treat this as an ABI specification snapshot for test purposes.
- For debugging failures, isolate by type family (pointer aliases vs struct field offsets) and confirm active arch branch.
- The geometry tests here (`POINT/RECT/SIZE` and pointer aliases) are useful quick sanity checks for 32-bit packing before deeper NT/security/PE checks.

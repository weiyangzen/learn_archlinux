### FILE: `sources/desktop/qtbase/tests/auto/corelib/plugin/qpluginloader/elftest/.gitattributes`

**Purpose**
- Declares Git attributes for ELF test artifacts used by `qpluginloader` auto-tests.
- Ensures intentionally malformed or binary `.so` files are treated as opaque test data, not text.

**Important symbols / configuration**
- Each listed shared object (`corrupt*.elf64.so`, `debugobj.so`, `garbage*.so`) is marked with:
  - `-crlf`: disables line-ending normalization/conversion.
  - `-diff`: disables textual diff generation.
- This is critical for byte-exact fixtures, especially for corruption/garbage test cases.

**Dependencies**
- Git attribute handling (`.gitattributes`) during checkout/commit/diff.
- Test code in the same `elftest` area that loads/parses these `.so` fixtures.

**Integration role**
- Supports repository-wide test reliability by preserving binary fixture integrity across platforms and contributors.
- Prevents accidental mutation or noisy diffs for binary plugin-loader test inputs.

**Risks**
- If new ELF fixture files are added but not included here, Git may apply default text behavior or produce misleading diffs.
- Minor formatting inconsistency (`garbage5.so set ...` spacing) is harmless but can reduce readability.

**Study notes**
- This file is a test-data hygiene control point, not runtime logic.
- When investigating plugin loader failures in ELF corruption tests, verify fixture files are still covered by `.gitattributes` and preserved byte-for-byte.

# Research: sources/desktop/qtbase/tests/auto/tools/rcc/data/deduplication/deduplication.expected

Source group: `group-016645-60c449c697f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/tools/rcc/data/deduplication/deduplication.expected`

- **Purpose**
  - Golden expected output for Qt `rcc` codegen in a deduplication test.
  - Verifies generated C++ resource object layout, symbol wiring, and alias/compression handling.

- **Important symbols / configuration**
  - Data blobs: `qt_resource_data`, `qt_resource_name`, `qt_resource_struct`.
  - Registration API calls: `qRegisterResourceData(...)`, `qUnregisterResourceData(...)`.
  - Init/cleanup entrypoints: `qInitResources`, `qCleanupResources`, namespace-mangled via `QT_RCC_MANGLE_NAMESPACE`.
  - Auto-registration via static `initializer dummy` object (constructor/destructor).
  - Version constant: `int version = 3`.
  - Compiler guards: `_MSC_VER` warning suppression; clang diagnostic push/pop.
  - Namespace config macros: `QT_NAMESPACE`, `QT_INLINE_NAMESPACE`.

- **Dependencies**
  - Qt resource runtime symbols (`qRegisterResourceData`, `qUnregisterResourceData`) provided by QtCore/Qt resource system.
  - C++ static initialization behavior.
  - `rcc` generation semantics for aliases and compression attributes.

- **Integration role**
  - Acts as a deterministic fixture in `tests/auto/tools/rcc` to compare actual generated output against expected structure.
  - Encodes duplicate logical files (`b.txt` aliases, compressed aliases) to validate dedup-related behavior in generated resource tables.

- **Risks / fragility**
  - Highly brittle to harmless `rcc` formatting/layout changes (byte ordering/comments/macros).
  - `TIMESTAMP:...` placeholders imply test harness substitution; mismatched timestamp handling can cause false failures.
  - Static init ordering assumptions can be platform/toolchain sensitive, though typical for Qt resource codegen.

- **Study notes**
  - Resource tree entries in `qt_resource_struct` map virtual paths (`:/files/...`) to name/data offsets.
  - Alias entries point back to source file timestamp paths (notably `files/b.txt`) to assert alias linkage.
  - Presence of repeated `b.txt` payload segments suggests this fixture is specifically checking expected dedup/compression behavior as implemented by this test snapshot, not an abstract “fully deduped” ideal.

---

## FILE: `sources/desktop/qtbase/tests/auto/tools/rcc/data/deduplication/deduplication.qrc`

- **Purpose**
  - Input manifest for the deduplication test, defining resource files, aliases, and compression settings.

- **Important symbols / configuration**
  - Root: `<RCC version="1.0"><qresource>...`.
  - Direct files: `files/a.txt`, `files/b.txt`, `files/c_with_a_content.txt`.
  - Aliases to `files/b.txt`:
    - `alias="files/alias_of_b.txt"`
    - `alias="files/alias_of_b_compress9.txt" compress="9"`
    - `alias="files/alias_of_b_compress9_dupe.txt" compress="9"`
  - Key variable for test: same source file referenced multiple times with different alias/compression combinations.

- **Dependencies**
  - Consumed by Qt `rcc` tool.
  - Requires referenced source files under `files/` to exist in test data directory.

- **Integration role**
  - Drives `rcc` generation whose output is compared against `deduplication.expected`.
  - Serves as the minimal declarative scenario for duplicate-content and compression dedup edge cases.

- **Risks / fragility**
  - Any path/alias rename breaks expected byte/name table output.
  - Changing `compress` level or alias set alters offsets/entries and invalidates golden file.
  - If `rcc` dedup/compression policy changes across Qt versions, this fixture may need regeneration.

- **Study notes**
  - This is a focused fixture: one canonical source (`b.txt`) is intentionally reintroduced through aliases to exercise dedup logic.
  - Two compressed aliases with identical settings (`compress="9"`) are a targeted duplicate case likely intended to check whether same compression config yields shared or repeated generated data.


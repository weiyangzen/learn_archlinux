# Research: sources/desktop/qtbase/tests/auto/tools/qmake/testdata/findMocs/digitseparated.h

Source group: `group-016587-40a8b55f5521`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/tools/qmake/testdata/findMocs/digitseparated.h`
- **Purpose:** Defines a minimal `QObject` subclass (`AfterDigitSeparator`) that should trigger moc generation.
- **Important symbols/config:** `Q_OBJECT`; constructor `AfterDigitSeparator() : QObject(nullptr) {}`.
- **Dependencies:** `<QObject>`, Qt moc pipeline.
- **Integration role:** Specifically paired with `main.cpp`’s `0'000` literal to validate that qmake’s moc-include finder is not confused by digit separators/apostrophes before `#include <moc_digitseparated.cpp>`.
- **Risks:** Parser regressions around apostrophe handling could skip this moc include.
- **Study notes:** This file itself is simple; its value is contextual (order-sensitive parsing test in `main.cpp`).

### `sources/desktop/qtbase/tests/auto/tools/qmake/testdata/findMocs/findMocs.pro`
- **Purpose:** qmake project file for the `findMocs` parser test corpus.
- **Important symbols/config:**  
  - `DESTDIR = ./`  
  - `HEADERS += object1.h ... object9.h digitseparated.h`  
  - `SOURCES += main.cpp`
- **Dependencies:** qmake project model and header scanning logic for moc discovery.
- **Integration role:** Declares the exact header set used to validate detection/ignoring behavior across edge-case macro/comment layouts.
- **Risks:** Any header list/order changes can alter coverage of parser corner cases.
- **Study notes:** This is the authoritative manifest for what qmake should inspect.

### `sources/desktop/qtbase/tests/auto/tools/qmake/testdata/findMocs/main.cpp`
- **Purpose:** Compilation unit that explicitly includes expected moc outputs and contains parsing edge cases.
- **Important symbols/config:**  
  - `#include <moc_object1.cpp>` ... `<moc_object9.cpp>` and `<moc_digitseparated.cpp>`  
  - `int main() { return 0'000; }`
- **Dependencies:** Generated `moc_*.cpp` artifacts from qmake/moc.
- **Integration role:** Acts as oracle-like consumer: if qmake finds moc candidates correctly, these includes resolve.
- **Risks:** Legacy/buggy scanners may misinterpret `0'000` as unterminated character literal and fail to recognize later include.
- **Study notes:** Inline comment documents historical parser bug this test guards against.

### `sources/desktop/qtbase/tests/auto/tools/qmake/testdata/findMocs/object1.h`
- **Purpose:** Tests `Q_OBJECT` detection when token is split with backslash line continuation.
- **Important symbols/config:** `Q\` newline `_OBJECT`; comment `/**//*'*/` before include.
- **Dependencies:** `<QObject>`, preprocessor line splicing behavior.
- **Integration role:** Ensures scanner handles escaped newline in macro token assembly.
- **Risks:** Naive text matching for literal `Q_OBJECT` may miss this.
- **Study notes:** Comment noise suggests resilience against quote-like content near macros.

### `sources/desktop/qtbase/tests/auto/tools/qmake/testdata/findMocs/object2.h`
- **Purpose:** Variant of split macro form using `Q_\` newline `OBJECT`.
- **Important symbols/config:** `Q_\` line continuation; `/**//*"*/` comment with quote.
- **Dependencies:** `<QObject>`, preprocessor joining.
- **Integration role:** Expands coverage of split-point permutations within `Q_OBJECT`.
- **Risks:** Tokenization assumptions about underscore boundaries.
- **Study notes:** Similar intent to `object1.h`, with distinct split location.

### `sources/desktop/qtbase/tests/auto/tools/qmake/testdata/findMocs/object3.h`
- **Purpose:** Another split-token case: `Q_OBJ\` newline `ECT`.
- **Important symbols/config:** Block comment before include; split inside `OBJECT` suffix.
- **Dependencies:** `<QObject>`, escaped-newline parsing.
- **Integration role:** Confirms scanner handles deeper intra-token fragmentation.
- **Risks:** Implementations that only normalize one split pattern may fail.
- **Study notes:** Trio (`object1-3`) systematically probes split positions.

### `sources/desktop/qtbase/tests/auto/tools/qmake/testdata/findMocs/object4.h`
- **Purpose:** Verifies scanner ignores `Q_OBJECT` inside comments and does not moc non-`QObject` classes.
- **Important symbols/config:**  
  - Fake commented-out `Object4` with `Q_OBJECT` inside comment block.  
  - Real class `NonMocObject4` contains `Q_OBJECT` but does not inherit `QObject`.
- **Dependencies:** `<QObject>` for type availability; qmake scanner heuristics.
- **Integration role:** Negative test to prevent false-positive moc generation.
- **Risks:** Over-greedy scanners may pick commented tokens or ignore inheritance constraints.
- **Study notes:** “poison moc” comment indicates intentional break if wrongly moc’ed.

### `sources/desktop/qtbase/tests/auto/tools/qmake/testdata/findMocs/object5.h`
- **Purpose:** Tests detection when `Q_OBJECT` immediately follows empty comment delimiters.
- **Important symbols/config:** `/**/Q_OBJECT` inline in class body.
- **Dependencies:** `<QObject>`.
- **Integration role:** Confirms tokenizer skips trivial comments without losing macro detection.
- **Risks:** Fragile regex-based parsing around comment boundaries.
- **Study notes:** Minimal positive case with comment adjacency.

### `sources/desktop/qtbase/tests/auto/tools/qmake/testdata/findMocs/object6.h`
- **Purpose:** Stress test with nested-looking comment patterns before `Q_OBJECT`.
- **Important symbols/config:** `/**//*` newline `  */Q_OBJECT`.
- **Dependencies:** `<QObject>`.
- **Integration role:** Ensures scanner maintains correct comment state and still detects macro.
- **Risks:** Incorrect comment-state transitions can hide valid `Q_OBJECT`.
- **Study notes:** Crafted to look ambiguous while remaining valid enough for parser testing.

### `sources/desktop/qtbase/tests/auto/tools/qmake/testdata/findMocs/object7.h`
- **Purpose:** Tests robustness against tricky macro definitions containing quote/comment-like text.
- **Important symbols/config:** `#define bogon /"/*"` plus `Q_OBJECT` on line after `//`.
- **Dependencies:** `<QObject>`, preprocessor text handling.
- **Integration role:** Positive moc candidate under hostile lexical surroundings.
- **Risks:** Lexer confusion from mixed `/`, `"`, `/*` sequences in macro replacement text.
- **Study notes:** Also checks `Q_OBJECT` still found when preceded by single-line comment line.

### `sources/desktop/qtbase/tests/auto/tools/qmake/testdata/findMocs/object8.h`
- **Purpose:** Distinguishes `Q_OBJECT` from similar identifiers and verifies non-moc false-positive avoidance.
- **Important symbols/config:**  
  - `#define Q_OBJECTOID_THING // empty`  
  - Class uses `Q_OBJECT\` newline `OID_THING` (not actual `Q_OBJECT`).  
  - `NonMocObject8` includes literal `Q_OBJECT` but no `QObject` inheritance.
- **Dependencies:** `<QObject>`.
- **Integration role:** Negative test for prefix/substring matching bugs.
- **Risks:** Naive scanners may match `Q_OBJECT` prefix in longer identifier or moc wrong class.
- **Study notes:** Dual negative checks in one file (identifier confusion + inheritance mismatch).

### `sources/desktop/qtbase/tests/auto/tools/qmake/testdata/findMocs/object9.h`
- **Purpose:** Positive control with normal `Q_OBJECT`, plus nearby string-literal macro complexity.
- **Important symbols/config:** `#define juxtaposed "lorem ""ipsum /*"` and standard `Q_OBJECT` in `Object9`.
- **Dependencies:** `<QObject>`.
- **Integration role:** Ensures valid `Q_OBJECT` is still discovered despite adjacent concatenated string literals containing `/*`.
- **Risks:** Scanners that incorrectly treat string contents as comments may desynchronize.
- **Study notes:** Complements `object7.h` by stressing string/comment boundary handling rather than token splits.


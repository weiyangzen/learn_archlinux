# Research: sources/desktop/qtbase/tests/auto/tools/qmake/testdata/rawString/rawString.pro

Source group: `group-016601-361765f5cebc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/tools/qmake/testdata/rawString/main.cpp`
- **Purpose:** Stress-test qmake/moc handling of C++ raw-string syntax versus ordinary macro+string token concatenation, especially around tokens that resemble raw-string prefixes (`R`, `u8R`, `LR`, etc.).
- **Important symbols/config:**
  - Many macros (`Ru8`, `RL`, `Lu8R`, `u8UR`, etc.) intentionally look like raw-string prefixes but expand to normal string literals.
  - `monstrosity` and `closure` build a long balanced pseudo-raw-string open/close sequence to detect parser confusion across large concatenations.
  - Real raw strings: `raw`, `wider`, `UCS4`, `UCS2`, `utf8` using `R`, `LR`, `UR`, `uR`, `u8R`.
  - Includes generated MOC outputs mid-file: `#include <moc_object2.cpp>` and later `#include <moc_object1.cpp>`.
  - `final(x)` macro accesses last element to force variable use; `main()` returns arithmetic over last chars (expected NUL terminators).
- **Dependencies:** C++ literal concatenation rules; Qt MOC-generated files from `Object1`/`Object2` headers.
- **Integration role:** Core test translation unit for the `rawString` qmake testdata case; validates preprocessing + MOC scanning robustness.
- **Risks:** Highly parser-sensitive test; small formatting/token changes can invalidate intent. Including MOC cpp files directly is test-specific and non-idiomatic outside this harness.
- **Study notes:** Focus on where fake prefixes are adjacent to string literals and where real raw strings appear; this is the boundary the test is exercising.

### `sources/desktop/qtbase/tests/auto/tools/qmake/testdata/rawString/object1.h`
- **Purpose:** Provide a QObject header containing a raw-string-looking macro near `Q_OBJECT` to ensure MOC/qmake parsing stays correct.
- **Important symbols/config:**
  - `#define rawstring R"blah(lorem " ipsum /*)blah";` intentionally contains raw-string delimiters and comment-like text.
  - `class Object1 : public QObject { Q_OBJECT };`
- **Dependencies:** `<QObject>` and Qt MOC (`Q_OBJECT` requires code generation).
- **Integration role:** Input header for generated `moc_object1.cpp`, included by `main.cpp`.
- **Risks:** Macro content could confuse naive scanners that do not correctly tokenize raw strings.
- **Study notes:** Useful minimal repro pattern: macro-defined raw string + `Q_OBJECT`.

### `sources/desktop/qtbase/tests/auto/tools/qmake/testdata/rawString/object2.h`
- **Purpose:** Complement `object1.h` with additional false-positive patterns around pseudo raw-string open/close text in normal strings.
- **Important symbols/config:**
  - `#define Lu8UR "land"` and `Lu8UR"blah(...` in `opener()` simulate raw-string-like token shapes via concatenation, not actual raw strings.
  - `closer()` contains text `")blah"` to mimic a closing delimiter in plain strings.
  - `Object2` class uses `Q_OBJECT`.
  - Header guard: `TEST_QMAKE_RAWSTRING_OBJECT2_H`.
- **Dependencies:** `<QObject>`, MOC generation for `Object2`.
- **Integration role:** Produces `moc_object2.cpp`; contributes additional lexical edge cases consumed by `main.cpp`.
- **Risks:** Test relies on exact token spellings; refactors that “clean up” strings/macros may remove the edge case.
- **Study notes:** Key idea is split fake opener/closer across functions and files to test scanner state handling.

### `sources/desktop/qtbase/tests/auto/tools/qmake/testdata/rawString/rawString.pro`
- **Purpose:** Minimal qmake project file defining this raw-string parser test fixture.
- **Important symbols/config:**
  - `DESTDIR = ./`
  - `HEADERS += object1.h object2.h`
  - `SOURCES += main.cpp`
- **Dependencies:** qmake project processing and automatic MOC handling for headers with `Q_OBJECT`.
- **Integration role:** Build manifest tying the three source files into one test target.
- **Risks:** Sparse config assumes surrounding test infrastructure supplies defaults/toolchain behavior.
- **Study notes:** The file is intentionally minimal; behavior under test is in source tokenization/MOC, not build feature complexity.


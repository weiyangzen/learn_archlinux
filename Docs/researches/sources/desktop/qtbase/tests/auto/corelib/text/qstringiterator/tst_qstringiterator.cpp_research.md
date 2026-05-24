# Research: sources/desktop/qtbase/tests/auto/corelib/text/qstringiterator/tst_qstringiterator.cpp

Source group: `group-015993-d27ae4618f4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## sources/desktop/qtbase/tests/auto/corelib/text/qstringiterator/CMakeLists.txt

- **Purpose:** Declares and wires the `tst_qstringiterator` autotest target for Qt Core text iteration behavior.
- **Important symbols/configuration:**  
  - Conditional standalone bootstrap: when not building inside full Qt (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`), it sets `cmake_minimum_required(3.16)`, creates project, and loads `Qt6BuildInternals` with `STANDALONE_TEST`.  
  - `qt_internal_add_test(tst_qstringiterator ...)` defines test source `tst_qstringiterator.cpp`.  
  - Links `Qt::CorePrivate`, indicating test coverage of private APIs.
- **Dependencies:** CMake, Qt internal build macros, `Qt6BuildInternals`, and private Core module linkage.
- **Integration role:** Build-system entry point that makes this test runnable both in-tree and in standalone test mode.
- **Risks:** Reliance on private Qt internals (`Qt::CorePrivate`) can break with internal API churn; standalone conditions may hide config issues until CI matrix hits both modes.
- **Study notes:** This file is minimal but signals test intent: private iterator semantics are intentionally validated, not just public API behavior.

## sources/desktop/qtbase/tests/auto/corelib/text/qstringiterator/tst_qstringiterator.cpp

- **Purpose:** Exhaustively validates `QStringIterator` forward/backward traversal, peek/consume consistency, positional semantics, checked vs unchecked iteration, and compatibility with legacy surrogate-handling logic.
- **Important symbols/configuration:**  
  - Test class `tst_QStringIterator` with slots: `sweep_data`, `sweep`, `nextOrRawCodeUnitEquivalenceWithOldCode_data`, `nextOrRawCodeUnitEquivalenceWithOldCode`, `position`.  
  - Data-driven table in `sweep_data()` includes ASCII, UTF-8 multibyte chars, emoji/surrogate pairs, embedded NUL, and many malformed UTF-16 surrogate patterns with expected validity/counts.  
  - Sentinel behavior: checked APIs use fallback `~0u` to represent invalid decoding in calls like `next(~0u)`, `peekNext(~0u)`.  
  - Legacy parity check: compares `nextOrRawCodeUnit()` against hand-written old iteration logic over UTF-16 code units, plus reverse symmetry via `previousOrRawCodeUnit()`.  
  - Position-sensitive checks in `position()` assert pointer movement and decode output (`U+FFFD` replacement behavior, valid pair decoding to e.g. `0x1D11E`, `0x10000`).
- **Dependencies:** `QTest` framework macros (`QFETCH`, `QTEST`, `QCOMPARE`, `QVERIFY`), `QString`, and private header `<private/qstringiterator_p.h>`.
- **Integration role:** Regression guard for Qt Core text internals; protects iterator contract across malformed and mixed Unicode inputs, including bidirectional traversal and cursor placement semantics.
- **Risks:**  
  - Strong coupling to private implementation details may require updates during internal refactors even if user-facing behavior is unchanged.  
  - Hard-coded expected counts/values make this robust but potentially brittle if surrogate error policy changes.  
  - Uses direct internal data access (`string.data_ptr().data()`), which is intentional for legacy equivalence but tightly bound to current internals.
- **Study notes:**  
  - `sweep()` is the broad behavior matrix; `position()` is the precise state-machine test.  
  - Distinguish checked APIs (error substitution/sentinel aware) from unchecked APIs (only executed for `valid == true`).  
  - The file doubles as executable specification for how Qt should treat stray surrogates during iteration (replacement char vs raw code-unit paths).


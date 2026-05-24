# Research: sources/desktop/qtbase/tests/auto/cmake/test_qt_extract_metatypes/test_qt_extract_metatypes_project/testdata/qt6metatypetest_metatypesQ_OBJECTandQ_PROPERTY.json

Source group: `group-015004-03595e66c292`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/cmake/test_qt_extract_metatypes/test_qt_extract_metatypes_project/testdata/.gitattributes`
- **Purpose:** Forces deterministic line endings for `*.json` test fixtures.
- **Important symbols/configuration:** `*.json text eol=lf`.
- **Dependencies:** Git attribute handling during checkout/commit.
- **Integration role:** Stabilizes JSON fixture comparisons across OSes in CMake/Qt test runs.
- **Risks:** If ignored by tooling/environment, CRLF drift can cause false test diffs.
- **Study notes:** This is test reproducibility plumbing, not runtime behavior.

## `sources/desktop/qtbase/tests/auto/cmake/test_qt_extract_metatypes/test_qt_extract_metatypes_project/testdata/MetaTypeEmpty.h`
- **Purpose:** Minimal QObject-derived class with no meta-object macros.
- **Important symbols/configuration:** `class MetaType : public QObject { };`
- **Dependencies:** `<QObject>`.
- **Integration role:** Negative/control input for metatype extraction (expected no extracted meta-object content).
- **Risks:** Name collisions (`MetaType`) are possible in larger contexts, but likely isolated to testdata.
- **Study notes:** Useful baseline to verify extractor does not over-detect plain QObject subclasses.

## `sources/desktop/qtbase/tests/auto/cmake/test_qt_extract_metatypes/test_qt_extract_metatypes_project/testdata/MetaTypeEmptyWithComment.h`
- **Purpose:** Same as empty class, but with an internal comment.
- **Important symbols/configuration:** Comment-only class body.
- **Dependencies:** `<QObject>`.
- **Integration role:** Validates parser/automoc behavior is unchanged by non-semantic comment edits.
- **Risks:** None functionally; only parser robustness check.
- **Study notes:** Targets regression risk where comment changes accidentally trigger extraction differences.

## `sources/desktop/qtbase/tests/auto/cmake/test_qt_extract_metatypes/test_qt_extract_metatypes_project/testdata/MetaTypeQ_OBJECT.h`
- **Purpose:** Minimal QObject class with `Q_OBJECT`.
- **Important symbols/configuration:** `Q_OBJECT` macro presence.
- **Dependencies:** `<QObject>`, Qt moc/metatype extraction pipeline.
- **Integration role:** Positive fixture for class-level meta-object detection.
- **Risks:** Line-sensitive expectations in paired JSON can break if formatting shifts.
- **Study notes:** This is the canonical “object=true” detection case.

## `sources/desktop/qtbase/tests/auto/cmake/test_qt_extract_metatypes/test_qt_extract_metatypes_project/testdata/MetaTypeQ_OBJECTandQ_PROPERTY.h`
- **Purpose:** Adds a property declaration on top of `Q_OBJECT`.
- **Important symbols/configuration:** `Q_PROPERTY(int test READ test)` and `int test()`.
- **Dependencies:** `<QObject>`, moc property parsing rules.
- **Integration role:** Positive fixture for both object and property extraction.
- **Risks:** Property metadata (line numbers/flags) is brittle to source edits.
- **Study notes:** Confirms extractor captures property schema, not just class object flag.

## `sources/desktop/qtbase/tests/auto/cmake/test_qt_extract_metatypes/test_qt_extract_metatypes_project/testdata/qt6metatypetest_metatypesEmpty.json`
- **Purpose:** Expected extraction output for empty/no-macro case.
- **Important symbols/configuration:** Empty JSON array `[]`.
- **Dependencies:** Compared by test harness against generated extractor output.
- **Integration role:** Golden file asserting “no metatypes emitted.”
- **Risks:** Any change in tool behavior from strict empty output will fail tests.
- **Study notes:** Serves as negative oracle.

## `sources/desktop/qtbase/tests/auto/cmake/test_qt_extract_metatypes/test_qt_extract_metatypes_project/testdata/qt6metatypetest_metatypesQ_OBJECT.json`
- **Purpose:** Golden output for `Q_OBJECT`-only class.
- **Important symbols/configuration:**  
  - `className: "MetaType"`  
  - `object: true`  
  - `superClasses: QObject/public`  
  - `inputFile: "MetaType.h"`  
  - `outputRevision: 69`
- **Dependencies:** Qt metatype JSON schema version (`outputRevision`).
- **Integration role:** Confirms extracted class metadata structure and expected line number (`7`).
- **Risks:** Schema/version bumps or source line movement can invalidate fixture.
- **Study notes:** `inputFile` is normalized to `MetaType.h`, implying test harness remaps source variant names.

## `sources/desktop/qtbase/tests/auto/cmake/test_qt_extract_metatypes/test_qt_extract_metatypes_project/testdata/qt6metatypetest_metatypesQ_OBJECTandQ_PROPERTY.json`
- **Purpose:** Golden output for class with both `Q_OBJECT` and `Q_PROPERTY`.
- **Important symbols/configuration:**  
  - Class metadata plus `properties` entry for `test` (`type: int`, `read: "test"`, flags like `designable/stored/scriptable` true).  
  - `lineNumber` fields for class (`8`) and property (`11`).  
  - `outputRevision: 69`.
- **Dependencies:** Same extractor JSON schema and moc property interpretation.
- **Integration role:** Verifies detailed property-field emission and defaults.
- **Risks:** Highly sensitive to parser/schema evolution and line changes.
- **Study notes:** Good reference for expected default boolean flags in generated property metadata.


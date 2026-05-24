## FILE: `sources/desktop/qtbase/tests/auto/tools/qmake/testdata/.gitignore`

### Purpose
This ignore file keeps generated artifacts from qmake test runs out of version control, including outputs created during normal and shadow builds.

### Important symbols / configuration
Ignored paths are repository-root-relative (leading `/`), scoped to specific testdata subpaths:

- `/pro_file_cache/include.pri`
- `/quotedfilenames/cpp folder/`
- `/quotedfilenames/quotedfilenames`
- `/resources/resources`

The comment indicates these are produced by multiple tests, not a single case.

### Dependencies
No code dependency directly; behavior depends on Git’s ignore matching rules and on test suites that generate these files/directories.

### Integration role
Supports test hygiene for `qtbase` qmake auto-tests by preventing churn from transient generated files in `testdata/`. Helps keep commits clean and reduces noise in CI/local runs.

### Risks
- If new generated artifacts appear and are not added here, repo status may become dirty after tests.
- Broad ignores can hide accidentally committed meaningful files if paths overlap with future real fixtures.
- Directory vs file specificity matters (`cpp folder/` ignored as dir; others as file/entry).

### Study notes
- Leading `/` anchors matches to this `.gitignore` location context.
- Mixed patterns suggest tests cover quoting/path edge cases (`quotedfilenames`, spaces in folder names, resource generation, cache include files).

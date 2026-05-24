# Research: sources/desktop/qtbase/tests/auto/corelib/io/qresourceengine/testqrc/searchpath2/search_file.txt

Source group: `group-015228-4cc019027f6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qresourceengine/testqrc/searchpath2/search_file.txt`

**Purpose**
- Minimal fixture payload for the `searchpath2` resource-search-path case.
- File content is exactly `path2` (with trailing newline), used as a distinctive expected value.

**Important symbols/configuration**
- Referenced in [`test.qrc`]( /home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/io/qresourceengine/testqrc/test.qrc ) under root resource prefix (`<file>searchpath2/search_file.txt</file>`).
- Also packaged in [`android_testdata.qrc`]( /home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/io/qresourceengine/android_testdata.qrc ) for Android test data parity.
- Consumed by `tst_QResourceEngine::searchPath_data()` row `"path2"` in [`tst_qresourceengine.cpp`]( /home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/io/qresourceengine/tst_qresourceengine.cpp ), expecting `QByteArray("path2\n")` for `searchpath2:search_file.txt`.

**Dependencies**
- Indirectly depends on Qt resource system (`.qrc` compilation), `QDir::addSearchPath`, and `QFile` read behavior in tests.
- Coupled with sibling fixtures:
  - `testqrc/search_file.txt` (`root\n`)
  - `testqrc/searchpath1/search_file.txt` (`path1\n`)

**Integration role**
- Enables disambiguation testing: verifies prefix-based lookup resolves to the `searchpath2` variant instead of root/path1 files with same basename.

**Risks**
- Changing content/newline will break expected-byte comparisons.
- If all three `search_file.txt` fixtures become identical, search-path routing regressions could go undetected.
- CRLF conversion could affect fixtures, though test normalizes `\r` before compare.

**Study notes**
- Read this fixture together with `searchPath_data()`/`searchPath()` in `tst_qresourceengine.cpp` and the root-prefix entries in `test.qrc` to understand lookup precedence and prefix mapping behavior.


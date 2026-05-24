# Research: sources/desktop/qtbase/tests/manual/corelib/tools/CMakeLists.txt

Source group: `group-017078-cc393b828e3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/corelib/tools/CMakeLists.txt`

- **Purpose:** Defines which manual `corelib/tools` test subprojects are included in the CMake build for this QtBase area.
- **Important symbols/configuration:**  
  - Active: `add_subdirectory(customtype)`, `add_subdirectory(customtypesending)`  
  - Deferred (commented): `qhash`, `qlist`, `qmap`, `qset`, `qvarlengtharray`, `qvector` with note “Needs conversion from qmake”.
- **Dependencies:** Relies on each enabled subdirectory having valid CMake setup; also depends on the parent Qt test-tree CMake inclusion chain.
- **Integration role:** Acts as a local build manifest for manual tests under `corelib/tools`; determines what test modules participate in CMake-based builds.
- **Risks:**  
  - Commented modules are currently excluded, so test coverage/parity for those containers may be incomplete under CMake.  
  - Ongoing qmake→CMake migration can create drift between legacy and current test execution paths.
- **Study notes:**  
  - Compare with legacy qmake project files to quantify missing manual tests.  
  - Inspect `customtype` and `customtypesending` subdirs to understand current migration patterns and expected template for re-enabling deferred modules.


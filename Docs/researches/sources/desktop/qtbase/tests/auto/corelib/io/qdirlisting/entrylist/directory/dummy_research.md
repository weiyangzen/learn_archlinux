# Research: sources/desktop/qtbase/tests/auto/corelib/io/qdirlisting/entrylist/directory/dummy

Source group: `group-015134-3047839e0fa2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qdirlisting/entrylist/directory/dummy`

### Purpose
Empty fixture file (0 bytes) used by `tst_qdirlisting` to validate directory iteration behavior for nested regular files, including recursive listing and name-filter matching (`"dummy"`).

### Important Symbols / Configuration
- No in-file symbols or content (file is empty by design).
- Included in test resource packaging via `qdirlisting_resource_files` in `qdirlisting/CMakeLists.txt` as `"entrylist/directory/dummy"`.
- Also created dynamically in test setup (`createFile("entrylist/directory/dummy")`) for filesystem-path test cases.

### Dependencies
- Consumed by:
  - `tests/auto/corelib/io/qdirlisting/tst_qdirlisting.cpp`
  - `tests/auto/corelib/io/qdirlisting/CMakeLists.txt` resource list
- Implicit dependency on Qt test infra that sets current directory and/or extracts bundled testdata (`BUILTIN_TESTDATA` path).

### Integration Role
- Acts as the canonical nested file under `entrylist/directory/` used in expected-entry assertions for:
  - recursive traversal (`entrylist/directory/dummy`)
  - name filtering (`QStringList{"dummy"}`)
  - resource traversal (`:/testdata/entrylist/directory/dummy`)

### Risks
- If removed/renamed, multiple expectations in `iterateRelativeDirectory_data()` / `iterateResource_data()` break.
- If made non-empty, current observed tests likely still pass (they assert presence/path, not file contents), but semantic intent as a minimal fixture is weakened.
- Dual source of truth (physical testdata + runtime `createFile`) can mask packaging mistakes unless resource-specific tests are exercised.

### Study Notes
- This is a structural fixture, not a behavioral unit: value comes from path/location (`entrylist/directory/dummy`), not bytes.
- Good probe for comparing filesystem iteration vs Qt resource (`qrc`) iteration parity.


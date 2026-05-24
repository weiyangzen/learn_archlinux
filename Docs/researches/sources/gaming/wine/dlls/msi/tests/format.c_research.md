# Research: sources/gaming/wine/dlls/msi/tests/format.c

Source group: `group-019106-c9f2083b22a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/msi/tests/format.c`

### Purpose
Comprehensive Wine conformance test for MSI formatting and messaging behavior, centered on `MsiFormatRecordA` parsing semantics and `MsiProcessMessage` return behavior. It validates Wine against Windows edge cases for bracket/braces parsing, escaping, properties, recursion, null insertion, and malformed format strings.

### Important symbols and configuration
- `msifile`: temp MSI filename (`winetest-format.msi`) used across tests.
- `package_from_db()`: turns DB handle into package handle via `MsiOpenPackageA("#<hdb>")`; closes DB handle.
- `helper_createpackage()`: creates minimal MSI DB and summary info needed for package-level tests.
  - Summary info property IDs set: `2,3,4,7,9,14,15` (title/subject/author/template/package code/version/page count style metadata).
- Test entry points:
  - `test_createpackage()`
  - `test_formatrecord()` (no package context)
  - `test_formatrecord_package()` (with package/property context)
  - `test_processmessage()`
- `START_TEST(format)` wires all tests into Wine test runner.
- `todo_wine` markers document known Wine/Windows mismatches.

### Dependencies
- Windows/MSI APIs: `MsiOpenDatabaseW`, `MsiDatabaseCommit`, `MsiGetSummaryInformationA`, `MsiSummaryInfoSetPropertyA`, `MsiFormatRecordA`, `MsiSetPropertyA`, `MsiProcessMessage`, etc.
- Win32/runtime: `MultiByteToWideChar`, `DeleteFileA`, `SetEnvironmentVariableA`.
- Wine test harness: `wine/test.h` (`ok`, `skip`, `todo_wine` assertions).

### Integration role
Acts as a behavioral contract for Wine’s MSI implementation (`dlls/msi`), especially parser compatibility. These tests guard regressions in format-string resolution and installer message UI behavior, and encode many Windows quirks as expected outputs.

### Risks / fragility
- Extremely broad, hand-coded case matrix; failures can be hard to localize quickly.
- Some duplicated scenarios and repeated blocks increase maintenance noise.
- `todo_wine` expectations mean partial divergence is accepted; tightening behavior requires careful Windows revalidation.
- Potential handle-lifecycle subtlety: `package_from_db()` closes `hdb`, and caller also calls `MsiCloseHandle(hdb)` afterward (likely benign in test flow, but easy to misread).

### Study notes
- This file effectively documents MSI format grammar by example:
  - Field refs (`[1]`), property refs (`[PROP]`), nested refs (`[[...]]`), escapes (`[\x]`, `[\[]`), and brace blocks (`{...}`) with conditional/transform-like behavior.
- Compare “no package” vs “with package” sections to understand when property expansion and escape handling change.
- `MsiFormatRecordA` size semantics are explicitly tested (`ERROR_MORE_DATA`, null buffer probes, exact output length), useful for API-compatible implementations.
- `test_processmessage()` gives a compact map of expected return codes per `INSTALLMESSAGE_*` under different UI levels.


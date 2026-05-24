# Research: sources/virtualization-containers/qemu/tests/qapi-schema/include/sub-module.json

Source group: `group-036869-df04e9d155e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/qapi-schema/include/sub-module.json`

### Purpose
Defines a small QAPI test sub-module used by QEMU’s schema test suite. It verifies both:
- cross-file schema inclusion, and
- array-of-type references inside a struct definition.

### Important symbols / configuration
- `{ 'include': '../sub-sub-module.json' }`
  - Pulls in another schema fragment from a parent-relative path.
- `struct SecondArrayRef`
  - `data: { 's': ['Status'] }`
  - Field `s` is an array of `Status` values, so `Status` must be defined in this module chain (likely via the include).

### Dependencies
- Direct file dependency: `../sub-sub-module.json`.
- Type dependency: `Status` (must be defined in reachable included schema files).

### Integration role
- Acts as an intermediate include module under `tests/qapi-schema/include/...`.
- Helps validate that the QAPI parser/resolver correctly handles:
  - nested include graphs,
  - type visibility across included files,
  - array type resolution (`['Status']`) in struct fields.

### Risks / fragility
- Relative include path can break if test files are moved.
- If `Status` is renamed/removed upstream, this schema fails type resolution.
- Include cycles or include-order assumptions could cause parser/test failures.

### Study notes
- This file is intentionally minimal: one include + one struct.
- To understand full type resolution, trace `sub-sub-module.json` and where `Status` is declared.
- Good reference case for “array-of-enum/object via include” behavior in QAPI tests.


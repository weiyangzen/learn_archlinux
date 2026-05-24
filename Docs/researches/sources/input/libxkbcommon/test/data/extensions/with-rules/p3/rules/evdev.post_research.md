# Research: sources/input/libxkbcommon/test/data/extensions/with-rules/p3/rules/evdev.post

Source group: `group-022762-cb6cc0569bab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `evdev.post` (sources/input/libxkbcommon/test/data/extensions/with-rules/p3/rules/evdev.post)

### Purpose
Post-rules mapping file for an XKB rules test fixture. It defines how a specific option token is translated into a symbols include string.

### Important symbols / configuration
- Header rule:
  - `! layout[any] option = symbols`
  - Declares a mapping table keyed by `layout` (any value) and `option`, producing `symbols`.
- Mapping row:
  - `*  opt:3  =  +3:%i`
  - For any layout (`*`), when option `opt:3` is present, append symbols component `3:%i`.
  - `%i` is a placeholder token used by the rules engine (context-dependent expansion during rule resolution).

### Dependencies
- Depends on the XKB rules parser/expander behavior used by libxkbcommon test infrastructure.
- Implicitly depends on a symbols definition namespace/component named `3` being resolvable in the test data set.
- Coupled with `evdev.xml` option metadata (`opt:3`).

### Integration role
- Acts as the executable rule logic, while XML provides discoverable option metadata.
- Used in extension test path `with-rules/p3` to verify that option selection injects the expected symbols include.

### Risks
- If `%i` expansion semantics change, expected output may shift.
- If symbol component `3` is missing/renamed in fixture data, rule resolution will fail.
- Minimal wildcard matching (`layout[any]` + `*`) may hide layout-specific edge cases in tests.

### Study notes
- This file is intentionally tiny: it isolates one option-to-symbols transformation for deterministic test coverage.
- Useful as a baseline fixture when debugging option expansion order or placeholder substitution.

---

## `evdev.xml` (sources/input/libxkbcommon/test/data/extensions/with-rules/p3/rules/evdev.xml)

### Purpose
Registry-style XML metadata for XKB options in the same test fixture. It declares the option group and option name that the rules file consumes.

### Important symbols / configuration
- Root:
  - `<xkbConfigRegistry version="1.1">`
- Option group:
  - `<group allowMultipleSelection="true">`
  - Group config item name: `opt` (description is placeholder `???`).
- Declared option:
  - `<name>opt:3</name>`
  - Description: `3`.

### Dependencies
- References `xkb.dtd` via `<!DOCTYPE ... SYSTEM "xkb.dtd">`.
- Must stay consistent with rule token in `evdev.post` (`opt:3`).
- Consumed by tooling/tests that parse XKB registry XML.

### Integration role
- Provides option catalog/metadata layer corresponding to runtime rules in `evdev.post`.
- Enables test scenarios where option existence/selection is validated alongside rule resolution.

### Risks
- Placeholder description (`???`) indicates non-user-facing or incomplete metadata; fine for tests, risky if reused outside fixtures.
- DTD/path assumptions can break XML validation in isolated environments.
- Name mismatches between XML and `.post` immediately break option-driven mapping tests.

### Study notes
- Demonstrates the split between declarative option registry (XML) and transformation logic (`.post` rules).
- `allowMultipleSelection="true"` is present even with one option, likely to mirror real schema behavior rather than minimal necessity.


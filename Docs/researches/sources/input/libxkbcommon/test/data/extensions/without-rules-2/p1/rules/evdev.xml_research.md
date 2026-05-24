# Research: sources/input/libxkbcommon/test/data/extensions/without-rules-2/p1/rules/evdev.xml

Source group: `group-022764-9950d3f5d646`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/libxkbcommon/test/data/extensions/without-rules-2/p1/rules/evdev.xml`

- **Purpose**
  - Minimal XKB rules registry fixture for tests: defines exactly one keyboard layout entry (`a` / `A`) and nothing else.
  - Path context (`test/data/extensions/without-rules-2/...`) suggests it is used in an extension/overlay test scenario where rule data is intentionally sparse.

- **Important symbols / configuration**
  - XML declaration: `<?xml version="1.0" encoding="UTF-8"?>`
  - DOCTYPE: `xkbConfigRegistry SYSTEM "xkb.dtd"` (requires `xkb.dtd` resolution in test environment).
  - Root: `<xkbConfigRegistry version="1.1">`
  - Structure:
    - `<layoutList>`
    - `<layout>`
    - `<configItem>`
    - `<name>a</name>`
    - `<description>A</description>`
  - Notably absent: variant lists, model/option lists, and additional metadata.

- **Dependencies**
  - `xkb.dtd` for validation/parsing expectations.
  - Test harness/parser logic in libxkbcommon that reads rules XML in evdev format.

- **Integration role**
  - Acts as deterministic input to verify parser/merging behavior with minimal rules content.
  - Likely paired with other fixtures in the same extension test tree to test precedence/fallback when rules are missing or partial.

- **Risks / edge cases**
  - Relative DOCTYPE reference (`xkb.dtd`) can break if fixture is moved or parser sandboxing disallows external DTD lookup.
  - Minimal schema coverage means it won’t catch regressions in variant/model/option handling.
  - Single-character layout name may mask issues that appear only with real-world layout identifiers.

- **Study notes**
  - Good baseline fixture for “smallest valid registry” behavior.
  - When tracing failures, compare this file with sibling fixtures in `without-rules-2` to understand what incremental fields trigger behavior changes.


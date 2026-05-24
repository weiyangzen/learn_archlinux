# Research: sources/input/libxkbcommon/test/data/extensions/with-rules-2/p1/rules/evdev.post

Source group: `group-022756-318ae5d7db84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/libxkbcommon/test/data/extensions/with-rules-2/p1/rules/evdev.post`

- **Purpose**: Minimal XKB rules fragment used as test data; defines how an option token maps into symbols includes.
- **Important symbols/configuration**:
  - `! option = symbols`: declares a mapping table from option names to symbols expressions.
  - `opt:1 = +11`: selecting option `opt:1` appends symbols component `11`.
- **Dependencies**:
  - Consumed by libxkbcommon rules-processing logic (rules file parser).
  - Semantically paired with `evdev.xml` where `opt:1` is declared in registry metadata.
- **Integration role**:
  - Provides the executable rule side of an option definition; likely validated in tests that combine XML-declared options with rules resolution.
- **Risks / edge cases**:
  - Extremely terse fixture; if parser behavior changes around whitespace/table syntax, this file is sensitive.
  - `+11` is opaque in isolation; meaning depends on broader test fixture content not shown here.
- **Study notes**:
  - Good example of classic `rules` table syntax and option-to-symbols indirection.
  - Use to trace how option IDs become final symbol include expressions.

### FILE: `sources/input/libxkbcommon/test/data/extensions/with-rules-2/p1/rules/evdev.xml`

- **Purpose**: XML registry metadata for XKB options in this test fixture; declares option group and selectable option names.
- **Important symbols/configuration**:
  - Root: `<xkbConfigRegistry version="1.1">` with `<!DOCTYPE ... "xkb.dtd">`.
  - `<group allowMultipleSelection="true">`: option group permits multi-select.
  - Group name: `opt`.
  - Option entry: `opt:1` with description `"1"`.
  - Group description is placeholder `???`.
- **Dependencies**:
  - Requires `xkb.dtd` schema reference.
  - Consumed by XML-side registry parsing in test pipeline.
  - Must align with rules-side token `opt:1` in `evdev.post`.
- **Integration role**:
  - Supplies discoverability/metadata layer for options, while `.post` supplies actual mapping behavior.
  - Together they test extension behavior for “with-rules-2” fixture set.
- **Risks / edge cases**:
  - Placeholder description (`???`) may be intentional for tests; could fail stricter validation or documentation quality checks.
  - `allowMultipleSelection="true"` with only one option is structurally valid but not behaviorally rich.
- **Study notes**:
  - Distinguish registry XML (UI/metadata-oriented) from rules files (resolution logic).
  - Useful for confirming name consistency requirements (`opt:1`) across XML and rules artifacts.


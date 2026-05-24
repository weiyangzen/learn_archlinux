# Research: sources/input/libxkbcommon/test/data/extensions/with-rules-2/p2/rules/evdev.extras.xml

Source group: `group-022758-42bfad17673c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/libxkbcommon/test/data/extensions/with-rules-2/p2/rules/evdev.extras.xml`

- **Purpose**
  - Defines an extra XKB option registry fragment for tests, adding an option group with one option (`opt:2`) under base option namespace `opt`.
- **Important symbols/configuration**
  - Root: `<xkbConfigRegistry version="1.1">` with DTD `xkb.dtd`.
  - `<group allowMultipleSelection="true">`: options in this group can be combined.
  - Group `configItem`:
    - `<name>opt</name>`
    - `<description>!!!</description>`
    - `popularity="exotic"`
  - Option entry:
    - `<name>opt:2</name>`
    - `<description>2</description>`
    - `popularity="exotic"`
- **Dependencies**
  - Depends on XKB registry XML schema/DTD (`xkb.dtd`) and libxkbcommon test loader logic for `*.extras.xml`.
  - Semantically paired with rules mapping file (`evdev.post`) that gives `opt:2` behavior.
- **Integration role**
  - Supplies metadata/registry side of a synthetic option extension; likely merged with base `evdev` test rules during extension processing in `with-rules-2/p2`.
- **Risks**
  - Minimal descriptions (`!!!`, `2`) are intentionally non-user-friendly; safe for tests but poor for real configs.
  - If parser expectations around group naming or option registration change, this fixture may fail unexpectedly.
- **Study notes**
  - Key test pattern: XML declares availability of `opt:2`; actual symbol effect is not here, but in `.post`.

---

### FILE: `sources/input/libxkbcommon/test/data/extensions/with-rules-2/p2/rules/evdev.post`

- **Purpose**
  - Provides post-rules mapping from option name to symbols include, specifically for `opt:2`.
- **Important symbols/configuration**
  - Rule header: `! option = symbols`
  - Mapping: `opt:2 = +2:all`
    - Selecting option `opt:2` appends symbols include `2` for scope `all`.
- **Dependencies**
  - Consumes option name declared in companion XML (`evdev.extras.xml`).
  - Depends on XKB rules parser behavior for `.post` fragments and symbols resolution for `2`.
- **Integration role**
  - Behavioral half of the extension: translates registry option selection into effective symbols augmentation in the test pipeline.
- **Risks**
  - Requires symbol map `2` to exist in test context; missing symbol definitions would break downstream resolution.
  - Tight coupling to exact option token `opt:2`; renames in XML without synchronized rule updates cause mismatch.
- **Study notes**
  - This is a compact fixture illustrating the separation of:
    - registry declaration (`*.extras.xml`)
    - rule effect binding (`*.post`).


# Research: sources/input/libxkbcommon/test/data/extensions/without-rules-2/p2/rules/evdev.extras.xml

Source group: `group-022766-5b1af0d22107`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/libxkbcommon/test/data/extensions/without-rules-2/p2/rules/evdev.extras.xml`

### Purpose
Minimal XKB registry extension fixture used by libxkbcommon tests.  
It contributes an additional layout definition (`b`) via an `evdev.extras.xml` file, likely to validate extension/merge behavior when base rules are absent or partial (`without-rules-2` scenario).

### Important Symbols / Configuration
- Root: `<xkbConfigRegistry version="1.1">`
- DTD declaration: `<!DOCTYPE xkbConfigRegistry SYSTEM "xkb.dtd">`
- Layout container: `<layoutList>`
- Single layout entry:
  - `<name>b</name>`
  - `<description>B</description>`
  - `<configItem popularity="exotic">...`

### Dependencies
- XML must conform to `xkb.dtd` schema expected by XKB registry parsers.
- Consumed by libxkbcommon test harness and rules-loading logic for `evdev`-style registry data.

### Integration Role
Acts as a small, deterministic input in extension test data under:
`test/data/extensions/without-rules-2/p2/rules/`.
Its role is to provide one extra layout candidate so tests can assert parsing and inclusion behavior of supplemental registry XML.

### Risks / Edge Cases
- Very sparse fixture: only one layout, no variants/options; may not expose broader merge/pathology cases.
- `popularity="exotic"` is metadata only; tests should avoid over-coupling to presentation metadata unless intentional.
- Reliance on DTD/schema assumptions; parser behavior may differ if DTD loading/validation mode changes.

### Study Notes
- Compare with sibling fixtures in `without-rules-*` and other `evdev*.xml` files to understand expected merge precedence.
- Check corresponding test assertions for whether only `name` is semantically required vs full `configItem` content.
- Useful as a canonical “minimal valid extras registry” example.


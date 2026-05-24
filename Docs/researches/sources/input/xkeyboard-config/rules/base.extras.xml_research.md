# Research: sources/input/xkeyboard-config/rules/base.extras.xml

Source group: `group-022847-684a6e48819b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/xkeyboard-config/rules/README`
- **Purpose**: Defines the role of the `rules/` directory: it contains rule sets used to derive an exact XKB keyboard configuration.
- **Important symbols/configuration**: No schema or symbols here; it is a high-level contract statement for the directory.
- **Dependencies**: Implicitly tied to XKB rule-processing tooling that reads rule files in this directory.
- **Integration role**: Serves as orientation/documentation for maintainers and packagers; clarifies that files in this tree are authoritative inputs to XKB config selection.
- **Risks**: Very minimal; risk is mostly ambiguity due to brevity (it does not explain file precedence, merge behavior, or tooling expectations).
- **Study notes**: Treat this as scope metadata; real behavior is in rule files like `base*.xml` and related rule artifacts.

### `sources/input/xkeyboard-config/rules/base.extras.xml`
- **Purpose**: XML registry of *extra/exotic* XKB layouts, variants, and options. It extends the base rule set with less-common language/script and ergonomic/programmer layouts, plus a few extra option toggles.
- **Important symbols/configuration**:
  - Root/Schema: `<!DOCTYPE xkbConfigRegistry SYSTEM "xkb.dtd">` and `<xkbConfigRegistry>`.
  - Core sections: `<modelList/>`, `<layoutList>`, `<optionList>`.
  - Layout metadata keys in `<configItem>`: `name`, `shortDescription`, `description`, `countryList/iso3166Id`, `languageList/iso639Id`, optional `popularity="exotic"`.
  - Variants: `<variantList><variant><configItem>...`.
  - Options grouped by behavior in `<group allowMultipleSelection="...">`:
    - `lv3` (third-level chooser additions like `lv3:4_switch_isolated`, `lv3:9_switch_isolated`)
    - `caps` tweak (`caps:escape_shifted_compose`)
    - `parens` tweak (`parens:swap_brackets`)
- **Dependencies**:
  - Hard dependency on `xkb.dtd` for valid structure.
  - Semantic dependency on matching symbols/rules definitions elsewhere in xkeyboard-config (names like `us(intl-unicode)`, `ru(prxn)`, option ids, etc., must resolve in other rule/symbol files).
  - Uses ISO language/country codes as metadata conventions.
- **Integration role**:
  - Feeds XKB-aware consumers (desktop environment keyboard selectors, `setxkbmap`/rules resolvers, installers) with discoverable metadata for additional layouts/options.
  - Acts as catalog/UX layer: human-readable names + machine ids used to build selectable keyboard configurations.
- **Risks**:
  - **Identifier drift**: any `layout/variant/option` name mismatch with actual symbol rules breaks selection.
  - **Metadata quality**: incorrect or missing ISO codes can hurt filtering/localization in UI tools.
  - **Maintenance complexity**: very large registry increases chance of duplication, stale entries, or inconsistent naming conventions.
  - **Validation sensitivity**: malformed XML or DTD violations can invalidate the registry load.
- **Study notes**:
  - Read as a manifest, not keymap logic: this file names and classifies layouts; key behavior is implemented elsewhere.
  - `popularity="exotic"` is a useful signal for UI categorization and for scoping tests.
  - For auditing, verify each `name` path (`layout`, `variant`, `option`) against corresponding symbols/rules definitions and run XML validation against `xkb.dtd`.


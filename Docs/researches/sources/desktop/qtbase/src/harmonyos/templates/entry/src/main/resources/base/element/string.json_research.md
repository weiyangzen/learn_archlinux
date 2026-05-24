# Research: sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/resources/base/element/string.json

Source group: `group-014430-5fddebd01b30`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/resources/base/element/color.json`

- **Purpose**: Defines color resources for the HarmonyOS entry template; currently only startup/window background color.
- **Important symbols/config**:
  - `start_window_background = "#FFFFFF"` (pure white).
- **Dependencies**: Uses HarmonyOS resource JSON schema (`color` array with `name`/`value` pairs). Downstream UI/config files must reference this exact resource name.
- **Integration role**: Provides a default visual token likely consumed during app launch/start window rendering in generated HarmonyOS projects from this Qt template.
- **Risks**:
  - Hardcoded white may clash with dark theme branding or startup splash expectations.
  - If renamed/removed without updating references, runtime/resource-lookup failures can occur.
- **Study notes**:
  - Check template consumers for `start_window_background` references.
  - Verify whether theme variants (dark/light) are expected in other resource directories.

### `sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/resources/base/element/string.json`

- **Purpose**: Defines default string resources for the HarmonyOS entry template.
- **Important symbols/config**:
  - `module_desc = "module description"`
  - `QAbility_desc = "description"`
  - `QAbility_label = "label"`
- **Dependencies**: Follows HarmonyOS string resource schema (`string` array of `name`/`value`). Referencing code/config must match these names exactly.
- **Integration role**: Supplies baseline metadata/labels for generated module/ability definitions in Qt’s HarmonyOS template output.
- **Risks**:
  - Values are placeholders; shipping without replacement yields low-quality UX/store metadata.
  - No localization variants here; single-language defaults may be insufficient.
  - Renaming keys can break ability/module metadata resolution.
- **Study notes**:
  - Locate where `QAbility_*` and `module_desc` are consumed (likely ability/module config and UI labels).
  - Confirm localization strategy in sibling resource directories before extending strings.


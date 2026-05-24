# Research: sources/desktop/plasma-desktop/layout-templates/org.kde.plasma.desktop.defaultPanel/metadata.json

Source group: `group-011935-578337fb9d25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/layout-templates/org.kde.plasma.desktop.defaultPanel/metadata.json`

- **Purpose**
  - Declares a Plasma **layout template package** for the default desktop panel (`KPackageStructure: Plasma/LayoutTemplate`).
  - Provides plugin metadata (identity, localization, licensing, enablement) so Plasma can list/load this template.

- **Important symbols / configuration**
  - `KPlugin.Id`: `org.kde.plasma.desktop.defaultPanel` (primary identity key; should align with package directory naming).
  - `KPlugin.EnabledByDefault: true`: marks this template as active candidate by default.
  - `KPlugin.Name` / `Description`: user-facing strings with extensive locale variants.
  - `KPlugin.License: LGPLv2+`, `Website`, `Authors`: compliance/provenance metadata.
  - `X-Plasma-ContainmentCategories: ["panel"]`: scopes template to panel containment use.
  - `X-Plasma-Shell: "plasmashell"`: shell target constraint.

- **Dependencies**
  - KDE Plasma KPackage/plugin metadata loader expects these keys and schema shape.
  - Plasma i18n/localization system consumes the translated `Name[...]` and `Description[...]` fields.
  - Runtime behavior depends on companion layout template content (not shown here) that actually defines widgets/layout.

- **Integration role**
  - Acts as the discovery/registration entry for the “Default Panel” template in Plasma Desktop.
  - Bridges package identity and UI presentation so setup/default layout flows can include this panel template.

- **Risks / maintenance concerns**
  - ID or shell/category mismatch can make the template undiscoverable or mis-scoped.
  - `EnabledByDefault` changes affect first-run/default UX broadly.
  - Large translation blocks can drift (stale or inconsistent wording) without localization QA.
  - Any JSON syntax error blocks metadata parsing for this template.

- **Study notes**
  - Verify this metadata against the actual template payload files in the same package to confirm launcher/task manager/system tray composition.
  - Compare with other layout templates to understand mandatory vs optional metadata keys.
  - Track how Plasma selects among `EnabledByDefault` templates during initial configuration/reset flows.


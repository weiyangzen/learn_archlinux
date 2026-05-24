# Research: sources/desktop/gnome-shell/subprojects/extensions-tool/src/templates/quick-settings/stylesheet.css

Source group: `group-010342-6dbc189c1c25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gnome-shell/subprojects/extensions-tool/src/templates/quick-settings/extension.js`

**Purpose**
- Template GNOME Shell extension that adds a custom Quick Settings toggle (`Smile`) plus a matching panel indicator icon.
- Demonstrates minimal lifecycle wiring (`enable`/`disable`) and UI element registration for extensions.

**Important symbols / configuration**
- `ExampleToggle` (`QuickToggle` subclass):
  - Configured with `title: _('Smile')`, `iconName: 'face-smile-symbolic'`, `toggleMode: true`.
  - Uses `gettext` alias `_` for localizable UI text.
- `ExampleIndicator` (`SystemIndicator` subclass):
  - Creates `_indicator` via `_addIndicator()` and sets its `iconName`.
  - Instantiates `ExampleToggle`.
  - `toggle.bind_property('checked', this._indicator, 'visible', GObject.BindingFlags.SYNC_CREATE)` keeps indicator visibility synced to toggle state from creation time.
  - Pushes toggle into `quickSettingsItems` so GNOME Shell can render/manage it.
- `QuickSettingsExampleExtension` (`Extension` subclass):
  - `enable()`: creates indicator and registers with `Main.panel.statusArea.quickSettings.addExternalIndicator(...)`.
  - `disable()`: explicitly destroys all `quickSettingsItems`, then destroys indicator.

**Dependencies**
- GI module: `gi://GObject` (class registration, property binding).
- GNOME Shell internals:
  - `resource:///org/gnome/shell/ui/main.js`
  - `resource:///org/gnome/shell/ui/quickSettings.js` (`QuickToggle`, `SystemIndicator`)
  - `resource:///org/gnome/shell/extensions/extension.js` (`Extension`, `gettext`)
- Runtime expectation: GNOME Shell JS extension environment (GJS), not generic Node/browser JS.

**Integration role**
- Serves as scaffold/template used by `extensions-tool` for generating quick-settings style extensions.
- Shows canonical pattern for:
  - creating external quick settings items,
  - binding UI state to panel indicator visibility,
  - cleaning up on disable.

**Risks / caveats**
- Template is intentionally simple: no settings backend, persistence, or business logic.
- Relies on GNOME Shell resource paths/APIs that can change across Shell versions.
- If cleanup pattern is altered incorrectly (e.g., items not destroyed), extension reloads could leak actors/signals.

**Study notes**
- Good starter reference for property binding (`checked` ↔ `visible`) with `SYNC_CREATE`.
- To extend: connect toggle state to `Gio.Settings`, side effects, or DBus actions.
- Keep lifecycle strict: allocate in `enable`, fully release in `disable`.

---

### FILE: `sources/desktop/gnome-shell/subprojects/extensions-tool/src/templates/quick-settings/stylesheet.css`

**Purpose**
- Placeholder stylesheet for extension-specific CSS customizations.

**Important symbols / configuration**
- No selectors or variables defined yet; only a comment scaffold.

**Dependencies**
- Intended to be loaded by GNOME Shell extension stylesheet pipeline when present in generated extension.

**Integration role**
- Gives generated quick-settings extension a dedicated location for theme/UI overrides without modifying JS logic.

**Risks / caveats**
- Currently inert; no styling impact.
- Future CSS must account for GNOME Shell theme conventions and selector stability across versions.

**Study notes**
- Add only targeted selectors; avoid broad overrides that can clash with shell theme or other extensions.


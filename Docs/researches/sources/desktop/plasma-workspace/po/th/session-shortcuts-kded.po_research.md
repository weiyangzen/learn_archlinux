# Research: sources/desktop/plasma-workspace/po/th/session-shortcuts-kded.po

Source group: `group-013054-a46b0256b247`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/th/plasmashell.po`
- **Purpose**: Thai localization catalog for `plasmashell` UI strings (desktop view, OSD, panel, shell actions, startup/error messaging).
- **Important symbols/config**:
  - Standard PO header fields plus `Plural-Forms: nplurals=1; plural=0;` (Thai single plural form).
  - Source-linked entries from `desktopview.cpp`, `osd.cpp`, `shellcorona.cpp`, `main.cpp`, etc.
  - Context-heavy entries (`msgctxt`) and format placeholders (`%1`, `%2`), plus KUIT markup (`<nl/>`, `<icode>`, `<filename>`).
- **Dependencies**: KDE i18n/gettext pipeline (`kde-format`, `kde-kuit-format`), runtime string lookup via Plasma/Qt localization.
- **Integration role**: Provides Thai strings across core Plasma shell UX, including edit mode actions, preview banner controls, OSD toggles, and startup failure messages.
- **Risks**:
  - One untranslated entry: `qml/OsdItem.qml` percentage string has empty `msgstr`.
  - Potential semantic drift: `msgid "KDE Plasma 6.0 Beta 2"` is translated as `RC1`.
  - Older translator revision date (`2025-03-04`) vs newer POT creation (`2026-05-19`) suggests possible partial lag.
  - Placeholder/markup correctness is critical; any breakage can cause malformed runtime text.
- **Study notes**: Audit for placeholder parity and context accuracy, then run PO validation (`msgfmt --check`) and compare against latest POT for missing/fuzzy coverage.

### `sources/desktop/plasma-workspace/po/th/plasmawindowed.po`
- **Purpose**: Thai translations for `Plasma Windowed` mode CLI/app window strings.
- **Important symbols/config**:
  - Entries map to `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
  - Contains option/help strings for debugger enablement, plugin forcing, applet arguments, tray persistence behavior.
  - Uses `%1` substitution in window close action.
- **Dependencies**: KDE gettext-based localization consumption by plasmawindowed executable and related corona/view components.
- **Integration role**: Localizes command-line/help and runtime window actions for standalone plasmoid hosting.
- **Risks**:
  - Header timestamps show POT (`2026-02-05`) newer than PO revision (`2025-03-04`), so untranslated deltas may exist outside shown snippet.
  - Technical wording (“plasmoid stay alive”) can be ambiguous in Thai if not aligned with current product terminology.
- **Study notes**: Verify argument/help text matches current CLI behavior and ensure placeholder ordering remains intact.

### `sources/desktop/plasma-workspace/po/th/session-shortcuts-kded.po`
- **Purpose**: Thai localization for session-management shortcut actions exposed by `session-shortcuts-kded`.
- **Important symbols/config**:
  - Action strings include logout/shutdown/reboot with and without confirmation.
  - `msgctxt "@action"` used for action-scope disambiguation.
  - Thai plural form set to single form.
- **Dependencies**: KDE daemon/action infrastructure plus gettext catalogs for localized action names in shortcut/UI surfaces.
- **Integration role**: Ensures Thai labels for global/session shortcut actions in Plasma session management flows.
- **Risks**:
  - PO revision (`2025-03-02`) predates POT (`2025-11-17`), so catalog may miss newer actions/options.
  - “Without Confirmation” strings are high-impact UX text; mistranslation could lead to unintended destructive actions.
- **Study notes**: Prioritize terminology review for safety-critical actions and confirm no new untranslated action IDs in current POT.

### `sources/desktop/plasma-workspace/po/th/soliduiserver.po`
- **Purpose**: Thai localization for `soliduiserver` device-access prompts (currently active string is password-required prompt).
- **Important symbols/config**:
  - Very old translation metadata (`PO-Revision-Date: 2008-11-24`) with legacy translators.
  - Active entry: `soliduiserver.cpp:63` with `%1` device name placeholder.
  - Several obsolete (`#~`) historical autorun/autoopen strings retained as comments.
- **Dependencies**: Solid UI server device event handling + KDE i18n loading for prompt display.
- **Integration role**: Localizes device authentication prompt shown during storage/device access flows.
- **Risks**:
  - Significant staleness gap between PO revision (2008) and POT creation (`2025-11-17`) indicates likely outdated language/style.
  - Obsolete entries suggest historical churn; active coverage may be minimal or incomplete.
  - Password/security prompt wording must be precise to avoid confusion during sensitive operations.
- **Study notes**: Treat as high-priority refresh candidate; re-sync with latest POT, modernize phrasing, and revalidate placeholder handling.


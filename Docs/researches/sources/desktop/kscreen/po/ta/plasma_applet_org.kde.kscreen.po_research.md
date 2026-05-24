# Research: sources/desktop/kscreen/po/ta/plasma_applet_org.kde.kscreen.po

Source group: `group-010873-f23da5ee48b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kscreen/po/ta/kcm_kscreen.po`

**Purpose**
- Tamil localization for the KScreen Display Configuration KCM (system settings module), covering C++ backend error strings and QML UI text for per-display/global display controls.

**Important symbols / configuration**
- PO header metadata: `Language: ta`, `Plural-Forms: nplurals=2; plural=n != 1;`, `POT-Creation-Date: 2026-05-08`, `PO-Revision-Date: 2026-05-10`.
- Source references show scope: `kcm.cpp`, `output_model.cpp`, and many `ui/*.qml` files.
- Uses contextual disambiguation heavily via `msgctxt` (e.g., width×height formats, listbox labels, tooltips).
- Contains pluralized confirmation countdown (`msgid_plural` for revert timer).
- Includes obsolete historical entries prefixed with `#~` (kept for translation history, not active at runtime).

**Dependencies**
- KDE i18n/gettext pipeline (`kde-format`, `kde-kuit-format`, `msgctxt`, plural forms).
- Runtime consumers: KScreen KCM C++ + QML UI components.
- Semantic tags like `<nl/>` in KUIT-formatted tooltips must remain structurally valid.

**Integration role**
- Directly controls Tamil UX text for display setup flows: identifying screens, apply/revert safety prompt, scaling, HDR/EDR, ICC profiles, color accuracy, brightness/DDC/CI, adaptive sync, overscan, priorities, and layout editing.
- High functional coverage means this file is effectively the Tamil voice of most advanced KScreen settings.

**Risks**
- One visible untranslated entry: `msgid "Overscan:"` has empty `msgstr`.
- Technical terminology density (HDR, EDR, ICC, DDC/CI, color resolution bits) increases risk of inconsistent or hard-to-understand wording.
- Small punctuation/spacing differences in formatted numeric strings (`%1%`, `%1 × %2`) can break UI polish if altered incorrectly.
- Large tooltip texts are prone to drift when upstream behavior changes.

**Study notes**
- Validate translation completeness with `msgfmt --check` and fuzzy/untranslated scans.
- Prioritize review of safety-critical and behavior-explaining strings (apply/revert, backend missing, unsupported config).
- Keep an eye on recently added color/HDR pipeline strings; they likely evolve quickly upstream.

---

### `sources/desktop/kscreen/po/ta/kscreen_common.po`

**Purpose**
- Tamil localization for shared/common KScreen action labels (not the full KCM), especially OSD display-switch actions.

**Important symbols / configuration**
- Header is older relative to template: `PO-Revision-Date: 2023-01-31` vs `POT-Creation-Date: 2025-11-17`.
- References: `osdaction.cpp`, `utils.cpp`.
- Multiple entries marked `#, fuzzy`, indicating uncertain/outdated translations.
- Some `msgstr` are empty (`Mirror screens`, `Extend to left of built-in screen`).

**Dependencies**
- KDE gettext localization flow.
- Consumed by OSD/action-selection UI paths in KScreen.

**Integration role**
- Provides end-user labels for quick display mode switching (external only, built-in only, mirror, extend, unchanged).

**Risks**
- Fuzzy + untranslated strings can cause mixed-language UI in Tamil sessions.
- Wording mismatches from previous source strings (seen in fuzzy history comments) can mislead users in high-impact display-switch actions.
- Stale revision suggests this file may lag feature/terminology updates.

**Study notes**
- High-priority cleanup target: resolve all `fuzzy` flags and fill empty translations.
- Re-verify directional semantics (“left/right of built-in screen”) for correctness.

---

### `sources/desktop/kscreen/po/ta/plasma_applet_org.kde.kscreen.po`

**Purpose**
- Tamil localization for the Plasma KScreen applet, focused on presentation mode and quick access to display settings/layout.

**Important symbols / configuration**
- Header shows older translation revision: `PO-Revision-Date: 2022-05-24` with newer template `POT-Creation-Date: 2026-05-04`.
- QML references: `main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`.
- Contains pluralized enforcement message (`%2 and %1 other application(s)...`) and context-annotated variants for app-enforced presentation mode reasons.

**Dependencies**
- KDE i18n/gettext and QML runtime strings.
- Functional dependency on presentation mode state reporting (user-enforced vs app-enforced).

**Integration role**
- User-facing text in tray/applet workflows: enabling presentation mode, explaining power behavior, listing enforcing apps, linking to display configuration, and screen layout constraints.

**Risks**
- Older revision date may mean untranslated or outdated phrasing is possible as applet behavior evolves.
- App-name/parameter interpolation (`%1`, `%2`) must stay grammatically robust in Tamil across singular/plural forms.
- Presentation-mode wording impacts user trust (power-saving overrides), so ambiguity is costly.

**Study notes**
- Compare against current POT for missing new keys.
- Manually test plural/context strings with simulated enforcement counts to ensure natural Tamil output.


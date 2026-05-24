# Research: sources/desktop/plasma-workspace/po/sa/plasma_wallpaper_org.kde.image.po

Source group: `group-012993-25a5e5cb10a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `plasma_wallpaper_org.kde.image.po`
**Purpose**
- Sanskrit localization catalog for Plasma’s image wallpaper plugin and related CLI/action paths (wallpaper picker, slideshow, apply tool, file-manager action plugin).

**Important symbols / configuration**
- Header metadata: `POT-Creation-Date: 2026-02-06`, `PO-Revision-Date: 2024-12-24`, `Language: sa`, `Plural-Forms: nplurals=2; plural=(n>2);`.
- Rich context usage via `msgctxt` (`@title:window`, `@action:button`, etc.) to disambiguate UI labels.
- Contains pluralized entries for time intervals (`%1 hour/minute/second`).
- Includes `#, fuzzy` entries and several empty `msgstr` values (dynamic wallpaper switch options, select all/none, configure button).

**Dependencies**
- Consumed by KDE i18n/KI18n + gettext pipeline.
- Bound to source strings from QML/C++ modules like `config.qml`, `ThumbnailsComponent.qml`, `plasma-apply-wallpaperimage.cpp`, `imagebackend.cpp`.

**Integration role**
- Provides runtime UI text for wallpaper configuration in Plasma desktop settings and wallpaper-application tooling.
- Error/reporting strings from CLI helper (`plasma-apply-wallpaperimage`) are localized here.

**Risks**
- Fuzzy and untranslated strings can surface in English or with incorrect semantics in Sanskrit UI.
- Some translations appear mixed-language/transliterated (“Get New...”, “Wallpaper इति सेट्...”), risking inconsistent UX terminology.
- Stale `PO-Revision-Date` vs newer POT can imply drift for newly introduced options (notably dynamic wallpaper controls).

**Study notes**
- Prioritize clearing fuzzy markers and filling empty `msgstr`.
- Verify placeholder safety (`%1`) and sentence-fragment contexts (“Switch dynamic wallpapers: …”) for grammatical correctness.

---

## `plasmashell.po`
**Purpose**
- Main Sanskrit localization catalog for `plasmashell` UI/messages: desktop banner states, edit mode toggles, OSD status texts, panel actions, startup failure messaging, shell shortcuts.

**Important symbols / configuration**
- Header: `POT-Creation-Date: 2026-05-19`, `PO-Revision-Date: 2024-12-24`, same plural form rule.
- Covers version-label templates (`KDE Plasma %1`, beta/RC variants), OSD short texts, and action labels.
- Contains at least one fuzzy item (`Exit Edit Mode`) and some empty translations (`%1%`, “Manage Desktops and Panels…”).

**Dependencies**
- Tied to many shell sources: `desktopview.cpp`, `osd.cpp`, `panelview.cpp`, `shellcorona.cpp`, `main.cpp`, `qml/OsdItem.qml`, etc.
- Uses KDE formatting contexts (`kde-format`, `kde-kuit-format`), so markup tokens like `<nl/>` must remain structurally intact.

**Integration role**
- Central locale layer for user-visible shell behavior and diagnostics (startup/OpenGL failure, preview banner prompts, power/audio/touchpad/wifi/bluetooth OSD).

**Risks**
- Untranslated/fuzzy entries can cause mixed-language core shell UX.
- OSD strings are intentionally short; overlong Sanskrit translations may truncate in overlays.
- Hardcoded historical strings (`KDE Plasma 6.0 Alpha/Beta/RC`) are source-driven; translation quality still affects support/debug workflows.

**Study notes**
- Review short OSD phrasing for brevity and consistency.
- Confirm placeholders `%1/%2` and KUIT tags render correctly in Sanskrit grammar.

---

## `plasmashellprivateplugin.po`
**Purpose**
- Sanskrit translations for internal/private shell plugin components: battery labels, calendar UI, session/private settings text, widget explorer categories/filters/install flow, timezone selector UI.

**Important symbols / configuration**
- Header: `POT-Creation-Date: 2026-04-24`, `PO-Revision-Date: 2024-12-24`.
- Significant breadth: QML calendar navigation, KConfig entry labels (`kscreenlockersettings.kcfg`), widget compatibility warnings, widget categories.
- Multiple `#, fuzzy` entries and many empty translations in timezone selector and some tooltips/filters.

**Dependencies**
- Connected to modules under `batterycontrol/`, `calendar/qml/`, `sessionsprivate/`, `shellprivate/`, `timezoneselector/`.
- Relies on consistent `msgctxt` for category/filter meanings and warning specificity.

**Integration role**
- Supplies localized text for internal shell plugin surfaces users still see frequently (calendar popups, widget explorer, timezone picker, compatibility errors).

**Risks**
- Empty/fuzzy strings in timezone selector can degrade discoverability/accessibility in date-time settings.
- Compatibility warning strings are operationally important; mistranslation may confuse upgrade path (update widget vs update Plasma).
- Category mis-translation can affect widget browsing comprehension.

**Study notes**
- Focus first on untranslated timezone and filter labels (`Choose…`, `Region:`, `Time zone:`, `Zoom in/out`).
- Recheck fuzzy compatibility messages for precise version-direction meaning.

---

## `plasmawindowed.po`
**Purpose**
- Sanskrit catalog for `plasmawindowed`, the mode that runs a plasmoid in its own window.

**Important symbols / configuration**
- Header indicates older translator metadata (`Kali <EMAIL@ADDRESS>`) and `PO-Revision-Date: 2024-12-13`.
- Key CLI/runtime strings: app title, debugger flag, shell plugin forcing, applet argument passing, tray persistence behavior, window close action (`Close %1`).

**Dependencies**
- Maps to `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- Used via gettext/KI18n at app startup and argument/help text display.

**Integration role**
- Localizes user-facing command-line descriptions and window captions for windowed plasmoid execution.

**Risks**
- Minimal catalog but high visibility in help/CLI; untranslated or awkward strings reduce usability for Sanskrit users.
- Legacy metadata may indicate maintenance lag relative to newer POT entries.

**Study notes**
- Validate technical terms (“plasmoid”, “shell plugin”) for consistency with broader Plasma Sanskrit terminology.

---

## `session-shortcuts-kded.po`
**Purpose**
- Sanskrit translations for KDED session-management shortcut actions (logout/shutdown/reboot, with/without confirmation).

**Important symbols / configuration**
- Header: `POT-Creation-Date: 2025-11-17`, `PO-Revision-Date: 2025-03-02`, updated translator metadata.
- Small, action-focused string set with `@action` context for logout-screen entry.

**Dependencies**
- Sourced from `main.cpp` of the session-shortcuts KDED module.
- Integrated into global shortcut/action infrastructure in Plasma session management.

**Integration role**
- Drives labels users see in shortcut assignment/UI triggers for session lifecycle actions.

**Risks**
- Semantic precision matters: “without confirmation” must remain unambiguous to prevent unintended disruptive actions.
- Small file can be overlooked during updates; missing strings would immediately appear in UX-critical flows.

**Study notes**
- Confirm consistent imperative tone across all session actions.

---

## `soliduiserver.po`
**Purpose**
- Sanskrit localization for `soliduiserver` prompt text requesting password for protected device/resource access.

**Important symbols / configuration**
- Single core message with placeholder `%1`: `'%1' needs a password...`.
- Header has older revision metadata and generic translator identity.

**Dependencies**
- Used by `soliduiserver.cpp`; depends on runtime substitution of `%1` (device/resource name).

**Integration role**
- Provides localized authentication prompt in hardware/storage access workflows handled by Solid UI server.

**Risks**
- Placeholder position/quoting must remain intact; any break can produce malformed prompts.
- Single-string catalog means untranslated/misleading text has direct impact on security-sensitive prompt clarity.

**Study notes**
- Verify formal phrasing clearly communicates credential request and target object `%1`.


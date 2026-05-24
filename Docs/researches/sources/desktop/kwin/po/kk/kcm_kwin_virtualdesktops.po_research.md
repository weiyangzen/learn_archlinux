# Research: sources/desktop/kwin/po/kk/kcm_kwin_virtualdesktops.po

Source group: `group-011062-cd546dd4e07e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/kk/kcm_kwin_scripts.po`

**Purpose**
- Kazakh (`kk`) localization catalog for the KWin Scripts KCM (install/import/remove scripts UI).

**Important symbols/config**
- Header metadata: `Language: kk`, `Plural-Forms: nplurals=1; plural=0;`.
- Source bindings: `module.cpp` and `ui/main.qml`.
- Key UI strings: script import file filter (`*.kwinscript`), install/get-new/delete actions, install/uninstall success/error messages.
- Contains `#, fuzzy` markers and several empty `msgstr` values.

**Dependencies**
- KDE i18n/gettext PO pipeline.
- Runtime consumers in KCM C++ (`module.cpp`) and QML (`ui/main.qml`).

**Integration role**
- Provides user-facing text for script management workflows, including KNewStuff-style “Get New…” entry and error surfacing from install services.

**Risks**
- Old translation revision date (2013) vs modern POT date (2025) suggests drift.
- Untranslated and fuzzy strings can cause mixed-language UI and reduced clarity for failure states.

**Study notes**
- Prioritize filling empty `msgstr` entries for error/success messages first (highest UX impact).
- Re-validate fuzzy entries against current English source wording, especially action labels and file filter text.

---

## `sources/desktop/kwin/po/kk/kcm_kwin_virtualdesktops.po`

**Purpose**
- Kazakh localization for the Virtual Desktops KCM in KWin.

**Important symbols/config**
- References span `desktopsmodel.cpp` and `ui/main.qml`.
- Strings cover desktop naming, add/rename/remove flows, compositor error messages, wrap navigation, per-screen switching, animation/OSD toggles.
- Uses pluralized source (`msgid_plural`) with single-form Kazakh PO rule (`nplurals=1`).

**Dependencies**
- KWin compositor-facing backend (`desktopsmodel.cpp`) and QML settings UI.
- KDE i18n plural handling.

**Integration role**
- Bridges backend state/errors (compositor communication/save failures) to end-user settings UI for desktop grid/layout behavior.

**Risks**
- Many empty translations and fuzzy flags; warning/error messages currently likely fallback to English.
- Stale PO revision (2013) vs POT (2026) implies significant feature-string growth not fully localized.

**Study notes**
- Check terminology consistency for “virtual desktop(s)” vs legacy “desktop” wording.
- Validate plural rendering paths even with single plural form to avoid formatting regressions.

---

## `sources/desktop/kwin/po/kk/kcm_kwindecoration.po`

**Purpose**
- Kazakh localization for Window Decoration KCM (themes, titlebar buttons, border sizes) plus related CLI helper text.

**Important symbols/config**
- References include `declarative-plugin/buttonsmodel.cpp`, `kcm.cpp`, `kwin-applywindowdecoration.cpp`, multiple QML files, and `utils.cpp`.
- Exposes button taxonomy (menu, minimize/maximize/close, keep above/below, screenshot hiding button, spacer).
- Includes border-size option labels and “Get New…” flows.

**Dependencies**
- KCM UI (QML/C++) and CLI utility (`kwin-applywindowdecoration`).
- Aurorae/theme resolution and session settings persistence path indicated by CLI messages.

**Integration role**
- Localization layer for both interactive settings UI and command-line theme application feedback.

**Risks**
- Some strings are untranslated/fuzzy; important operational CLI outcomes may appear untranslated.
- One visible source/message mismatch risk: success text mentions “pointer theme” in a window decoration tool context, worth upstream source review.

**Study notes**
- High-value pass: CLI error/success messages, button labels, and tooltip guidance for screenshot-hiding control.
- Reconcile legacy removed strings (`#~`) with current terminology to avoid inconsistent translator memory reuse.

---

## `sources/desktop/kwin/po/kk/kcm_kwinrules.po`

**Purpose**
- Kazakh localization for KWin Window Rules KCM (rule matching, per-property enforcement modes, import/export/edit UI).

**Important symbols/config**
- Core references: `kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`, and QML editor/view files.
- Encodes rule semantics vocabulary: `Apply initially`, `Apply now`, `Remember`, `Do not affect`, `Force`, `Force temporarily`.
- Large property surface: matching keys (class/title/role/types), geometry/placement, stacking, visibility in taskbar/pager/switcher, compositing/layer/sync/tearing, screenshot hiding.

**Dependencies**
- KWin rule engine models and QML editor components.
- KDE i18n and KUIT markup (`kde-kuit-format`) for rich tooltips.

**Integration role**
- Critical UX layer for advanced per-window behavior control; translates both simple labels and complex explanatory tooltips.

**Risks**
- Very large catalog with many new untranslated strings; partial localization can make advanced rules hard to configure correctly.
- Complex KUIT-formatted tooltips increase risk of markup mistakes or mistranslation of nuanced behavior.

**Study notes**
- Prioritize translation of enforcement-mode explanations and warning tooltips (highest misconfiguration risk).
- Validate consistency between model property names and editor labels to prevent user confusion in rule creation.

---

## `sources/desktop/kwin/po/kk/kcm_kwintabbox.po`

**Purpose**
- Kazakh localization for Task Switcher/Tabbox configuration (Alt+Tab behavior, filtering, visualization, shortcuts).

**Important symbols/config**
- References include `layoutpreview.cpp`, `main.cpp`, `main.ui`, `shortcutsettings.cpp`.
- Covers preview launcher CLI args, switch order/filter options, desktop/activity/screen scoping, delay settings, screen target, and multiple shortcut action names.
- Includes updated naming (“Peek at Desktop”, “Task Switcher Styles”).

**Dependencies**
- Tabbox backend preview code, Qt UI form, and shortcut registration/settings components.
- Desktop effects integration for visualization/highlight options.

**Integration role**
- Localizes both configuration controls and action names visible in shortcut systems and settings dialogs.

**Risks**
- Many untranslated strings in settings UI can degrade discoverability of advanced filtering/sort behavior.
- Terminology drift from older “Show Desktop” phrasing to “Peek at Desktop” may cause inconsistency if not harmonized.

**Study notes**
- Ensure shortcut action names are translated consistently across main/alternative/current-application variants.
- Review delay/screen-target labels for clarity since they directly affect interaction feel.

---

## `sources/desktop/kwin/po/kk/kcmkwinscreenedges.po`

**Purpose**
- Kazakh localization for Screen Edges/Corners KCM (mouse edge triggers, touch edge gestures, barriers, desktop switching).

**Important symbols/config**
- Source refs: `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`.
- Action catalog includes lock screen, KRunner, activity manager, launcher, present windows variants, overview/grid, window switching toggles.
- Config labels for activation delay, reactivation cooldown, corner/edge barrier behavior, tiling/maximize drag behaviors.

**Dependencies**
- KWin edge-action backend for mouse/touch.
- UI forms for desktop edge behavior and multi-screen pointer barrier tuning.

**Integration role**
- Translation layer for a behavior-heavy KCM where precise wording is important for avoiding accidental triggers.

**Risks**
- Untranslated items in action list and barrier explanations can lead to misconfiguration in multi-monitor setups.
- Legacy terminology remnants (`Show Desktop`) vs current `Peek at Desktop` may produce inconsistent UX if mixed elsewhere.

**Study notes**
- Prioritize barrier and delay-related explanatory text; these are hardest for users to infer from labels alone.
- Verify consistency of action names shared with other KCMs (overview, present windows, task switching).

---

## `sources/desktop/kwin/po/kk/kcmkwm.po`

**Purpose**
- Kazakh localization for the general Window Behavior KCM (focus policy, titlebar/window actions, movement/snap, advanced placement, picture-in-picture).

**Important symbols/config**
- Broad UI coverage: `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`, plus `main.cpp`, `windows.cpp`.
- Key configurable domains: focus/activation policies, focus stealing prevention levels, click/wheel action maps, snap zones (`px`), placement policy, virtual desktop activation behavior, PiP corner/margin.
- Rich explanatory descriptions in `windows.cpp` and long whatsThis HTML blocks.

**Dependencies**
- KWin core behavior settings, multi-tab KCM UI, and KDE i18n HTML/KUIT handling.
- Interaction overlap with other KCMs (tabbox, rules, screen edges) via shared terminology.

**Integration role**
- Central localization for baseline window-management behavior; high impact on usability and mental model of KWin controls.

**Risks**
- Stale translation base (2013) with many fuzzy/untranslated modern strings (POT 2026).
- Dense explanatory text increases chance of outdated guidance and inconsistency across related modules.

**Study notes**
- High-priority audit: focus-policy descriptions and action-mapping labels (most user-visible and behavior-critical).
- Align terminology with newer modules (`Window menu`, `Peek at Desktop`, `Virtual Desktop`) to reduce cross-KCM cognitive friction.


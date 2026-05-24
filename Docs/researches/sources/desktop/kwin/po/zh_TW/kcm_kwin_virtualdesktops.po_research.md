# Research: sources/desktop/kwin/po/zh_TW/kcm_kwin_virtualdesktops.po

Source group: `group-011226-21459c406151`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/po/zh_TW/kcm_animations.po`
- **Purpose:** Traditional Chinese localization for KWin’s Animations KCM (global animation speed + per-effect animation selectors).
- **Important symbols/configuration:** `msgctxt` usage for UI semantics (`@label:listbox`, `@info:tooltip`), speed options (`Slow`, `Instant`), and effect labels (open/close, maximize, minimize, etc.).
- **Dependencies:** Strings referenced from `ui/main.qml` and `ui/AnimationComboBox.qml`; KDE i18n/kuit formatting (`kde-format`, `kde-kuit-format`).
- **Integration role:** Supplies zh_TW UI text consumed by KCM QML at runtime.
- **Risks:** GTK caveat tooltip is nuanced; mistranslation could mislead behavior expectations. `PO-Revision-Date` (2025) is older than POT (2026), so untranslated/fuzzy drift risk.
- **Study notes:** Good example of context-rich short UI labels and tooltip localization consistency.

### `sources/desktop/kwin/po/zh_TW/kcm_kwin_effects.po`
- **Purpose:** zh_TW localization for Desktop Effects KCM list/filter/download UI.
- **Important symbols/configuration:** Core actions (`Get New…`, `Configure Filter`, `Exclude unsupported effects`), metadata presentation (`Author`, `License`).
- **Dependencies:** `ui/Effect.qml`, `ui/main.qml`; KDE “Get New” flow.
- **Integration role:** Localized strings for effect browser and per-effect configuration affordances.
- **Risks:** Many `#~` obsolete strings indicate UI evolution; translation may lag modern feature surface. `PO-Revision-Date` (2023) far behind POT (2025).
- **Study notes:** Useful for tracking deprecations through commented old msgids.

### `sources/desktop/kwin/po/zh_TW/kcm_kwin_scripts.po`
- **Purpose:** zh_TW localization for KWin scripts management/import UI.
- **Important symbols/configuration:** Import flow strings (`Import KWin Script`, `*.kwinscript`), success/error templates with placeholders `%1`, install/delete actions.
- **Dependencies:** `module.cpp`, `ui/main.qml`, install service error plumbing.
- **Integration role:** User-facing feedback for script package lifecycle (install/uninstall/get-new/delete).
- **Risks:** Terminology alternates between 文稿/指令稿 in translations; potential consistency/usability issue.
- **Study notes:** Placeholder-bearing error/success strings are key for validating runtime interpolation.

### `sources/desktop/kwin/po/zh_TW/kcm_kwin_virtualdesktops.po`
- **Purpose:** zh_TW localization for virtual desktop layout/count/navigation KCM.
- **Important symbols/configuration:** Row count, add/rename/remove desktop actions, wraparound navigation, per-screen switching, animation/OSD toggles.
- **Dependencies:** `desktopsmodel.cpp`, `ui/main.qml`, compositor communication paths.
- **Integration role:** Covers both control UI and compositor error messaging.
- **Risks:** Header contains suspicious fragment (`"dot tw>\n"`), likely metadata corruption. External-change warning string is critical for avoiding accidental overwrite.
- **Study notes:** Includes plural-aware desktop naming and conflict-warning UX text.

### `sources/desktop/kwin/po/zh_TW/kcm_kwindecoration.po`
- **Purpose:** zh_TW localization for window decoration themes, titlebar buttons, and CLI apply tool messaging.
- **Important symbols/configuration:** Button catalog (`Minimize`, `Keep above`, screenshot-hiding button), border size labels, `kwin-applywindowdecoration` status/error strings.
- **Dependencies:** `declarative-plugin/buttonsmodel.cpp`, `kcm.cpp`, `kwin-applywindowdecoration.cpp`, multiple QML views.
- **Integration role:** Bridges theme management UI, button customization UX, and command-line theme application outputs.
- **Risks:** Header has same `dot tw>` artifact. One likely source typo remains visible in translation context (“pointer theme” message in decoration tool path).
- **Study notes:** Rich file for mapping shared window-action vocabulary across KWin modules.

### `sources/desktop/kwin/po/zh_TW/kcm_kwinrules.po`
- **Purpose:** zh_TW localization for per-window/per-app rule editor (matching + property enforcement policies).
- **Important symbols/configuration:** Matching modes (`Exact`, `Substring`, `Regex`), enforcement policies (`Apply initially`, `Force`, `Remember`, etc.), large property taxonomy (size/position, arrangement, appearance), import/export flows (`*.kwinrule`).
- **Dependencies:** `kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`, `ui/*.qml`; strong reliance on KDE rich-text (`kde-kuit-format`).
- **Integration role:** Core language surface for one of KWin’s most complex KCMs; drives explanatory tooltips and safety warnings.
- **Risks:** Complexity is high; mistranslating policy semantics can cause destructive user behavior (e.g., unintended global matches, focus/shortcut lockouts).
- **Study notes:** Best source in this set for understanding KWin rule model semantics and UX guardrails.

### `sources/desktop/kwin/po/zh_TW/kcm_kwintabbox.po`
- **Purpose:** zh_TW localization for task/window switcher (Alt+Tab) configuration and preview.
- **Important symbols/configuration:** Main/Alternative switcher profiles, filtering/sorting dimensions (desktop/activity/screen/minimization), visualization/delay/screen-target options, shortcut labels.
- **Dependencies:** `layoutpreview.cpp`, `main.cpp`, `main.ui`, `shortcutsettings.cpp`.
- **Integration role:** Localizes both settings UI and preview utility text.
- **Risks:** Header also contains `dot tw>` artifact. Many option labels are tightly similar; translation ambiguity can hurt discoverability.
- **Study notes:** Good reference for switcher terminology consistency with rules/effects/screen-edge modules.

### `sources/desktop/kwin/po/zh_TW/kcm_kwinxwayland.po`
- **Purpose:** zh_TW localization for XWayland security/compatibility controls (keystroke/mouse/control capture policy).
- **Important symbols/configuration:** Four keystroke trust levels, mouse-button listening toggle, pointer/keyboard control policy and allowed-apps list.
- **Dependencies:** `ui/main.qml`; security messaging relies on `kde-kuit-format` explanatory blocks.
- **Integration role:** Presents critical risk communication for legacy X11 app behavior on Wayland.
- **Risks:** Security text is high-stakes; any softening/ambiguity can produce unsafe user choices. Legacy `#~` block shows policy wording changes over time.
- **Study notes:** Key file for analyzing KDE’s security-UX copy strategy.

### `sources/desktop/kwin/po/zh_TW/kcm_virtualkeyboard.po`
- **Purpose:** zh_TW localization for virtual keyboard selection/trigger conditions.
- **Important symbols/configuration:** Provider selection (`None`) and trigger policy (`Never`, touch/tablet/mouse combinations).
- **Dependencies:** `kcmvirtualkeyboard.cpp`, `ui/main.qml`.
- **Integration role:** Small KCM string set controlling input-method accessibility behavior.
- **Risks:** Minimal, but option wording must stay precise to avoid unintended keyboard popup behavior.
- **Study notes:** Compact example of policy-selection localization.

### `sources/desktop/kwin/po/zh_TW/kcmkwincommon.po`
- **Purpose:** Shared zh_TW localization for common KWin KCM internals (effect categories + scripted config errors).
- **Important symbols/configuration:** Effect category headers (`Accessibility`, `Window Management`, etc.), package/metadata error messages (`metadata.json` checks).
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp`.
- **Integration role:** Reused common vocabulary and error text across multiple KWin config modules.
- **Risks:** Category naming consistency impacts cross-module navigation coherence.
- **Study notes:** Useful pivot file for tracing shared strings vs module-specific strings.

### `sources/desktop/kwin/po/zh_TW/kcmkwinscreenedges.po`
- **Purpose:** zh_TW localization for screen-edge/corner trigger actions (mouse + touch), barriers, delays, and snap-related behavior.
- **Important symbols/configuration:** Action catalog (`No Action`, `Overview`, `Grid`, task switcher toggles), activation/reactivation delay, edge/corner barrier controls, desktop switching mode.
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`.
- **Integration role:** Human-readable mapping from edge gestures/hot-corners to KWin actions.
- **Risks:** Tooltip typo in zh translation (“crossing at screen corners” rendered as crossing to another *window*). Could mislead multi-screen barrier behavior.
- **Study notes:** Strong overlap with tabbox/virtual desktop terminology; consistency checks are valuable.

### `sources/desktop/kwin/po/zh_TW/kcmkwm.po`
- **Purpose:** zh_TW localization for broad window behavior KCM: focus, titlebar/window actions, movement/snap, advanced placement, and picture-in-picture.
- **Important symbols/configuration:** Extensive action enums (activate/raise/lower/move/resize), focus policies, focus-stealing levels, snap zones (`px`), activation delays (`ms`), modifier key choices (Meta/Alt), PIP corner/margin.
- **Dependencies:** Multiple UI forms (`actions.ui`, `focus.ui`, `mouse.ui`, `moving.ui`, `advanced.ui`, `pip.ui`) plus `main.cpp`, `windows.cpp`.
- **Integration role:** Central user-facing policy surface for KWin interaction model; shared terminology source for other KCMs.
- **Risks:** Very high semantic density; mistranslation of near-synonymous action labels can materially change user behavior. Contains translator notes and historical churn (`#~`) indicating ongoing semantics refinement.
- **Study notes:** Primary file to study if modeling KWin input/focus/placement behavior from localization artifacts.


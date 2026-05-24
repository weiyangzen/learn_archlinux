# Research: sources/desktop/kwin/po/km/kcm_kwin_virtualdesktops.po

Source group: `group-011064-e9492a4b0409`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/km/kcm_kwin_scripts.po`
- **Purpose:** Khmer localization for the KWin Scripts KCM (import/uninstall/manage script UI).
- **Important symbols/config:** `msgctxt` and `%1` placeholders for install/uninstall status; file filter string `KWin Script (*.kwinscript)`; `Plural-Forms: nplurals=1; plural=0`.
- **Dependencies:** KDE i18n pipeline (`kde-format`), source strings from `module.cpp` and `ui/main.qml`.
- **Integration role:** Supplies runtime UI text for script management actions like “Install from File…”, “Get New…”, “Delete…”.
- **Risks:** Many entries are empty or `fuzzy`; PO revision is very old (2012) versus recent POT (2025), so Khmer UX is likely partially untranslated or outdated.
- **Study notes:** Obsolete `#~` entries show prior UI wording and can help migration checks, but do not affect active runtime strings.

## `sources/desktop/kwin/po/km/kcm_kwin_virtualdesktops.po`
- **Purpose:** Khmer translations for Virtual Desktops settings (layout, naming, switching behavior).
- **Important symbols/config:** Pluralized desktop label (`Desktop %1`), compositor error messages, toggles for wrap-around navigation, per-screen switching, animation/OSD timing.
- **Dependencies:** Strings tied to `desktopsmodel.cpp` and `ui/main.qml`; relies on compositor-facing code paths surfaced in error text.
- **Integration role:** Localizes core virtual-desktop configuration and conflict-warning flows (“changed outside this settings application”).
- **Risks:** Large untranslated surface; old PO revision (2010) vs POT (2026-04); fuzzy entries may degrade clarity in critical warnings/options.
- **Study notes:** Presence of both “Virtual desktop” and “Virtual desktops” contexts suggests singular/plural UI surfaces that should be translation-reviewed together.

## `sources/desktop/kwin/po/km/kcm_kwindecoration.po`
- **Purpose:** Khmer localization for window decoration KCM and related CLI helper text.
- **Important symbols/config:** Button-role strings (`Window menu`, `Minimize`, `Hide from screenshots...`), border-size labels from `utils.cpp`, titlebar configuration tooltips, and `kwin-applywindowdecoration.cpp` operational messages.
- **Dependencies:** QML UI files (`Buttons.qml`, `ConfigureTitlebar.qml`, `Themes.qml`, `main.qml`) plus C++ backend and CLI helper.
- **Integration role:** Covers both GUI settings and command-line feedback for applying decoration themes.
- **Risks:** Mixed old/new terminology; one message says “Successfully applied the pointer theme” in a window-decoration tool path (possible source-string inconsistency worth upstream verification).
- **Study notes:** Extensive obsolete block documents historical naming (“Get New Window Decorations…”, legacy border labels), useful for regression comparison.

## `sources/desktop/kwin/po/km/kcm_kwinrules.po`
- **Purpose:** Khmer translation set for KWin Window Rules editor (matching criteria + per-property enforcement policies).
- **Important symbols/config:** Core rule modes (`Apply initially`, `Apply now`, `Remember`, `Force`, `Force temporarily`, `Do not affect`), matching fields (class/role/title/type/machine/tag), and many tooltip explanations with `%1`, coordinates, percentages, plural forms.
- **Dependencies:** `kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`, QML editor/list/import-export UI; KDE KUIT markup (`kde-kuit-format`) used heavily.
- **Integration role:** Localizes a high-complexity configuration surface where wording directly affects rule correctness.
- **Risks:** High risk of misconfiguration from missing/fuzzy translations in nuanced tooltips; old PO revision (2012) vs active POT (2026-05) increases drift risk.
- **Study notes:** This file is semantically dense; prioritize review of policy/tooltips and “window class unavailable” diagnostics before cosmetic strings.

## `sources/desktop/kwin/po/km/kcm_kwintabbox.po`
- **Purpose:** Khmer localization for task/window switcher (Alt+Tab) settings and layout preview.
- **Important symbols/config:** Switching modes (`Recently used`, `Stacking order`), filters (desktop/activity/screen/minimization), visualization delay/show-screen options, shortcut action names.
- **Dependencies:** `main.ui`, `layoutpreview.cpp`, `shortcutsettings.cpp`; QML path preview arg text indicates integration with switcher theme files.
- **Integration role:** Provides text for both switcher behavior configuration and preview tooling.
- **Risks:** Untranslated modern strings (e.g., “Get New Task Switcher Styles…”, delay/show-screen controls) reduce discoverability of newer features.
- **Study notes:** “Peek at Desktop” replacement indicates terminology evolution from older “Show Desktop”; consistency across other KWin modules should be checked.

## `sources/desktop/kwin/po/km/kcmkwinscreenedges.po`
- **Purpose:** Khmer translations for screen-edge/corner and touch-edge trigger actions.
- **Important symbols/config:** Action catalog (`No Action`, `Peek at Desktop`, `Overview`, `Grid`, window switching toggles), timing controls (`Activation delay`, `Reactivation delay`), barrier settings (`Corner barrier`, `Edge barrier`, `px/ms/%`).
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`; both mouse-pointer and touch-swipe pathways.
- **Integration role:** Localizes behavior-critical UI for hot corners/edges and multi-screen pointer barriers.
- **Risks:** Several new strings are untranslated; ambiguous behavior text in barriers/tiling thresholds can cause user confusion if not localized.
- **Study notes:** Includes legacy removed effects (cube/cylinder/sphere) in obsolete entries, useful for historical feature tracking.

## `sources/desktop/kwin/po/km/kcmkwm.po`
- **Purpose:** Khmer localization for general KWin window behavior module (focus, titlebar/window actions, movement snapping, advanced placement, PiP options).
- **Important symbols/config:** Large action matrices for click/middle/right/wheel across active/inactive/titlebar/frame; focus policies and focus-stealing levels; placement policies; snap-zone sizes; PiP corner+margin.
- **Dependencies:** Multiple UI forms (`actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`) and explanatory text in `windows.cpp`.
- **Integration role:** Central localization for many foundational window-management preferences.
- **Risks:** Very high translation-maintenance risk: old PO revision (2012) with many fuzzy/empty entries against 2026 POT; incorrect or stale wording here can directly alter user mental model of focus and click behavior.
- **Study notes:** Contains both legacy and modern policy descriptions; review should prioritize safety-critical focus behavior warnings and action labels that differ by subtle verbs (`activate`, `raise`, `pass click`).


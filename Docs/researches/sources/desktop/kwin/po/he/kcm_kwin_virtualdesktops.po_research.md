# Research: sources/desktop/kwin/po/he/kcm_kwin_virtualdesktops.po

Source group: `group-011024-cb01a7d3a320`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/he/kcm_animations.po`
- **Purpose:** Hebrew localization for the KWin Animations KCM UI (global animation speed and per-effect animation selectors).
- **Important symbols/config:** `Plural-Forms` for Hebrew (`nplurals=4`), contexts like `@item:inlistbox`, `@info:tooltip`, and key labels for animation categories (`Window open/close`, `Virtual desktop switching`, etc.).
- **Dependencies:** Tied to `ui/main.qml` and `ui/AnimationComboBox.qml` string IDs; uses KDE i18n/kuit markup (`<interface>`).
- **Integration role:** Supplies runtime strings for the settings module that controls desktop animation speed/effects.
- **Risks:** GTK behavior caveat is embedded in tooltip text; mistranslation here could mislead users about what settings apply. No obvious fuzzy active entries.
- **Study notes:** This file is mostly current and focused; good baseline for terminology consistency in animation-related modules.

## FILE: `sources/desktop/kwin/po/he/kcm_kwin_effects.po`
- **Purpose:** Hebrew translations for the KWin Effects KCM (effect list, filtering, metadata display, “Get New” flow).
- **Important symbols/config:** Strings for `ui/Effect.qml` and `ui/main.qml`, including effect metadata (`Author`, `License`) and unsupported-effect filtering.
- **Dependencies:** Depends on QML UI files and KDE translation contexts; effect discovery/download UX implied by “Get New…”.
- **Integration role:** Localizes the central desktop effects management panel.
- **Risks:** `PO-Revision-Date` (2023) is older than `POT-Creation-Date` (2025), so untranslated/new strings may exist elsewhere; several obsolete (`#~`) entries indicate UI evolution and potential terminology drift.
- **Study notes:** Check for update lag versus newer KWin effect options and ensure phrasing consistency with `kcmkwincommon.po` category names.

## FILE: `sources/desktop/kwin/po/he/kcm_kwin_scripts.po`
- **Purpose:** Hebrew localization for KWin Scripts KCM, including import/install/delete flows.
- **Important symbols/config:** User-facing install/import error/success messages from `module.cpp`; file filter `*.kwinscript`; “Get New…” and deletion tooltip in QML.
- **Dependencies:** C++ backend (`module.cpp`) + QML frontend (`ui/main.qml`), KDE i18n contexts.
- **Integration role:** Provides localized script lifecycle management UX (local file install + store-based retrieval).
- **Risks:** Import failure text includes `%1` backend error passthrough; translation must preserve placeholder semantics and line breaks.
- **Study notes:** Good file for tracing script package install path and uninstall error handling messaging.

## FILE: `sources/desktop/kwin/po/he/kcm_kwin_virtualdesktops.po`
- **Purpose:** Hebrew localization for Virtual Desktops KCM (layout, naming, switching behavior, animation/OSD options).
- **Important symbols/config:** Pluralized “Desktop %1” entries; warnings about external changes; toggles for wrap-around navigation, per-screen switching, animation duration (`%1 ms`), OSD, layout indicators.
- **Dependencies:** `desktopsmodel.cpp` and `ui/main.qml`; compositor communication error strings.
- **Integration role:** Bridges model/backend state (compositor sync) to settings UI text.
- **Risks:** Contains many obsolete historical strings, so terminology has shifted over time; this can cause inconsistent wording across legacy docs/screenshots.
- **Study notes:** Useful for identifying current vs deprecated virtual desktop features and how KWin communicates compositor sync failures.

## FILE: `sources/desktop/kwin/po/he/kcm_kwindecoration.po`
- **Purpose:** Hebrew localization for window decoration KCM (themes, border size, titlebar buttons, and apply-theme CLI helper text).
- **Important symbols/config:** Button model labels (`Close`, `Minimize`, `Hide from screenshots...`), border-size names (`Tiny`→`Oversized`), and CLI/apply messages in `kwin-applywindowdecoration.cpp`.
- **Dependencies:** QML (`ui/*.qml`), helper C++ tools, declarative plugin model strings.
- **Integration role:** Localizes both interactive settings UI and command-line theme application feedback.
- **Risks:** One visible semantic inconsistency: success message says “pointer theme” while file context is window decoration; likely source-text issue, but localization consumers may see confusing output.
- **Study notes:** High-value file for cross-surface consistency checks (GUI labels vs CLI diagnostics).

## FILE: `sources/desktop/kwin/po/he/kcm_kwinrules.po`
- **Purpose:** Hebrew localization for the Window Rules KCM, covering matching criteria, rule actions, import/export, and detailed tooltips.
- **Important symbols/config:** Large option taxonomy from `optionsmodel.cpp` and `rulesmodel.cpp` (match modes, apply modes, placement/layer/focus/opacity/screen/activity/desktops, etc.); extensive `%1` placeholders and kuit markup.
- **Dependencies:** Heavy coupling to C++ models and QML editors (`RulesEditor.qml`, `ValueEditor.qml`, main import/export UI).
- **Integration role:** Provides the textual contract for advanced per-window policy automation in KWin.
- **Risks:** High complexity and many nuanced tooltips increase mistranslation risk; one string appears semantically inverted in Hebrew for “Remember” description, so behavior text should be validated against source intent.
- **Study notes:** Best candidate for focused QA with rule-behavior tests because text directly instructs power-user configuration decisions.

## FILE: `sources/desktop/kwin/po/he/kcm_kwintabbox.po`
- **Purpose:** Hebrew localization for task/window switcher (Alt+Tab) configuration and layout preview tooling.
- **Important symbols/config:** Switching modes (`Recently used`, `Stacking order`), filters (desktop/activity/screen/minimization), visualization/effect options, delay/screen selection, and shortcut labels.
- **Dependencies:** `main.ui`, `layoutpreview.cpp`, `shortcutsettings.cpp`; integrates with effect system and shortcut infrastructure.
- **Integration role:** Localizes both UX settings and demo/preview naming used by switcher style previews.
- **Risks:** Dense settings matrix can create ambiguity if terms for current/all/other scopes are inconsistent across checkboxes/radios.
- **Study notes:** Compare terminology with `kcm_kwin_virtualdesktops.po` and `kcmkwm.po` to keep desktop/screen/focus vocabulary aligned.

## FILE: `sources/desktop/kwin/po/he/kcm_kwinxwayland.po`
- **Purpose:** Hebrew localization for XWayland security/compatibility controls (keystroke listening, mouse-button listening, pointer/keyboard control permissions).
- **Important symbols/config:** Security-tiered options from “Prohibited” to “Always allowed,” plus explicit risk warnings and allowed-apps management dialog text.
- **Dependencies:** `ui/main.qml`, KDE kuit markup, and permission management UI (“See Allowed Applications…”).
- **Integration role:** Communicates high-impact security posture to users in Wayland sessions running legacy X11 apps.
- **Risks:** Security warning clarity is critical; ambiguous wording can cause unsafe configuration choices. `PO-Revision-Date` slightly predates `POT-Creation-Date`, so check for freshness.
- **Study notes:** Treat as security-sensitive localization; verify that threat implications remain explicit and unsoftened.

## FILE: `sources/desktop/kwin/po/he/kcm_virtualkeyboard.po`
- **Purpose:** Hebrew localization for virtual keyboard selection and trigger policy.
- **Important symbols/config:** “None” engine option plus policy selector (`Never`, `With Touch and Tablet`, `With Touch, Tablet, and Mouse`).
- **Dependencies:** `kcmvirtualkeyboard.cpp` and `ui/main.qml`.
- **Integration role:** User-facing text for input-method visibility behavior.
- **Risks:** Small file but behavior labels are policy-critical; mistranslation can change perceived auto-show conditions.
- **Study notes:** Compact module, good for quick regression checks when input policy options change.

## FILE: `sources/desktop/kwin/po/he/kcmkwincommon.po`
- **Purpose:** Shared/common Hebrew strings used by multiple KWin KCMs, especially effect categorization and scripted-config errors.
- **Important symbols/config:** Effect category headers (`Accessibility`, `Appearance`, etc.), generic scripted config errors (`metadata.json` missing/invalid), team attribution.
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp`.
- **Integration role:** Central vocabulary source reused across other effect-related modules.
- **Risks:** Shared file amplifies impact of terminology drift; category naming inconsistencies can propagate across multiple UIs.
- **Study notes:** Use as canonical glossary reference when reviewing `kcm_animations.po` and `kcm_kwin_effects.po`.

## FILE: `sources/desktop/kwin/po/he/kcmkwinscreenedges.po`
- **Purpose:** Hebrew localization for screen edges/corners and touch-edge actions configuration.
- **Important symbols/config:** Action list (`No Action`, `Overview`, `Grid`, window switching toggles), edge-trigger timing (`Activation delay`, `Reactivation delay`), edge/corner barrier settings (`px`, `%`), and desktop switching modes.
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`.
- **Integration role:** Localizes pointer and touch gesture triggers for KWin edge mechanics in single/multi-screen setups.
- **Risks:** Technical descriptions for barrier behavior are subtle; translation errors can make multi-monitor ergonomics settings hard to understand.
- **Study notes:** Cross-check terms with `kcmkwm.po` movement/snap language to avoid conflicting mental models.

## FILE: `sources/desktop/kwin/po/he/kcmkwm.po`
- **Purpose:** Hebrew localization for core window behavior KCM (focus policy, titlebar/window mouse actions, movement/snap, advanced placement, PiP behavior).
- **Important symbols/config:** Extensive UI labels from multiple `.ui` files (`focus.ui`, `actions.ui`, `mouse.ui`, `moving.ui`, `advanced.ui`, `pip.ui`) and explanatory policy descriptions in `windows.cpp`.
- **Dependencies:** Large Qt Widgets UI surface + backend policy descriptors; overlaps conceptually with rules/tabbox/screen-edges modules.
- **Integration role:** Primary localization layer for global KWin interaction model and default window-management ergonomics.
- **Risks:** Very high string volume and many similar action verbs increase inconsistency risk; numerous obsolete entries indicate long-term UI churn; mistranslating focus policy warnings can cause usability regressions.
- **Study notes:** Key file for end-user behavioral comprehension; prioritize glossary normalization for focus/raise/activate/lower/snap terminology across all KWin KCM PO files.


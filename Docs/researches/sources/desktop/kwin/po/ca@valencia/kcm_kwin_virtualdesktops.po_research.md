# Research: sources/desktop/kwin/po/ca@valencia/kcm_kwin_virtualdesktops.po

Source group: `group-010974-da991c0a2f4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/ca@valencia/kcm_animations.po`
- **Purpose:** Catalan (Valencian) localization for the KWin Animations KCM UI (global animation speed, per-effect animation selectors).
- **Important symbols/config:** `msgctxt` disambiguation (`@item:inlistbox`, `Animation speed`), KUIT markup (`<interface>`), placeholder `%1:` labels; `Plural-Forms: nplurals=2`.
- **Dependencies:** Strings map to `ui/main.qml` and `ui/AnimationComboBox.qml`; relies on KDE i18n runtime and KCM QML bindings.
- **Integration role:** Provides localized labels/tooltips for animation controls and “Configure…” actions in System Settings.
- **Risks:** POT date (2026-04-23) is newer than PO revision (2025-04-25), suggesting untranslated/new source strings may exist; KUIT tag integrity must be preserved.
- **Study notes:** GTK limitation tooltip is behavior-critical text; check consistency of “Instant/Slow” semantics across related modules.

## `sources/desktop/kwin/po/ca@valencia/kcm_kwin_effects.po`
- **Purpose:** Localization for KWin Effects management KCM (effect metadata, filter UI, “Get New…” flow).
- **Important symbols/config:** `%1/%2` placeholders in author/license block, `@action:button` context for store/install action labels.
- **Dependencies:** `ui/Effect.qml`, `ui/main.qml`; integration with KNewStuff-style “Get New…” pipeline.
- **Integration role:** Supplies localized controls for browsing/filtering desktop effects and opening per-effect configuration.
- **Risks:** PO revision (2023-06-06) far behind POT (2025-11-17), high chance of missing or fuzzy strings.
- **Study notes:** “Exclude unsupported effects” indicates backend capability filtering; ensure localized wording stays compatibility-focused.

## `sources/desktop/kwin/po/ca@valencia/kcm_kwin_scripts.po`
- **Purpose:** Localization for KWin Scripts KCM, including import/uninstall feedback and script marketplace actions.
- **Important symbols/config:** Error/success messages with `%1`; file filter string `KWin Script (*.kwinscript)`.
- **Dependencies:** `module.cpp` install/uninstall paths and `ui/main.qml` actions (`Install from File…`, `Get New…`, delete tooltip).
- **Integration role:** User-facing text for script lifecycle operations (import, list, remove) in KCM.
- **Risks:** Revision (2024-09-26) older than POT (2025-11-17); install/uninstall error clarity is critical for supportability.
- **Study notes:** Placeholder preservation is important because backend-supplied errors are interpolated directly.

## `sources/desktop/kwin/po/ca@valencia/kcm_kwin_virtualdesktops.po`
- **Purpose:** Localization for virtual desktop configuration KCM (rows/layout, add/remove/rename, switching visuals).
- **Important symbols/config:** Pluralized desktop naming (`Desktop %1`), conflict warning when external changes occur, `%1 ms` timing label.
- **Dependencies:** `desktopsmodel.cpp` compositor communication and `ui/main.qml` controls.
- **Integration role:** Bridges compositor state/errors to end users in localized form.
- **Risks:** Contains high-impact warnings about overwrite behavior; mistranslation can cause destructive settings overwrite.
- **Study notes:** Strong coupling to compositor error flows (“connecting/saving/requesting”); verify terminology consistency with other compositor-related catalogs.

## `sources/desktop/kwin/po/ca@valencia/kcm_kwindecoration.po`
- **Purpose:** Localization for window decoration KCM and helper CLI (`kwin-applywindowdecoration`), including titlebar button editor.
- **Important symbols/config:** Many action labels (button model entries), CLI diagnostics with `%1/%2`, border size names, contextual tooltips.
- **Dependencies:** C++ (`buttonsmodel.cpp`, `kcm.cpp`, `utils.cpp`, CLI tool) and QML (`Buttons.qml`, `ConfigureTitlebar.qml`, `Themes.qml`).
- **Integration role:** Covers both GUI customization and command-line theme application feedback.
- **Risks:** String “Successfully applied the pointer theme %1…” appears in window-decoration tool context, likely source-text inconsistency; can confuse users.
- **Study notes:** “Hide from screenshots…” appears here and in rules/window menu—cross-module term consistency is important.

## `sources/desktop/kwin/po/ca@valencia/kcm_kwinrules.po`
- **Purpose:** Localization for KWin Window Rules KCM (rule matching, property enforcement modes, import/export editor UX).
- **Important symbols/config:** Core rule mode vocabulary (`Apply initially`, `Remember`, `Force`, etc.), extensive tooltips with KUIT (`<nl/>`, `<interface>`, `<shortcut>`), many `%1` placeholders and plurals.
- **Dependencies:** `kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`, and QML editors (`RulesEditor.qml`, `ValueEditor.qml`).
- **Integration role:** Primary user-facing layer for advanced per-window policy automation in KWin.
- **Risks:** High semantic density; mistranslating enforcement modes can change user understanding of runtime behavior. Tooltips are long and easy to desync from logic.
- **Study notes:** This catalog mirrors rule schema concepts also present in `kwin.po` (`rulesettings.kcfg`); compare terminology during audits.

## `sources/desktop/kwin/po/ca@valencia/kcm_kwintabbox.po`
- **Purpose:** Localization for task switcher (Alt+Tab/tabbox) configuration and preview tooling.
- **Important symbols/config:** Distinguishes “Main/Alternative” switchers, filtering/sorting labels, shortcuts section, delay and screen-target options.
- **Dependencies:** `layoutpreview.cpp`, `main.cpp`, `main.ui`, `shortcutsettings.cpp`.
- **Integration role:** Controls behavior and visualization of window switching workflows.
- **Risks:** Focus-policy warning text is behavior-critical; if softened/unclear, users may misdiagnose switcher limitations.
- **Study notes:** Includes translatable app names for preview mockups (Dolphin/Konqueror/KMail), indicating UI demo content is localized too.

## `sources/desktop/kwin/po/ca@valencia/kcm_kwinxwayland.po`
- **Purpose:** Localization for Legacy X11-on-Wayland security/compatibility policy KCM.
- **Important symbols/config:** Security-tier option strings (“Prohibited” → “Always allowed”), explicit risk warnings, allowed-apps management labels, `%1` app-name tooltip.
- **Dependencies:** `ui/main.qml`; runtime ties to XWayland input permission model.
- **Integration role:** Communicates trust model and permissions for keystroke/mouse listening and input control.
- **Risks:** Security messaging must be precise; ambiguous translation can lead to unsafe configuration choices.
- **Study notes:** This file is policy-heavy and should be reviewed with threat-model language consistency rather than literal-only translation.

## `sources/desktop/kwin/po/ca@valencia/kcm_virtualkeyboard.po`
- **Purpose:** Localization for virtual keyboard KCM (provider selection and auto-show policy).
- **Important symbols/config:** “None” provider, explicit disable text, mode options (`Never`, touch/tablet/mouse combinations).
- **Dependencies:** `kcmvirtualkeyboard.cpp` and `ui/main.qml`.
- **Integration role:** Exposes input method visibility policy in System Settings.
- **Risks:** Small catalog but high UX impact for touch users; wrong mode labels can make on-screen keyboard seem broken.
- **Study notes:** Check consistency of “None/Sense” with other KCMs to avoid mixed terminology in settings pages.

## `sources/desktop/kwin/po/ca@valencia/kcmkwincommon.po`
- **Purpose:** Shared localization for common KWin KCM components, especially effects metadata loading and category naming.
- **Important symbols/config:** Effect category headers, package metadata error messages (`metadata.json`, missing files, widget load failures).
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp`; used by multiple effect-related KCMs.
- **Integration role:** Central string base reused across KWin settings modules.
- **Risks:** Shared catalog errors propagate broadly; package-load error wording affects debugging for many KCMs.
- **Study notes:** Good anchor file for harmonizing effect category terminology across all related translation catalogs.

## `sources/desktop/kwin/po/ca@valencia/kcmkwinscreenedges.po`
- **Purpose:** Localization for screen-edge and touch-edge action KCM (hot corners/edges, barriers, delays, desktop switching).
- **Important symbols/config:** Action list (“No Action”, “Overview”, “Grid”, Present Windows variants), timing/size units (`ms`, `px`, `%`), barrier tooltips.
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`.
- **Integration role:** User configuration surface for pointer/touch-triggered workspace actions.
- **Risks:** Parameter labels (activation vs reactivation delay, edge vs corner barrier) are easy to confuse and can cause misconfiguration.
- **Study notes:** Shares action vocabulary with overview/windowview modules; maintain exact label parity.

## `sources/desktop/kwin/po/ca@valencia/kcmkwm.po`
- **Purpose:** Large localization catalog for classic KWin window behavior KCM (focus, mouse/titlebar actions, moving/snap, advanced placement, PiP).
- **Important symbols/config:** Extensive action matrices (active/inactive/titlebar/frame clicks), focus policies, focus stealing levels, snap zone settings, `kcfg_*`-mapped option labels.
- **Dependencies:** UI forms `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`, plus `main.cpp` tab names and `windows.cpp` explanatory text.
- **Integration role:** Core behavior policy editor for how windows activate, raise, move, snap, and respond to input.
- **Risks:** Very high semantic load; mistranslating policy descriptions can invert user expectations. Contains long HTML help blocks that are fragile.
- **Study notes:** Cross-check terminology with `kcm_kwinrules.po` (focus stealing, placement, opacity) to avoid conflicting concepts between global and per-window settings.

## `sources/desktop/kwin/po/ca@valencia/kwin.po`
- **Purpose:** Primary KWin runtime catalog covering compositor/backend messages, debug console, plugins/effects, window actions, CLI/help text, and rule schema labels.
- **Important symbols/config:** Massive surface area: input event taxonomy, plugin action names, command-line option help, rulebook/rulesettings labels, user actions, session/logout dialogs, `%1/%2` placeholders, KUIT/HTML fragments.
- **Dependencies:** Broadly tied to KWin core (`main*`, `workspace`, `useractions`, `virtualdesktops`, `wayland/*`, `xwayland/*`), plugins (`overview`, `windowview`, `zoom`, `screencast`, etc.), and UI forms.
- **Integration role:** Central localization backbone for both operational behavior and diagnostics across KWin.
- **Risks:** Highest-risk catalog for regressions due to breadth; placeholder/tag breakage or inconsistent key terms can affect usability, diagnostics, and security prompts. POT (2026-05-22) is newer than PO revision (2026-05-20), so drift is possible.
- **Study notes:** Treat as canonical terminology source when reviewing smaller KWin catalogs; prioritize auditing security prompts, rule terminology, and debug/error paths first.


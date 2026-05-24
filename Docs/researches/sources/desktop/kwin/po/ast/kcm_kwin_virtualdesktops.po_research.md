# Research: sources/desktop/kwin/po/ast/kcm_kwin_virtualdesktops.po

Source group: `group-010951-bc017ab3b953`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/ast/kcm_kwin_effects.po`
- **Purpose:** Asturian localization for the KWin Effects KCM UI (effect list, configure actions, filtering).
- **Important symbols/config:** PO header (`Language: ast`, plural rule `nplurals=2`), QML anchors (`ui/Effect.qml`, `ui/main.qml`), button labels like `Get New…`, `Configure Filter`, unsupported-effect toggle.
- **Dependencies:** KDE i18n pipeline (`kde-format`), KCM QML files, KNewStuff flow (`Get New…`).
- **Integration role:** Supplies runtime strings for the effects settings module; missing translations fall back to source language.
- **Risks:** Several empty `msgstr` entries indicate incomplete translation coverage; user-visible mixed-language UI likely.
- **Study notes:** Small, UI-only catalog; good starter file for checking translation freshness against `POT-Creation-Date: 2025-11-17`.

## `sources/desktop/kwin/po/ast/kcm_kwin_scripts.po`
- **Purpose:** Asturian strings for managing KWin scripts (import/install/delete, error/success feedback).
- **Important symbols/config:** `module.cpp` messages for import/uninstall paths; file filter string `KWin Script (*.kwinscript)`; fuzzy marker on filter entry.
- **Dependencies:** KCM backend import service, file dialogs, QML actions (`Install from File…`, `Get New…`).
- **Integration role:** Bridges backend script-management outcomes to user-facing localized notifications.
- **Risks:** Empty translations on critical error/success messages reduce usability; fuzzy entry may lag source wording.
- **Study notes:** Backend-heavy compared to other PO KCM files; prioritize correctness of multiline error strings.

## `sources/desktop/kwin/po/ast/kcm_kwin_virtualdesktops.po`
- **Purpose:** Localization for Virtual Desktops KCM (layout, naming, compositor sync errors, animation/OSD options).
- **Important symbols/config:** Pluralized desktop naming (`Desktop %1`), warnings about external changes, row/option labels, compositor error messages.
- **Dependencies:** `desktopsmodel.cpp` (compositor communication), QML settings UI.
- **Integration role:** Localizes both control plane (settings) and failure paths when syncing desktop config to compositor.
- **Risks:** Many untranslated entries including conflict warnings and compositor errors; high impact on troubleshooting.
- **Study notes:** Contains concurrency/conflict messaging (“changed outside this settings application”), important for multi-tool desktop management behavior.

## `sources/desktop/kwin/po/ast/kcm_kwindecoration.po`
- **Purpose:** Asturian localization for window decoration KCM and `kwin-applywindowdecoration` CLI helper messages.
- **Important symbols/config:** Titlebar button taxonomy (`Minimize`, `Keep above`, screenshot-hiding button), border-size labels, theme resolution/apply diagnostics.
- **Dependencies:** QML config UIs, decoration/theme metadata, Aurorae theme resolution, CLI argument parsing.
- **Integration role:** Covers both GUI configuration and command-line theme application feedback in current session.
- **Risks:** Untranslated warnings/errors in CLI paths reduce operability; one suspicious string says “pointer theme” in decoration tool context (possible upstream wording mismatch).
- **Study notes:** Good file for cross-checking consistency between KCM labels and runtime action names in window menus.

## `sources/desktop/kwin/po/ast/kcm_kwinrules.po`
- **Purpose:** Large localization catalog for per-window/application rules editor (matching criteria, rule actions, import/export UX).
- **Important symbols/config:** Rule modes (`Apply initially`, `Remember`, `Force temporarily`, etc.), match types (`Exact`, `Regex`), extensive tooltips, property groups (“Size & Position”, “Appearance & Fixes”).
- **Dependencies:** `rulesmodel.cpp`, `optionsmodel.cpp`, QML editor components, `.kwinrule` import/export flow.
- **Integration role:** Critical UI text for constructing and understanding KWin rule semantics; also maps to rulebook config structures used by core KWin.
- **Risks:** High untranslated surface area in complex explanatory text can lead to misconfigured rules; plural entries unresolved.
- **Study notes:** Most semantically dense KCM PO in this group; key for understanding KWin policy vocabulary and user mental model.

## `sources/desktop/kwin/po/ast/kcm_kwintabbox.po`
- **Purpose:** Localization for task switcher (Alt+Tab/tabbox) configuration and preview tooling.
- **Important symbols/config:** Switching modes, filtering axes (desktop/activity/screen/minimization), shortcut labels, visualization delay/screen targeting.
- **Dependencies:** Qt `.ui` forms, `layoutpreview.cpp`, `shortcutsettings.cpp`, KNewStuff task-switcher style download.
- **Integration role:** Provides labels for both “Main” and “Alternative” switcher profiles and shortcut families.
- **Risks:** Fuzzy mistranslation visible (`Active screen` mapped from unrelated previous translation) indicates quality regression.
- **Study notes:** Useful source for mapping user-facing switcher options to shortcut action names in core KWin.

## `sources/desktop/kwin/po/ast/kcm_kwinxwayland.po`
- **Purpose:** Security/compatibility settings localization for legacy X11 app behavior under XWayland.
- **Important symbols/config:** Graded permission text for keystroke listening, mouse-button listening, pointer/keyboard control, “allowed apps” management.
- **Dependencies:** XWayland policy UI (`ui/main.qml`), permission prompts/integration with runtime access control.
- **Integration role:** Communicates security tradeoffs for legacy app capabilities in Wayland sessions.
- **Risks:** Some high-risk warning text translated, but most options untranslated; users may misunderstand severe security implications.
- **Study notes:** Security-critical copy; must preserve nuance (especially “identities can’t be verified” caveat).

## `sources/desktop/kwin/po/ast/kcm_virtualkeyboard.po`
- **Purpose:** Localization for virtual keyboard KCM (provider selection + show policy).
- **Important symbols/config:** Option set `Never`, `With Touch and Tablet`, `With Touch, Tablet, and Mouse`; backend “None / Do not use any virtual keyboard”.
- **Dependencies:** KCM backend (`kcmvirtualkeyboard.cpp`) and QML selector.
- **Integration role:** Minimal but essential strings for input-method behavior in Wayland sessions.
- **Risks:** Nearly all entries untranslated; onboarding and accessibility for touch users degraded.
- **Study notes:** Small file with high user impact on convertible/tablet devices.

## `sources/desktop/kwin/po/ast/kcmkwincommon.po`
- **Purpose:** Shared/common KWin KCM localization fragments (effect categories, generic scripted-config errors).
- **Important symbols/config:** Effect category headers (`Accessibility`, `Window Management`, etc.), package metadata/file existence error messages.
- **Dependencies:** `effectsmodel.cpp`, scripted package loader (`genericscriptedconfig.cpp`).
- **Integration role:** Cross-module text reused by multiple KCMs; foundational vocabulary and shared error reporting.
- **Risks:** Untranslated loader errors reduce diagnosability when scripted effects/config widgets fail.
- **Study notes:** Good “base lexicon” file for keeping category naming consistent across KWin settings modules.

## `sources/desktop/kwin/po/ast/kcmkwinscreenedges.po`
- **Purpose:** Localization for screen edge/corner and touch-edge gesture actions plus timing/barrier behavior.
- **Important symbols/config:** Action catalog (`Peek at Desktop`, `Overview`, `Grid`, task switching toggles), activation delay/cooldown, corner/edge barrier settings, tiling triggers.
- **Dependencies:** `main.cpp`, `touch.cpp`, Qt UI forms (`main.ui`, `touch.ui`), edge-action infrastructure.
- **Integration role:** Defines user-visible action mapping for pointer and touch edge triggers in KWin behavior settings.
- **Risks:** Many untranslated UI controls, including latency/barrier descriptions, can cause misconfiguration in multiscreen setups.
- **Study notes:** Captures both desktop effects entry points and low-level pointer-crossing ergonomics.

## `sources/desktop/kwin/po/ast/kcmkwm.po`
- **Purpose:** Localization for classic Window Behavior KCM tabs: focus, titlebar/window actions, movement, advanced, picture-in-picture.
- **Important symbols/config:** Massive action matrices for click/middle/right/wheel across active/inactive/titlebar/frame contexts; focus policy and stealing prevention levels; snap zones and PiP margins.
- **Dependencies:** Multiple Qt UI forms (`actions.ui`, `focus.ui`, `mouse.ui`, `moving.ui`, `advanced.ui`, `pip.ui`), `windows.cpp` policy descriptions.
- **Integration role:** Primary text layer for nuanced window-management behavior customization.
- **Risks:** Very large untranslated surface; misunderstood action mappings could radically alter interaction behavior.
- **Study notes:** Semantics overlap with `kcm_kwinrules.po`; valuable for comparing global defaults vs per-window overrides.

## `sources/desktop/kwin/po/ast/kwin.po`
- **Purpose:** Main Asturian translation domain for KWin core, plugins, debug tooling, actions, CLI options, and runtime diagnostics.
- **Important symbols/config:** Core subsystems represented: compositor resets, ICC profile validation errors, debug console event taxonomy, helper dialogs (not responding/kill), Wayland/XWayland startup flags, plugin action names, window actions, rules KConfig labels.
- **Dependencies:** Broadly all KWin runtime components (`backends`, `core`, `plugins`, `tabbox`, `wayland`, helpers, UI forms).
- **Integration role:** Central localization backbone for both end-user UX and developer/admin diagnostics.
- **Risks:** Extremely high untranslated count in critical diagnostics and action labels; also visible metadata anomaly (`Language-Team: Assamese` while `Language: ast`) suggests header quality issue.
- **Study notes:** Best single file for architecture-level source research because string origins expose major module boundaries and feature surface.


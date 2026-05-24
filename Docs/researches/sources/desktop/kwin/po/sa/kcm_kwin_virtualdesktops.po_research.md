# Research: sources/desktop/kwin/po/sa/kcm_kwin_virtualdesktops.po

Source group: `group-011147-0e33484f05a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/po/sa/kcm_kwin_effects.po`
- **Purpose:** Sanskrit localization for the KWin Effects KCM UI (`ui/Effect.qml`, `ui/main.qml`).
- **Important symbols/config:** Metadata header (`Language: sa`, `Plural-Forms: nplurals=2; plural=(n>2);`), effect metadata strings (`Author: %1`, `License: %2`), filtering actions, “Get New…”.
- **Dependencies/integration role:** Consumed by KDE i18n/Gettext at runtime for the effects settings module.
- **Risks/study notes:** Contains an obsolete string (`#~ Show/Hide Video`); verify whether removed upstream intentionally. Check consistency of ellipsis usage (`...` vs typographic).

### `sources/desktop/kwin/po/sa/kcm_kwin_scripts.po`
- **Purpose:** Sanskrit translation for KWin Scripts management KCM (import/install/delete flows).
- **Important symbols/config:** Import file filter (`*.kwinscript`), success/error templates with `%1`, tooltip/context strings.
- **Dependencies/integration role:** Tied to `module.cpp` and `ui/main.qml` in scripts KCM; depends on correct placeholder preservation.
- **Risks/study notes:** “Get New…” remains partly untranslated in Sanskrit (`Get New...`); review localization completeness and UI consistency.

### `sources/desktop/kwin/po/sa/kcm_kwin_virtualdesktops.po`
- **Purpose:** Localization for Virtual Desktops KCM (rows, add/rename/remove, switching behavior, compositor errors).
- **Important symbols/config:** Pluralized desktop naming (`Desktop %1`), compositor error messages, options like wrap navigation and per-screen switching.
- **Dependencies/integration role:** Used by desktops model/QML UI and compositor-facing settings path.
- **Risks/study notes:** Several entries are `fuzzy` and at least one untranslated (`Cancel rename`, `Switch desktops independently for each screen`); high chance of mixed-language UI.

### `sources/desktop/kwin/po/sa/kcm_kwindecoration.po`
- **Purpose:** Sanskrit localization for Window Decorations KCM and `kwin-applywindowdecoration` CLI messaging.
- **Important symbols/config:** Button role names (`Window menu`, `Minimize`, etc.), border size labels, theme apply/list/failure messages, titlebar configuration strings.
- **Dependencies/integration role:** Bridges declarative plugin UI (`Buttons.qml`, `ConfigureTitlebar.qml`) and command-line theme application flow.
- **Risks/study notes:** Some new security/privacy button strings are untranslated (`Hide from screenshots...`), and one message appears semantically mismatched (“pointer theme” in a window-decoration tool context) and should be cross-checked upstream.

### `sources/desktop/kwin/po/sa/kcm_kwinrules.po`
- **Purpose:** Large translation surface for KWin Window Rules editor (matching, properties, apply modes, import/export).
- **Important symbols/config:** Core policy options (`Apply initially`, `Force`, `Remember`, `Do not affect`), many `%1` templates, KUIT markup (`<nl/>`, `<interface>`, `<shortcut>`, lists), window type/layer enums.
- **Dependencies/integration role:** Central to rules-model UX and safety warnings in rules editor.
- **Risks/study notes:** Multiple `fuzzy`/empty translations (e.g., “Match”, “Window tag”, “Has parent window”, hide-from-screenshots string). KUIT/HTML-like tags must remain structurally intact to avoid rendering issues.

### `sources/desktop/kwin/po/sa/kcm_kwintabbox.po`
- **Purpose:** Translation for Task Switcher (Alt+Tab/tabbox) KCM, including preview tool and shortcut labels.
- **Important symbols/config:** Switching modes, filter scopes (desktop/activity/screen/minimization), visualization/delay/show-screen options, shortcut action names.
- **Dependencies/integration role:** Used by both UI forms (`main.ui`) and preview executable paths (`layoutpreview.cpp`).
- **Risks/study notes:** Many empty/untranslated strings (preview descriptions, app names, “Delay”, “Show on screen”, etc.) and fuzzy updates (“Peek at Desktop” migration). Expect partial Sanskrit coverage.

### `sources/desktop/kwin/po/sa/kcm_kwinxwayland.po`
- **Purpose:** Localization for XWayland security/compatibility policy controls (keystrokes, mouse buttons, pointer/keyboard control).
- **Important symbols/config:** Multi-level security options (`Prohibited`, modifier-only, always allowed), warning/usage-tip text with strong security implications.
- **Dependencies/integration role:** Critical explanatory text for user-facing security decisions in Wayland sessions.
- **Risks/study notes:** Many high-importance strings currently untranslated (`msgstr ""`), especially warnings and option labels; this can weaken user comprehension of security tradeoffs.

### `sources/desktop/kwin/po/sa/kcm_virtualkeyboard.po`
- **Purpose:** Translation for Virtual Keyboard KCM selector behavior.
- **Important symbols/config:** Modes (`Never`, `With Touch and Tablet`, `With Touch, Tablet, and Mouse`), “None” engine option.
- **Dependencies/integration role:** Connected to `kcmvirtualkeyboard.cpp` and `ui/main.qml` for input method policy.
- **Risks/study notes:** Several new mode strings are untranslated/fuzzy; verify final UI language coherence.

### `sources/desktop/kwin/po/sa/kcmkwincommon.po`
- **Purpose:** Shared/common KWin KCM translations (effect categories, scripted config loader errors).
- **Important symbols/config:** Effect category headers, package metadata errors, widget load error template (`Error loading widget from %1: %2`).
- **Dependencies/integration role:** Reused across multiple KWin settings modules through shared models/config loaders.
- **Risks/study notes:** At least one runtime error string untranslated; this affects diagnosability when scripted config loading fails.

### `sources/desktop/kwin/po/sa/kcmkwinscreenedges.po`
- **Purpose:** Localization for Screen Edges and Touch Edges KCM actions and timing/barrier controls.
- **Important symbols/config:** Edge action enum (`No Action`, `Peek at Desktop`, `Overview`, `Grid`, switcher toggles), delay/cooldown/barrier units (`ms`, `px`, `%`).
- **Dependencies/integration role:** Maps edge/touch gestures to KWin actions via `main.cpp`, `touch.cpp`, and UI forms.
- **Risks/study notes:** Some terminology shifts (“cursor”→“pointer”) are in progress with fuzzy entries; ensure consistency across tooltips/help text.

### `sources/desktop/kwin/po/sa/kcmkwm.po`
- **Purpose:** Extensive localization for KWin window behavior KCM tabs: Focus, Titlebar/Window Actions, Movement, Advanced, PiP.
- **Important symbols/config:** Large action matrices for click/wheel/modifier combinations, focus policies, stealing prevention levels, placement/snap options, PiP corner/margin settings.
- **Dependencies/integration role:** Drives core window-management preferences UI across multiple `.ui` forms and `main.cpp/windows.cpp`.
- **Risks/study notes:** Very large, high-churn file; likely hotspot for stale/fuzzy entries and terminology drift. Several new PiP strings appear untranslated; verify completeness and behavior descriptions accuracy.


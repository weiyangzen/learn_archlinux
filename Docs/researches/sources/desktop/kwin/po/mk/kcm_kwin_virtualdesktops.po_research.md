# Research: sources/desktop/kwin/po/mk/kcm_kwin_virtualdesktops.po

Source group: `group-011077-ecc6eecb033f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/mk/kcm_kwin_virtualdesktops.po`

- **Purpose**: Macedonian (`mk`) localization catalog for KWin Virtual Desktops KCM (settings module). It maps UI/error strings from C++/QML to translated text.
- **Important symbols/configuration**:
  - Header metadata: `Project-Id-Version: kcm_kwindesktop`, `Language: mk`, `Plural-Forms: nplurals=3`.
  - Many entries are untranslated (`msgstr ""`) and several are marked `fuzzy`, especially around renamed/modernized UI labels.
  - References indicate source surfaces in `desktopsmodel.cpp` and `ui/main.qml` (desktop naming, compositor errors, row layout, wrap-around navigation, per-screen switching, animation/OSD toggles).
- **Dependencies**:
  - GNU gettext PO workflow.
  - KDE i18n extraction (`kde-format`, `msgctxt`) and runtime loading through KLocalizedString.
  - Tight coupling to string keys in QML and KCM backend C++.
- **Integration role**:
  - Drives localized labels/tooltips/errors in Virtual Desktop settings.
  - Preserves compatibility/history via obsolete (`#~`) entries, useful during churn.
- **Risks**:
  - Old `PO-Revision-Date` (2010) vs recent `POT-Creation-Date` (2026) suggests significant drift.
  - Untranslated/fuzzy strings can cause mixed-language UI and translator uncertainty.
  - Pluralized “Desktop %1” entry is odd semantically (singular/plural same source), worth upstream review.
- **Study notes**:
  - Prioritize clearing fuzzy/untranslated entries tied to current QML controls.
  - Validate plural handling for Macedonian in runtime (desktop count and selection summaries).

---

## `sources/desktop/kwin/po/mk/kcm_kwindecoration.po`

- **Purpose**: Macedonian localization for KWin Window Decoration KCM and helper CLI messaging.
- **Important symbols/configuration**:
  - Header: `Project-Id-Version: kcmkwindecoration`, `Plural-Forms: nplurals=3`.
  - Referenced components:
    - `declarative-plugin/buttonsmodel.cpp` (titlebar button names like window menu, keep above/below, screenshot-hiding button).
    - `ui/*.qml` (theme list, titlebar button configuration, border size selector).
    - `kwin-applywindowdecoration.cpp` (CLI descriptions/results/errors for applying themes).
    - `utils.cpp` border size labels.
  - Many new strings are untranslated; multiple fuzzy legacy mappings.
- **Dependencies**:
  - gettext PO + KDE localization contexts.
  - KWin decoration plugin model + QML front-end.
  - CLI utility output localization path.
- **Integration role**:
  - Localizes both GUI configuration workflow and scriptable theme-application utility messaging.
  - Helps keep modern decoration features discoverable (e.g., screenshot/privacy button).
- **Risks**:
  - Terminology inconsistencies from fuzzy carry-over (older “Menu/Keep above” vocabulary vs new canonical labels).
  - Untranslated operational/error strings reduce usability for Macedonian users, especially CLI feedback.
  - Potential misleading text: success string mentions “pointer theme” in window-decoration tool context (likely upstream source wording issue).
- **Study notes**:
  - Review privacy-related strings carefully for precise intent.
  - Cross-check button terminology consistency with `kcm_kwm` and `kcm_kwinrules` catalogs.

---

## `sources/desktop/kwin/po/mk/kcm_kwinrules.po`

- **Purpose**: Macedonian localization for KWin Window Rules KCM (rule creation, matching, enforcement behavior, import/export).
- **Important symbols/configuration**:
  - Header: `Project-Id-Version: kcmkwinrules`, updated POT (2026-05-22), old translation revision (2010).
  - Key domains reflected by strings:
    - Rule matching (`Window class`, `role`, `title`, `machine`, `types`, parent window).
    - Rule actions (`Apply initially`, `Apply now`, `Remember`, `Force`, `Force temporarily`, `Do not affect`).
    - Property groups (`Size & Position`, `Arrangement & Access`, `Appearance & Fixes`).
    - Modern capabilities: activities, adaptive sync, tearing, hide from screenshots/recordings.
    - QML editor UX (`Add Property`, detect properties delay, import/export flow).
- **Dependencies**:
  - C++ models (`rulesmodel.cpp`, `optionsmodel.cpp`, `kcmrules.cpp`) and QML editor files.
  - KWin window-management semantics and property enforcement engine.
- **Integration role**:
  - Central translation layer for a high-complexity policy UI; clarity directly affects user ability to build safe, targeted rules.
  - Encodes explanatory tooltips that document behavior constraints and side effects.
- **Risks**:
  - Large untranslated surface in explanatory tooltips can cause severe comprehension gaps.
  - Fuzzy legacy mappings may blur distinctions between similar but safety-critical modes (e.g., `Force` vs `Apply now`; `Skip pager` vs `Skip switcher`).
  - Rule scope warning strings must be precise; mistranslation can lead to over-broad rules impacting all apps.
- **Study notes**:
  - Highest-value localization target among these files due to complexity/risk.
  - Validate consistency of technical terms: “Virtual desktop(s)”, “Activities”, “Focus protection/prevention”, and placement modes.

---

## `sources/desktop/kwin/po/mk/kcmkwm.po`

- **Purpose**: Macedonian localization for general KWin window behavior KCM (`kcmkwm`), including focus, mouse/titlebar actions, movement/snap, advanced placement, and picture-in-picture options.
- **Important symbols/configuration**:
  - Header: `Project-Id-Version: kcmkwm`, `Plural-Forms: nplurals=3`.
  - Source coverage spans multiple UI forms: `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`, plus explanatory text in `windows.cpp`.
  - Major config areas represented:
    - Activation/focus policies and focus stealing prevention levels.
    - Titlebar/frame click and wheel actions.
    - Snap zones (`screen edge`, `window`, `center`) and overlap-only snapping.
    - Virtual desktop activation behavior.
    - PiP home corner and margins.
- **Dependencies**:
  - Qt `.ui`-based KCM frontend + C++ backend descriptions.
  - KWin core behaviors for focus, raising, placement, snapping, and window action dispatch.
- **Integration role**:
  - Localizes foundational interaction settings that affect daily window-management behavior system-wide.
  - Explanatory long-form text helps users choose safe focus policies.
- **Risks**:
  - Heavy fuzzy/untranslated content in nuanced behavior descriptions increases misconfiguration risk.
  - Terminology drift from older KDE wording may conflict with newer labels (e.g., “Medium” vs “Normal”, “screen border” vs “screen edge”).
  - Incorrect/missing translations in action verbs (“raise/lower”, “activate and pass click”) can invert user expectations.
- **Study notes**:
  - Prioritize translation QA for `focus.ui` and `windows.cpp` explanatory paragraphs.
  - Build a glossary shared with other KWin PO files to keep action/focus vocabulary consistent.


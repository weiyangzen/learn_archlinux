# Research: sources/desktop/powerdevil/po/fy/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013260-5d3f02abfa27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/powerdevil/po/fy/plasma_applet_org.kde.plasma.battery.po`

- **Purpose:** Frysk (`fy`) localization catalog for the Plasma battery/power applet UI (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`).
- **Important symbols/configuration:**
  - PO header: `Language: fy`, `Plural-Forms: nplurals=2; plural=n != 1;`.
  - Extensive `msgctxt` use for disambiguation and accessibility text.
  - Placeholder-bearing strings: `%1%`, `%1 until fully charged`, `%1 wants to block... (%2)`.
  - Pluralized entries for app-count messages (`msgid_plural`).
  - Some entries marked `#, fuzzy`; most new strings have empty `msgstr`.
- **Dependencies:** KDE i18n/ki18n runtime loading this catalog; source strings originate from QML applet files named in references.
- **Integration role:** Provides localized labels/tooltips/status text for battery state, sleep/screen-lock inhibition controls, and power profile UX in Plasma shell.
- **Risks:**
  - Major translation coverage gap (many empty `msgstr`) despite recent POT date (`2026-05-22`).
  - Old revision metadata (`PO-Revision-Date: 2009`) suggests stale maintenance.
  - Placeholder/context-sensitive strings risk breakage if translators alter `%1/%2` or semantics.
  - Regulatory/accessibility messaging (explicit EU note) must remain accurate and complete.
- **Study notes:** Prioritize translating operationally critical strings first: battery state, low-power warnings, inhibition toggle failures, and power-profile availability/error texts.

---

### `sources/desktop/powerdevil/po/fy/plasma_runner_powerdevil.po`

- **Purpose:** Frysk localization for the PowerDevil KRunner plugin command keywords and action descriptions (`PowerDevilRunner.cpp`).
- **Important symbols/configuration:**
  - Keyword-oriented contexts: `"Note this is a KRunner keyword"`.
  - Special keyword format constraints: trailing space required for some entries (`"screen brightness "` / `"dim screen "`), placeholder form (`"screen brightness <percent value>"`).
  - Plural forms configured as `nplurals=2`.
  - Mix of translated, fuzzy, and empty entries (notably `"power"`, `"hybrid sleep"`).
- **Dependencies:** KRunner + PowerDevil runner implementation; gettext catalog loaded for locale `fy`.
- **Integration role:** Affects localized command discoverability and invocation hints for sleep/hibernate/brightness actions in launcher search.
- **Risks:**
  - Missing/fuzzy keyword translations can reduce command discoverability for Frysk users.
  - Keyword spacing/placeholder mistakes can break parsing expectations or user guidance.
  - Some legacy/obsolete strings remain in commented history, indicating churn and potential translator confusion.
- **Study notes:** Validate keyword strings with runner matching behavior, especially entries requiring trailing spaces and percentage input patterns.

---

### `sources/desktop/powerdevil/po/fy/powerdevil.po`

- **Purpose:** Core Frysk translation file for PowerDevil daemon/app notifications, action labels, and shortcut names.
- **Important symbols/configuration:**
  - Covers strings from multiple C++ modules (`powerdevilcore.cpp`, `powerdevilapp.cpp`, `actions/bundled/*`, brightness agents/controllers).
  - Includes notification/button text for critical battery countdown flows (`"Shut Down Now"`, `"Hibernate Now"`, `"Sleep Now"`, `"Cancel"`).
  - Device-specific battery alerts with placeholders (`%1 %2`, `%1% Remaining`).
  - Contains fuzzy and empty translations across many modern strings.
- **Dependencies:** KDE Frameworks i18n, PowerDevil daemon/services, notification and global shortcut subsystems.
- **Integration role:** Localizes user-visible power-management behavior across daemon startup metadata, hardware events, low-battery actions, and shortcut catalog labels.
- **Risks:**
  - Stale translation state (`PO-Revision-Date: 2009` vs POT `2026-04-28`) leaves many current UX paths untranslated.
  - Fuzzy legacy mappings may be semantically wrong for current behavior.
  - High-impact safety/urgency text (critical battery shutdown/sleep countdown) needs accurate localization to avoid user misunderstanding.
- **Study notes:** Highest priority review areas are low-battery escalation notifications, action-button labels, and AC/battery transition messages, since they directly affect user decisions under time pressure.


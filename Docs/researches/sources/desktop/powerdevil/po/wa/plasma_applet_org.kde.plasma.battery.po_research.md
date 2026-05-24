# Research: sources/desktop/powerdevil/po/wa/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013330-27561a87d80e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/wa/kcm_powerdevilprofilesconfig.po`

**Purpose**
- Walloon (`wa`) localization catalog for the PowerDevil KCM (advanced power settings/profile configuration UI in System Settings).
- Covers strings from C++ models (`PowerButtonActionModel`, `PowerProfileModel`, `SleepModeModel`, `PowerKCM`) and multiple QML views (`GlobalConfig.qml`, `ProfileConfig.qml`, `DurationPromptDialog.qml`, etc.).

**Important symbols / configuration**
- PO header: `Language: wa`, `Plural-Forms: nplurals=2; plural=n != 1;`.
- Strong use of `msgctxt` for disambiguation (e.g., “Sleep” as suspend-to-RAM vs generic wording).
- Many accessibility-oriented contexts: `@accessible:name:*`, `@info:*`, `@label:*`, `@title:*`.
- Includes obsolete legacy entries (`#~`) from older profile-management UI.

**Dependencies**
- KDE i18n pipeline (`kde-format` markers, gettext PO structure).
- Runtime consumers are PowerDevil KCM/QML and related C++ model classes referenced in source comments.

**Integration role**
- User-visible text layer for advanced power-policy editing: battery thresholds, critical actions, dim/off timers, sleep mode choices, script hooks, charge limits, and related-settings navigation.

**Risks**
- Most active entries are untranslated (`msgstr ""`), so UI will heavily fall back to source language.
- Presence of `#, fuzzy` on some entries suggests potentially outdated/low-confidence mappings.
- Very old `PO-Revision-Date` (2010) vs recent POT creation implies drift risk with modern feature set.

**Study notes**
- Prioritize translating high-impact safety/energy strings first (critical battery actions, suspend warnings, accessibility labels).
- Validate pluralized duration units and `%1` placeholders carefully; this file is rich in time/percentage formatting cases.

---

## `sources/desktop/powerdevil/po/wa/plasma_applet_org.kde.plasma.battery.po`

**Purpose**
- Walloon localization for Plasma’s battery/power applet (`org.kde.plasma.battery`), including status, inhibition controls, power profiles, and applet menu actions.

**Important symbols / configuration**
- Header shows recent POT (`2026-05-22`) but old translation revision (`2011`).
- Key UI domains visible in strings:
  - Battery state/health/time-to-full/remaining.
  - Inhibition UX (“block sleep and screen locking”, app-requested inhibitors, allow/unblock controls).
  - Power profile selection/status/failure messages.
- Accessibility and regulatory text present (e.g., explicit higher-energy-consumption warning).

**Dependencies**
- QML files like `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`.
- Depends on PowerDevil/Plasma power backends to surface runtime state (charging, thermal constraints, app profile requests).

**Integration role**
- Primary user-facing status/control surface in Plasma panel popup and tooltip text.
- Bridges backend power state into compact iconography, detailed status, and quick actions.

**Risks**
- Many entries are untranslated or `fuzzy`, increasing mixed-language UI and ambiguity in critical messages.
- Long/constraint-sensitive strings (explicitly marked to minimize length) can cause truncation or poor fit if translated naively.
- Complex `%1/%2` interpolations in inhibitor/profile-request text are error-prone.

**Study notes**
- Triage translation quality for state labels and inhibition actions first; these are high-frequency interactions.
- Test accessibility-only strings and plural forms in real applet states (single vs multiple app requests).

---

## `sources/desktop/powerdevil/po/wa/plasma_runner_powerdevil.po`

**Purpose**
- Walloon localization for the KRunner PowerDevil runner: keyword matching and action labels for suspend/hibernate/hybrid sleep and brightness commands.

**Important symbols / configuration**
- Critical keyword entries via `msgctxt "Note this is a KRunner keyword"` (e.g., `power`, `sleep`, `hibernate`, `dim screen`, `screen brightness <percent value>`).
- Includes translator constraints like “should end with a space” for prefix keywords.
- Action/result strings include formatted `%1%` brightness values and command descriptions.

**Dependencies**
- Consumed by `PowerDevilRunner.cpp` in the KRunner plugin.
- Behavior depends on KRunner query parsing plus PowerDevil capability backend.

**Integration role**
- Enables localized command discovery and execution from launcher/search workflow.
- Affects both matching (keywords) and displayed action descriptions.

**Risks**
- Untranslated keywords reduce discoverability for Walloon users even if UI labels exist.
- Spacing-sensitive keyword translations can break parser matching.
- Mixed old/new entries (`#~`) indicate command surface evolution; stale terminology can mislead.

**Study notes**
- Treat keyword strings as functional interface, not just display text.
- Validate localized commands manually in KRunner after translation, especially parameterized brightness commands.

---

## `sources/desktop/powerdevil/po/wa/powerdevil.po`

**Purpose**
- Core Walloon translation catalog for the PowerDevil daemon and bundled actions (notifications, shortcuts, battery events, AC/battery transitions, critical countdown prompts).

**Important symbols / configuration**
- Source references span daemon core and action modules:
  - `powerdevilcore.cpp`, `powerdevilapp.cpp`
  - bundled actions (`dpms`, `handlebuttonevents`, `keyboardbrightnesscontrol`, `powerprofile`)
  - brightness agent components.
- Contains shortcut category/action names and many user-facing notifications (low/critical battery, plug/unplug events, thermal/profile constraints).

**Dependencies**
- KDE/Plasma runtime components using these strings for notifications, menus, and daemon metadata.
- Power-management hardware state and policy engine determine when these messages appear.

**Integration role**
- Central localization layer for daemon-level messaging and global shortcuts across desktop session behavior.
- Supports both informational and safety-critical communication (countdowns, immediate action buttons).

**Risks**
- Significant untranslated/fuzzy content in high-severity paths (critical battery warnings, immediate-action buttons) can harm usability.
- Very old translation baseline vs modern POT suggests terminology drift and incomplete coverage of new features (keyboard brightness, power profiles, external device battery alerts).

**Study notes**
- Prioritize correctness/clarity of emergency-action strings (`Shut Down Now`, `Hibernate Now`, `Sleep Now`, `Cancel`).
- Review consistency of power-state terms across this file and applet/KCM catalogs to avoid conflicting vocabulary.


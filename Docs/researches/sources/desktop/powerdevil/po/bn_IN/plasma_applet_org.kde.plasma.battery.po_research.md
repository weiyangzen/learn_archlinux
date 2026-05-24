# Research: sources/desktop/powerdevil/po/bn_IN/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013238-72d52a338bed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/powerdevil/po/bn_IN/plasma_applet_org.kde.plasma.battery.po`

**Purpose**  
Bengali (India) gettext catalog for the Plasma battery/power applet UI (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`), covering battery state labels, sleep/screen-lock inhibition text, power profile text, and related menu/actions.

**Important symbols/configuration**  
- Header metadata shows `Language: bn_IN`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
- `POT-Creation-Date: 2026-05-22` vs `PO-Revision-Date: 2008-12-29` indicates very old translation base.
- Many entries are `#, fuzzy` and many `msgstr ""` are untranslated, including safety/behavioral strings (sleep blocking, performance mode availability, low-power guidance).
- Includes many `msgctxt`-sensitive strings and `%1` placeholders; correctness depends on preserving placeholders/context.
- Contains many obsolete `#~` entries from older applet UX (brightness/legacy battery text), useful for migration history but not active runtime strings.

**Dependencies**  
- Consumed by KDE i18n/gettext at runtime for the Power/Battery Plasma applet.
- Tight coupling to QML source IDs and contexts; upstream string churn in QML directly affects catalog freshness.
- Depends on locale loading pipeline for `bn_IN`.

**Integration role**  
Provides localized user-facing power status and controls in Plasma shell, including accessibility-oriented strings and regulatory-style messaging around higher energy consumption when inhibiting automatic sleep/lock.

**Risks**  
- High UX inconsistency risk: mixed old Bengali strings, fuzzy carryovers, and missing translations can produce English fallback or misleading Bengali text.
- Placeholder/context risk: incorrect `%1` handling or context mismatch can break message clarity.
- Compliance/accessibility nuance may be lost if untranslated or inaccurately translated.

**Study notes**  
- Prioritize unresolved strings tied to sleep/lock inhibition, charging states, and performance/power-save mode prompts.
- Audit all fuzzy entries for semantic drift from old HTML-style battery messages to newer short-form status labels.
- Validate plural/context rendering paths in live applet with `bn_IN` locale.

---

## FILE: `sources/desktop/powerdevil/po/bn_IN/powerdevil.po`

**Purpose**  
Bengali (India) translation catalog for the PowerDevil daemon/system-side power management messages (shortcuts, notifications, battery warnings, suspend/hibernate/shutdown prompts, AC/battery state transitions).

**Important symbols/configuration**  
- Header: `Language: bn_IN`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
- `POT-Creation-Date: 2026-04-28` with `PO-Revision-Date: 2008-12-30` shows major staleness.
- Active strings span C++ sources (`powerdevilcore.cpp`, `powerdevilapp.cpp`, bundled actions, brightness agents).
- Many current strings are untranslated or fuzzy, especially modern wording for global shortcuts, profile switching, and critical battery actions.
- Large `#~` obsolete block preserves legacy KDE4-era terminology and workflows, signaling historical renames and behavior changes.

**Dependencies**  
- Loaded by KDE localization infrastructure for PowerDevil daemon/UI notifications.
- Depends on source string IDs and contexts from multiple modules (`actions/bundled/*`, controllers, core app/daemon).
- Relies on correct placeholder/plural handling for timed warnings and app-count messages.

**Integration role**  
Localizes critical runtime power-management communications: low/critical battery alerts, immediate action buttons (`Shut Down Now`, `Hibernate Now`, `Sleep Now`), AC plug/unplug notifications, and shortcut labels shown in menus/settings.

**Risks**  
- Safety-critical comprehension risk: untranslated/fuzzy critical battery and shutdown/hibernate warnings may reduce user response quality.
- Terminology drift risk from legacy strings can produce inconsistent action naming (Sleep/Suspend/Hibernate/Power Off).
- Plural and countdown messaging errors can misstate urgency or action timing.

**Study notes**  
- Treat this file as high-priority for translation refresh due to critical-path alerts.
- Verify action verbs consistency across daemon notifications and applet UI (`Power Management`, `Power Save`, `Performance`, `Suspend/Sleep`).
- Check pluralizable warning strings and `%1` substitutions under real thresholds/events.


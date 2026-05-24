# Research: sources/desktop/powerdevil/po/be@latin/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013235-433509cab081`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/be@latin/plasma_applet_org.kde.plasma.battery.po`

- **Purpose**: Belarusian Latin (`be@latin`) localization catalog for the Plasma “Power & Battery” applet UI (battery state, inhibition toggles, power profiles, tooltips, actions).
- **Important symbols/config**:
  - Header metadata shows very old translation baseline (`PO-Revision-Date: 2008`) vs new template extraction (`POT-Creation-Date: 2026-05-22`).
  - `Plural-Forms` is defined for 4-form Belarusian plural logic; required for pluralized app-request messages.
  - Rich use of `msgctxt` for accessibility and semantic disambiguation (`@info`, `@action:button`, “accessible-only status text”, power profile context).
  - Many `%1` placeholders and formatted strings (`%1%`, `%1 remaining`, `%1 until fully charged`) must preserve token order and punctuation.
- **Dependencies**:
  - Referenced from QML UI files: `BatteryItem.qml`, `CompactRepresentation.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`.
  - Uses KDE i18n format markers (`kde-format`, `kde-kuit-format`) and KUIT tags (`<nl/>`, `<command>`).
- **Integration role**:
  - Provides end-user strings for status text, notifications, action buttons, and accessibility narration in the applet surface and tooltip flows.
  - Supports policy/compliance messaging (explicit higher-energy-consumption sentence marked as EU-regulation-sensitive).
- **Risks**:
  - High untranslated volume (`msgstr ""`) and many `#, fuzzy` entries indicate stale/inaccurate localization likely shown in English fallback.
  - Legacy translated strings are mismatched to new source semantics (e.g., old battery HTML snippets reused for new plain labels like “Charging”).
  - Context-heavy strings (sleep vs lock vs combined inhibition) are easy to mistranslate and can invert behavior meaning.
  - Placeholder handling risk: wrong `%1` placement or dropped `%`/KUIT tags can break runtime rendering or clarity.
- **Study notes**:
  - Prioritize de-fuzzy pass for top-surface statuses (`Charging`, `Discharging`, `Fully Charged`, profile mode messages).
  - Validate all accessibility-context strings separately from visible labels.
  - Check plural forms specifically for “%1 applications have requested…” entries.
  - Review obsolete (`#~`) block only as historical reference; do not reintroduce removed terminology (e.g., old brightness/adapter wording).

## `sources/desktop/powerdevil/po/be@latin/powerdevil.po`

- **Purpose**: Belarusian Latin localization for core PowerDevil daemon/system components (shortcuts, notifications, battery alerts, suspend/hibernate/shutdown prompts, device battery warnings).
- **Important symbols/config**:
  - Same age mismatch pattern: old PO revision (`2008`) vs recent template (`POT-Creation-Date: 2026-04-28`), signaling major drift.
  - `Plural-Forms` with 4 variants is present and needed for countdown/app-count messages.
  - Significant `msgctxt` use for shortcut labels, action buttons, credits, and descriptive notification text.
  - Many critical runtime strings include `%1`/`%2` placeholders (vendor/product labels, remaining percentages, app+reason formatting).
- **Dependencies**:
  - Source references span C++ daemon/modules: `powerdevilcore.cpp`, `powerdevilapp.cpp`, bundled actions (`dpms.cpp`, `handlebuttonevents.cpp`, `keyboardbrightnesscontrol.cpp`, `powerprofile.cpp`), brightness agent/controllers.
  - Runtime depends on KDE translation system resolving these strings for notifications and global shortcut UI.
- **Integration role**:
  - Feeds user-visible system power lifecycle messaging: low/critical battery pathways, AC plug/unplug state, charging complete, and immediate action buttons (`Shut Down Now`, `Hibernate Now`, `Sleep Now`, `Cancel`).
  - Supplies names for global shortcuts and device class-specific low-battery warnings.
- **Risks**:
  - Extensive untranslated/fuzzy state on critical safety/power-action strings can degrade user trust and action clarity at low battery.
  - Old translated phrases may describe deprecated behavior or terminology from KDE4-era PowerDevil.
  - Plural/action strings are high-risk for grammatical or semantic errors that affect urgency messaging.
  - Inconsistent capitalization/terminology across old vs new entries may create UX inconsistency in mixed translated/fallback UI.
- **Study notes**:
  - Triage first by severity: critical battery countdown + immediate action buttons + AC transition notifications.
  - Next pass: global shortcut names and power profile switching labels.
  - Verify placeholder integrity for all alert titles/messages and app-reason pairs.
  - Keep obsolete `#~` entries as migration context only; many reflect removed configuration UI and should not guide new wording directly.


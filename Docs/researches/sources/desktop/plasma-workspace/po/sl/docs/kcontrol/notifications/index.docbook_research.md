# Research: sources/desktop/plasma-workspace/po/sl/docs/kcontrol/notifications/index.docbook

Source group: `group-013013-bc241e48a080`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/sl/docs/kcontrol/notifications/index.docbook`

- **Purpose**
  - Slovenian DocBook help page for the Plasma System Settings module `kcmnotify` (system notifications).
  - Documents user-facing behavior for notification controls: Do Not Disturb, filters, popup behavior, progress/badges, and per-application overrides.

- **Important symbols / configuration**
  - Doc identity and structure:
    - `<article id="kcmnotify" ...>` root.
    - Major section IDs: `sys-notify`, `notification-settings`, `do-not-disturb`, `notification-filters`, `notification-behavior`, `progress-and-badges`, `application-settings`.
  - Localization metadata:
    - Slovenian language entity enabled (`<!ENTITY % Slovenian "INCLUDE">`), translator credit included.
    - Release/date markers: `Plasma 5.21`, `16.04.2021`.
  - User options documented (UI labels in Slovene) include:
    - Do Not Disturb auto-enable conditions, critical notifications allowance, global shortcut toggle.
    - Priority filters (critical/normal/low), popup/history behavior.
    - Popup placement and timeout (`1–120` seconds).
    - App progress and badge display in task manager/notifications.
    - Per-app controls: popup, DND visibility, history, badges, event-level config.

- **Dependencies**
  - KDE DocBook XML variant DTD: `dtd/kdedbx45.dtd`.
  - Shared KDE/Plasma entities/macros (e.g., `&plasma;`, `&kde;`, `&language;`, author entities) expected from the doc toolchain.
  - Tied to translated UI terminology consistency with Plasma notifications KCM.

- **Integration role**
  - Part of `plasma-workspace` localized documentation (`po/sl`), likely rendered in KDE Help Center / documentation packages.
  - Serves as reference text for the notifications settings UI and app/service notification policy behavior.

- **Risks**
  - **Version drift:** text references Plasma 5.21; UI options may have changed in newer Plasma versions.
  - **Translation drift:** Slovenian labels may fall out of sync with actual UI strings, reducing discoverability.
  - **Entity/toolchain fragility:** unresolved entities or DTD mismatch can break doc builds.
  - **Behavior ambiguity:** some options describe policy in prose only; exact runtime behavior may differ (especially DND exceptions).

- **Study notes**
  - Compare this file against the current source-language (likely English) doc for option parity.
  - Validate that section IDs remain stable if cross-referenced elsewhere.
  - Check current Plasma notifications KCM for renamed/removed options (especially DND triggers, popup placement, badge/progress settings).


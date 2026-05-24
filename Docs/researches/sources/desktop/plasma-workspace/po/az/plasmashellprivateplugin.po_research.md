# Research: sources/desktop/plasma-workspace/po/az/plasmashellprivateplugin.po

Source group: `group-012709-870f05e9c83a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/az/plasmashellprivateplugin.po`

**Purpose**
- Azerbaijani (`az`) localization catalog for `plasmashellprivateplugin` strings used across Plasma shell-private UI surfaces (calendar, battery labels, widget explorer, session/lock settings, timezone selector, applet compatibility warnings).

**Important symbols / configuration**
- PO header fields: `Project-Id-Version: plasma-workspace`, `Language: az`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
- Translation entries keyed by `msgid`, often with `msgctxt` for disambiguation.
- Source mappings (`#: ...`) tie strings to specific C++/QML/KConfig files (e.g., `calendar/qml/MonthViewHeader.qml`, `shellprivate/widgetexplorer.cpp`, `sessionsprivate/kscreenlockersettings.kcfg`).
- Contains `#, fuzzy` markers on several applet compatibility warning strings, signaling potentially unreviewed translations.

**Dependencies**
- GNU gettext PO toolchain and KDE i18n pipeline (`kde-format`, Lokalize workflow).
- Runtime consumers: Plasma shell components and QML views that call i18n for these IDs.

**Integration role**
- Provides end-user Azerbaijani text for core shell interactions: widget browsing/install flows, calendar navigation/actions, timezone UI, and session lock descriptions.
- Acts as locale layer only; behavior is controlled by upstream C++/QML/KConfig code.

**Risks**
- Quality issues visible in entries: likely typos/semantic drift (example patterns: inconsistent capitalization, wording mismatches, one plural string appears misspelled).
- `fuzzy` entries may ship inaccurate compatibility warnings.
- Header revision (`PO-Revision-Date: 2025-11-16`) lags behind newer POT date (`2026-04-24`), so untranslated/new strings are likely elsewhere.

**Study notes**
- Prioritize audit of `fuzzy` messages and high-impact UI actions (install/failure dialogs, compatibility warnings).
- Validate pluralized event strings and calendar “No events” wording for semantic correctness.
- Check consistency for imperative UI verbs (“Install”, “Download”, “Close”, etc.) across related Plasma catalogs.

---

## `sources/desktop/plasma-workspace/po/az/plasmawindowed.po`

**Purpose**
- Azerbaijani translations for `plasmawindowed` executable UI/CLI-facing strings (windowed plasmoid runner).

**Important symbols / configuration**
- Strings tied to `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- Exposes translated labels/help for options like:
  - QML JavaScript debugger enablement
  - Force shell plugin loading
  - “keep alive in Notification Area”
  - applet name and argument parameters
- Standard PO plural config present (`nplurals=2`), though file mainly has singular strings.

**Dependencies**
- KDE i18n/gettext infrastructure.
- Consumed by command-line help and runtime window actions in plasmawindowed binary.

**Integration role**
- Localizes user-visible command descriptions and window action text (`Close %1`) for Azerbaijani users running standalone/windowed plasmoids.

**Risks**
- `PO-Revision-Date: 2024-06-11` vs POT `2026-02-05` indicates probable missing updates for newer strings.
- Option/help text precision matters; mistranslations here can mislead CLI usage.

**Study notes**
- Compare against current POT for drift/new options.
- Verify technical terminology consistency for “plasmoid”, “shell plugin”, and debugger wording across KDE az catalogs.

---

## `sources/desktop/plasma-workspace/po/az/session-shortcuts-kded.po`

**Purpose**
- Azerbaijani localization for KDED session-management shortcut actions (logout/shutdown/reboot variants).

**Important symbols / configuration**
- Source anchor is `main.cpp` entries under a “Session Management” component.
- Includes action-context entry (`msgctxt "@action"`) for logout screen display.
- Contains paired confirmed vs “without confirmation” action labels.

**Dependencies**
- KDE shortcut/action framework plus gettext PO loading.
- Integrated into session shortcut daemon/module UI/action registration.

**Integration role**
- Supplies localized names shown in shortcut configuration, action lists, and potentially OSD/menu labels for session control.

**Risks**
- Older revision (`2024-08-09`) compared to POT (`2025-11-17`) may miss newer actions.
- Visible typo risk in current translation set (e.g., duplicated letters in one “session logout” phrase), which affects polish/clarity.

**Study notes**
- Re-review all high-consequence power/session strings for accuracy and consistency.
- Ensure “without confirmation” phrasing is unambiguous and distinct from standard actions.

---

## `sources/desktop/plasma-workspace/po/az/soliduiserver.po`

**Purpose**
- Azerbaijani translation catalog for `soliduiserver` prompt text related to device/resource password requirement.

**Important symbols / configuration**
- Single key string from `soliduiserver.cpp:63` with `%1` placeholder for target device/resource.
- Legacy header style and old metadata (`PO-Revision-Date: 2020-07-16`).

**Dependencies**
- Solid UI server component, KDE i18n/gettext runtime.
- Placeholder substitution must remain intact (`%1`).

**Integration role**
- Localizes authentication prompt shown when accessing protected devices/resources (likely storage/media integration paths).

**Risks**
- Very stale revision date vs POT (`2025-11-17`) suggests this file may be under-maintained.
- Security-critical UX text: mistranslation can confuse users during credential entry.
- Placeholder/quoting integrity is essential; any format break would degrade prompt rendering.

**Study notes**
- Perform freshness sweep against latest POT to confirm coverage.
- Validate tone and clarity of password prompt for trust/safety UX (clear actor, action, and instruction).


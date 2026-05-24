# Research: sources/desktop/plasma-desktop/po/gl/plasma_shell_org.kde.plasma.desktop.po

Source group: `group-012070-127cd1b9a794`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/gl/plasma_shell_org.kde.plasma.desktop.po`

**Purpose**
Galician (`gl`) localization catalog for the Plasma desktop shell UI, covering activities, applet errors/config, panel configuration, widget explorer, lock screen, and desktop edit mode.

**Important symbols / configuration**
- PO header metadata drives i18n tooling:
  - `POT-Creation-Date: 2026-04-29`
  - `PO-Revision-Date: 2025-06-19`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- Heavy use of `msgctxt` for disambiguation and accessibility semantics (`@action:button`, `@info:tooltip`, `@title:group`, etc.).
- Multiple `#, fuzzy` entries indicate carried-forward or uncertain translations.
- Several untranslated `msgstr ""` entries remain (e.g., `"Website"`, `"Get Help"`, `"Margins Separator"`).
- `#~` obsolete entries preserve removed/renamed historical strings.

**Dependencies**
- Gettext PO pipeline + KDE localization tooling (`kde-format`, Lokalize metadata).
- Source string extraction from referenced QML files under `contents/...`.

**Integration role**
- Runtime text layer for many Plasma shell surfaces, including accessibility labels/tooltips and lock-screen controls.
- Context tags suggest strong coupling to UI/UX and screen reader behavior, not just visible labels.

**Risks**
- `fuzzy` and empty translations can leak English text into Galician UI.
- `POT` newer than `PO` implies upstream string churn not fully reconciled.
- Accelerator markers (`&`) and multiline strings may break expected shortcuts/layout if mistranslated.
- Obsolete-string buildup can hide real migration needs.

**Study notes**
- Prioritize review of `fuzzy` + empty `msgstr` first.
- Validate accessibility-context strings separately from visible labels.
- Cross-check renamed concepts in obsolete entries (panel behavior/visibility terms) to detect semantic shifts.

---

## `sources/desktop/plasma-desktop/po/gl/plasma_toolbox_org.kde.paneltoolbox.po`

**Purpose**
Galician localization for the panel toolbox plugin UI, currently focused on panel configuration entrypoint text.

**Important symbols / configuration**
- `POT-Creation-Date: 2026-01-08` vs `PO-Revision-Date: 2023-06-18` indicates staleness.
- Two strings from `contents/ui/main.qml`:
  - Accessible name: “Configure Panel…”
  - Accessible description: “Open Panel configuration ui”
- Both marked `#, fuzzy`.

**Dependencies**
- Gettext/KDE i18n flow; string extraction from panel toolbox QML.

**Integration role**
- Affects accessibility metadata for panel-config trigger in toolbox UI.

**Risks**
- Old PO revision plus fuzzy status increases chance of outdated or low-confidence accessibility text.
- “ui” wording may be stylistically inconsistent in translated accessibility descriptions.

**Study notes**
- Small file, high ROI: clear fuzzies and align terminology with the main panel configuration catalog for consistency.

---

## `sources/desktop/plasma-desktop/po/gl/plasmaactivitymanager.po`

**Purpose**
Galician translations for activity manager backend strings: relative-last-used timestamps and activity-switching action names.

**Important symbols / configuration**
- Very old translation snapshot: `PO-Revision-Date: 2016-04-21` vs `POT-Creation-Date: 2025-11-17`.
- Pluralized relative-time messages with contexts (`"amount in months/days/hours/minutes"`).
- Non-plural status labels (`"Used some time ago"`, `"Used more than a year ago"`).
- Action names in `switcherbackend.cpp`:
  - “Walk through activities”
  - Reverse variant.

**Dependencies**
- C++ sources (`sortedactivitiesmodel.cpp`, `switcherbackend.cpp`) using KDE i18n calls and gettext plural/context mechanisms.

**Integration role**
- User-facing status text in activity lists/sorting views.
- Names for activity-switching actions (likely shown in shortcut/action configuration UI).

**Risks**
- Large age gap suggests potential terminology drift from current Plasma UX.
- Even without fuzzy markers, old translations may be semantically stale.
- Relative-time phrasing should be revalidated against current sorting thresholds/wording expectations.

**Study notes**
- Re-audit this file against current upstream POT; it is likely under-maintained despite being small.
- Verify plural/context correctness in Galician for all `%1` forms during runtime QA.


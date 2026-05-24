# Research: sources/desktop/gnome-shell/po/gl.po

Source group: `group-010266-597867bd12d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/po/gl.po`

- **Purpose:** Galician (`gl`) gettext catalog for GNOME Shell and related subprojects (`extensions-app`, `extensions-tool`, `gvc`), mapping English UI/source strings (`msgid`) to localized strings (`msgstr`).
- **Important symbols/configuration:**  
  - Header metadata is current-era (`POT-Creation-Date: 2026-02-17`, `PO-Revision-Date: 2026-02-18`), `Language: gl`, `Plural-Forms: nplurals=2; plural=(n != 1);`.  
  - Heavy use of `msgctxt` (e.g., `search-result`, `title`, `button`) to disambiguate same English text in different UI contexts.  
  - Proper plural entries via `msgid_plural` + `msgstr[0/1]`.  
  - Includes many format-sensitive strings (`%s`, `%d`, `%H:%M`, `%OB`, etc.) and XML/UI source references.
- **Dependencies:** GNU gettext toolchain (`xgettext/msgfmt/msgmerge`), GNOME Shell i18n loading, Glib/GSettings schema strings, JS/C source string extraction.
- **Integration role:** Provides runtime Galician localization across core shell UX: login/session dialogs, notifications, accessibility, network/auth prompts, screenshots/screencasts, power/system actions, extension management.
- **Risks:**  
  - Placeholder/format regressions are high-impact (`javascript-format`, `c-format`, `no-c-format` entries).  
  - Very broad surface area means terminology inconsistency can accumulate across modules.  
  - A few visible spelling/grammar artifacts in translated text suggest QA debt in some entries.
- **Study notes:**  
  - Treat this as a high-coverage, actively maintained locale baseline.  
  - For future diffs, prioritize checks on: plural entries, context-specific duplicates, and schema/help text that encodes behavior/policy details.

## FILE: `sources/desktop/gnome-shell/po/gu.po`

- **Purpose:** Gujarati (`gu`) gettext catalog for an older GNOME Shell message set.
- **Important symbols/configuration:**  
  - Header is old (`POT-Creation-Date: 2014-10-01`, `PO-Revision-Date: 2014-10-01`), with legacy bug URL and older extraction paths (`*.in.h`).  
  - `Plural-Forms: nplurals=2; plural=(n!=1);`.  
  - Contains older GNOME Shell concepts/modules now reduced or removed upstream (e.g., `message tray`, Telepathy client strings, older network/power wording).  
  - Includes many obsolete (`#~`) entries, indicating historical drift.
- **Dependencies:** Same gettext pipeline, but tied to older GNOME Shell source layout and message IDs from that period.
- **Integration role:** Historical localization layer for Gujarati in that older source generation; useful for migration comparison and translation continuity, less so as current-string ground truth.
- **Risks:**  
  - Staleness risk is high versus modern GNOME Shell keys/UI.  
  - Metadata quality issues (e.g., empty `Last-Translator`, `Language-Team` mismatch) may indicate maintenance gaps.  
  - Some translations/typos look inconsistent, and one visible entry (`Print version`) appears broken/incorrect.
- **Study notes:**  
  - Best used as legacy reference, not authoritative current locale quality.  
  - If modernizing, start with automated `msgmerge` against current POT, then run strict `msgfmt --check` and targeted QA on placeholders, auth/security prompts, and core navigation strings.


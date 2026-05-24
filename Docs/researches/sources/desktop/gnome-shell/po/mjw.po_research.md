# Research: sources/desktop/gnome-shell/po/mjw.po

Source group: `group-010279-cf54451d346c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/po/mjw.po`
- **Purpose:** Karbi (`Language: mjw`) gettext catalog for GNOME Shell UI strings, including shell core, GDM/login, network/power dialogs, extensions UI, and CLI helper text.
- **Important symbols/configuration:**  
  - Header targets GNOME Shell master around **2020-02-22** (`POT-Creation-Date`/`PO-Revision-Date`).  
  - `Plural-Forms: nplurals=2; plural=(n != 1);` drives plural index selection.  
  - Uses gettext markers like `msgctxt`, `#, javascript-format`, `#, c-format`, `#, no-c-format`, and obsolete entries `#~`.
- **Dependencies:** Standard gettext toolchain (`xgettext/msgfmt`), GNOME Shell i18n loading, and stable source msgids from `.xml/.desktop/.gschema/.js/.c`.
- **Integration role:** Locale pack consumed at runtime when Karbi locale is active; references show wide coverage across shell JS/C and subprojects (`extensions-tool`, `gvc`).
- **Risks:**  
  - Many `msgstr ""` entries indicate incomplete localization.  
  - Format-sensitive strings (`%s`, `%d`, `%H∶%M`) require exact placeholder preservation; any mismatch can break runtime formatting.  
  - Mixed translated/untranslated UI can degrade UX consistency.
- **Study notes:**  
  - Good file for tracing GNOME 3.36-era surface area of translatable strings.  
  - Audit untranslated entries first, then run `msgfmt --check` to catch format/plural errors.

## FILE: `sources/desktop/gnome-shell/po/mk.po`
- **Purpose:** Macedonian (`Language: mk`) translation catalog for an older GNOME Shell release.
- **Important symbols/configuration:**  
  - Header shows **Project-Id-Version: 3.4** with **2011-12-08** POT/PO dates.  
  - `Plural-Forms: nplurals=2; plural= n==1 || n%10==1 ? 0 : 1;`.  
  - Old extraction path style (`../data/...in.h`, `../js/...`) reflects legacy build layout.
- **Dependencies:** Gettext plus historical GNOME Shell modules (notably older `telepathyClient`, old panel/user menu flows, older network/bluetooth UI stack).
- **Integration role:** Snapshot of translation state for legacy GNOME Shell; useful for historical comparison and terminology continuity.
- **Risks:**  
  - Likely drift versus modern msgids; direct reuse in newer trees will cause low match rates.  
  - Some legacy components/messages may no longer exist upstream.  
  - Placeholder/context tags still critical (`%s`, `%d`, `msgctxt`) for safe merge/porting.
- **Study notes:**  
  - Treat as a migration/reference source, not current baseline.  
  - Best used with `msgmerge` against modern POT to quantify obsolete vs reusable entries.

## FILE: `sources/desktop/gnome-shell/po/ml.po`
- **Purpose:** Malayalam (`Language: ml`) translation catalog for GNOME Shell around 2018.
- **Important symbols/configuration:**  
  - Dated to **2018-10-10** POT and **2018-10-26** revision.  
  - Declares `X-DamnedLies-Scope: partial` (explicitly partial coverage).  
  - `Plural-Forms: nplurals=2; plural=(n != 1);` and extensive format/context annotations.
- **Dependencies:** Same gettext/GNOME i18n pipeline; references span shell JS, C sources, portal helper, GDM, and `subprojects/gvc`.
- **Integration role:** Mid-era GNOME Shell localization with substantial coverage and many obsolete (`#~`) historical strings retained for translator context.
- **Risks:**  
  - Partial scope + obsolete backlog suggests uneven completeness.  
  - Metadata quality issue: `Language-Team: American English` is inconsistent with `Language: ml`.  
  - A few strings appear semantically suspect on quick scan; requires QA by native reviewer and UI validation.
- **Study notes:**  
  - Good candidate for cleanup pass: remove stale obsolete entries after merge, normalize metadata, then run format checks.  
  - Prioritize high-frequency UI paths (login, network auth, power/session dialogs) for translation QA.


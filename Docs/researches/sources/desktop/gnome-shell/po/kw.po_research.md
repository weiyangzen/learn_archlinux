# Research: sources/desktop/gnome-shell/po/kw.po

Source group: `group-010276-0463f281a0c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gnome-shell/po/kw.po`

- **Purpose:** Cornish (`kw`) localization catalog for GNOME Shell and related subprojects (extensions app/tool, gvc). Maps English UI/source strings (`msgid`) to Cornish `msgstr`.
- **Important symbols/config:**
  - PO header metadata is current-era (`POT-Creation-Date: 2026-05-14`, `PO-Revision-Date: 2026-05-18`), branch `main`.
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - Uses `msgctxt`, `msgid_plural` + `msgstr[0/1]`, and many `#, javascript-format` / `#, c-format` entries.
  - Contains translator comments and source references across `js/`, `src/`, `data/`, `subprojects/`.
- **Dependencies:** GNU gettext toolchain (`msgfmt`, runtime locale loading), GNOME Shell i18n plumbing, and source string stability across JS/C/XML schemas/UI files.
- **Integration role:** Central locale asset for shell UI text, notifications, settings labels, keybinding descriptions, auth dialogs, extension manager/tool CLI output.
- **Risks:**
  - Format-token safety (`%s`, `%d`, `%H:%M`, `%OB`) must remain exact; mistranslation can break runtime formatting.
  - Very broad coverage means upstream string churn can quickly create stale/untranslated entries.
  - Cross-domain reuse (shell + subprojects) increases regression surface if catalog is partially updated.
- **Study notes:**
  - This file looks actively maintained and near-complete.
  - Prioritize automated checks: `msgfmt --check --check-format`.
  - Track consistency of key GNOME terms (“Extensions”, “Overview”, “Power Off”) across shell and extensions subproject strings.

---

### FILE: `sources/desktop/gnome-shell/po/ky.po`

- **Purpose:** Kyrgyz (`ky`) GNOME Shell localization catalog from an older GNOME generation (3.6-era).
- **Important symbols/config:**
  - Header dates are 2012 (`POT-Creation-Date: 2012-09-22`, `PO-Revision-Date: 2012-09-24`).
  - `Plural-Forms: nplurals=1; plural=0;`
  - Contains many legacy paths (`../js/...`, `...xml.in.in.h`), fuzzy markers (`#, fuzzy`), and several empty `msgstr`.
- **Dependencies:** Same gettext/PO pipeline, but tied to old source-string set and old GNOME Shell architecture (e.g., historical `telepathyClient`, older menu/status structure).
- **Integration role:** Legacy translation snapshot; useful for historical comparison, fallback phrasing, or migration baseline, but not aligned with modern upstream catalog structure.
- **Risks:**
  - **Staleness:** significant mismatch with modern GNOME Shell strings and modules.
  - **Quality gaps:** untranslated entries, fuzzy entries, and at least one suspicious mapping (`msgid "System"` translated as “File system”).
  - **Plural handling risk:** single-form plural rule should be validated against current locale standards before reuse in modern catalogs.
  - **Format-string risk:** old `%`/`c-format` entries need strict validation if backported.
- **Study notes:**
  - Treat as archival/legacy data, not production-ready modern locale content.
  - If modernizing, run merge/update workflow (`msgmerge` with current POT), then resolve fuzzy/empty strings and revalidate placeholders with `msgfmt --check-format`.



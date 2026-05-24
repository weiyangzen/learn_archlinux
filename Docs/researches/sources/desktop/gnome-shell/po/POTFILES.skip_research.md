# Research: sources/desktop/gnome-shell/po/POTFILES.skip

Source group: `group-010249-fc6fbc2a8559`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-shell/po/LINGUAS`
- **Purpose:** Master list of enabled translation locales for GNOME Shell’s gettext build/install pipeline.
- **Important symbols/config:**
  - One locale per line (`ab`, `af`, `zh_CN`, `be@latin`, `uz@cyrillic`, etc.).
  - Includes script/region variants and legacy `@` modifiers.
- **Dependencies:** Consumed by gettext/meson translation rules and PO tooling (`msgfmt`, merge/update steps).
- **Integration role:** Defines which `.po` catalogs are considered part of the shipped i18n set.
- **Risks:**
  - `ug ` appears with trailing whitespace, which can cause subtle matching/tooling issues.
  - Locale list drift vs actual maintained `.po` files can produce build/install warnings.
- **Study notes:** Verify locale normalization policy (`@variant` vs BCP47-style) and whether whitespace is sanitized during build.

---

### `sources/desktop/gnome-shell/po/POTFILES.in`
- **Purpose:** Authoritative extraction manifest for translatable strings (`xgettext` input set).
- **Important symbols/config:**
  - Header explicitly requires alphabetical sort.
  - Covers XML/desktop/schema templates, JS UI code, C core, and subprojects (`extensions-app`, `extensions-tool`, `gvc`).
  - Contains maintenance note for submodule-backed file (`subprojects/gvc/gvc-mixer-control.c`).
- **Dependencies:** gettext extraction tooling plus checked-out submodules.
- **Integration role:** Controls what strings enter the POT; therefore governs translator workload and UI string completeness.
- **Risks:**
  - Missing files here means untranslated runtime text.
  - Stale paths after refactors silently drop strings.
  - Submodule absence breaks full extraction coverage.
- **Study notes:** Diff this file against source tree after major refactors; treat as CI-sensitive metadata.

---

### `sources/desktop/gnome-shell/po/POTFILES.skip`
- **Purpose:** Explicit exclusions from translation extraction.
- **Important symbols/config:** Small curated list (service template, init file, extension templates).
- **Dependencies:** Used alongside `POTFILES.in` by gettext pipeline.
- **Integration role:** Prevents noisy/duplicate/non-user-facing strings from entering POT.
- **Risks:**
  - Over-skipping can hide legitimate UI text.
  - Under-skipping increases translator churn on template/internal strings.
- **Study notes:** Revalidate skip reasons when template files gain user-visible strings.

---

### `sources/desktop/gnome-shell/po/ab.po`
- **Purpose:** Abkhazian translation catalog for GNOME Shell and related subprojects.
- **Important symbols/config:**
  - Header: `Language: ab`, `Plural-Forms: nplurals=2; plural=(n != 1);`, `X-DamnedLies-Scope: partial`.
  - Many `msgstr ""` entries (large untranslated surface).
  - Contains pluralized entries and context-marked entries (`msgctxt`).
  - Ends with `#, fuzzy` marker (state indicator).
- **Dependencies:** Must align with current POT generated from `POTFILES.in`.
- **Integration role:** Supplies runtime localized strings when locale `ab` is active.
- **Risks:**
  - Partial/empty translations degrade UX consistency.
  - Potential catalog staleness (`POT-Creation-Date: 2022-10-26`) vs current codebase.
  - Mixed old/new source references can signal outdated msgids.
- **Study notes:** Run `msgfmt --check` and compare against latest POT to quantify obsolete/fuzzy/untranslated counts.

---

### `sources/desktop/gnome-shell/po/af.po`
- **Purpose:** Afrikaans translation catalog.
- **Important symbols/config:**
  - Header shows older baseline (`POT-Creation-Date: 2019-01-16`, revision 2018) and `X-DamnedLies-Scope: partial`.
  - Contains active entries, `#, fuzzy` flags, and many obsolete `#~` historical strings.
  - Includes older path references (`js/viewSelector.js`, legacy components).
- **Dependencies:** gettext merge/update flow (`msgmerge`) needed to keep in sync.
- **Integration role:** Provides substantial localized coverage but appears behind current source layout.
- **Risks:**
  - Version drift likely causes obsolete translations and missing newer UI strings.
  - Fuzzy entries may ship low-confidence translations if not reviewed.
- **Study notes:** Prioritize a refresh pass: regenerate POT, `msgmerge`, then triage fuzzy/obsolete entries.

---

### `sources/desktop/gnome-shell/po/an.po`
- **Purpose:** Aragonese translation catalog.
- **Important symbols/config:**
  - Very old metadata (`POT-Creation-Date: 2015-07-23`), legacy bug tracker URL, intltool-era source refs (`.in.h`, `../` paths).
  - Includes current-style strings and many obsolete blocks `#~`.
  - Plural rules present (`nplurals=2; plural=(n != 1);`).
- **Dependencies:** Strongly dependent on migration from old extraction conventions to current gettext/meson layout.
- **Integration role:** Historical localization asset; likely low fidelity against modern GNOME Shell code.
- **Risks:**
  - High staleness risk and path mismatch with current `POTFILES.in`.
  - Large obsolete tail increases maintenance noise and merge complexity.
- **Study notes:** Treat as legacy catalog needing modernization cleanup before quality assessment (merge first, then translate).


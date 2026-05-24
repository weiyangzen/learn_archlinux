# Research: sources/desktop/xdg-desktop-portal-gnome/po/POTFILES.in

Source group: `group-017659-f9d2f3afb6b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/xdg-desktop-portal-gnome/po/LINGUAS`
- **Purpose:** Declares which locales are built/installed for GNOME portal translations.
- **Important symbols/config:** One language code per line (`ab`, `ar`, `be`, …, `zh_TW`); this is the authoritative locale allowlist.
- **Dependencies:** Consumed by GNU gettext/Autotools/Meson i18n steps together with `.po` files.
- **Integration role:** Controls which translation catalogs are compiled into `.mo` files and shipped.
- **Risks:** Locale can exist as `.po` but be ignored if missing here; stale/removed locales can silently persist in tree.
- **Study notes:** Use this file first when auditing “why translation X is/isn’t in package”.

### `sources/desktop/xdg-desktop-portal-gnome/po/POTFILES.in`
- **Purpose:** Enumerates source/UI files to extract translatable strings from.
- **Important symbols/config:** Mix of C (`src/*.c`), GtkBuilder UI (`src/*.ui`), and desktop template (`data/*.desktop.in.in`).
- **Dependencies:** Used by `xgettext`/gettext extraction pipeline to generate/update POT.
- **Integration role:** Defines translation surface for portal prompts (account sharing, screencast, screenshot, USB, remote desktop, etc.).
- **Risks:** Missing source path here means strings never reach translators; removed paths can leave stale msgids in locale files.
- **Study notes:** Compare this file against current `src/` when diagnosing untranslated new UI.

### `sources/desktop/xdg-desktop-portal-gnome/po/ab.po`
- **Purpose:** Abkhaz translation catalog.
- **Important symbols/config:** Very old header (`POT-Creation-Date: 2022-08-06`), plural rule `nplurals=2`.
- **Dependencies:** Standard gettext `.po` consumed into `.mo`.
- **Integration role:** Localizes portal dialogs for Abkhaz users.
- **Risks:** Large trailing `#, fuzzy` noise and many blank blocks indicate potential file hygiene/corruption issues; some strings are untranslated (e.g., dynamic launcher labels).
- **Study notes:** High-priority cleanup candidate before msgfmt validation and merge.

### `sources/desktop/xdg-desktop-portal-gnome/po/ar.po`
- **Purpose:** Arabic translation catalog.
- **Important symbols/config:** Updated in 2025; Arabic plural rule with `nplurals=6`; includes modern portal domains (USB/input capture/global shortcuts).
- **Dependencies:** Gettext with right-to-left locale handling at UI layer.
- **Integration role:** Full Arabic UX for permission dialogs.
- **Risks:** Contains many `#~` obsolete entries; can obscure active coverage during review.
- **Study notes:** Good reference for complete modern string set in a non-Latin locale.

### `sources/desktop/xdg-desktop-portal-gnome/po/be.po`
- **Purpose:** Belarusian translation catalog.
- **Important symbols/config:** Fresh metadata (`POT-Creation-Date: 2026-04-09`, revision 2026-05-13), plural `nplurals=3`.
- **Dependencies:** Gettext pipeline.
- **Integration role:** Up-to-date translation for current portal prompts.
- **Risks:** Large obsolete section (`#~`) from older wording/features; may hide regressions if not pruned.
- **Study notes:** Strong candidate as “current template parity” baseline.

### `sources/desktop/xdg-desktop-portal-gnome/po/bg.po`
- **Purpose:** Bulgarian translation catalog.
- **Important symbols/config:** 2026-updated headers; plural `nplurals=2`; translator comments provide wording rationale.
- **Dependencies:** Gettext + GNOME l10n tooling.
- **Integration role:** Covers modern permissions stack including USB and remote input capture.
- **Risks:** Obsolete entries accumulate over time; minor terminology consistency concerns only.
- **Study notes:** Useful for checking translator-intent comments in-context.

### `sources/desktop/xdg-desktop-portal-gnome/po/ca.po`
- **Purpose:** Catalan translation catalog.
- **Important symbols/config:** Current active strings plus extensive obsolete legacy block (older dynamic launcher errors, background/camera/location flows).
- **Dependencies:** Standard gettext.
- **Integration role:** Catalan localization for active portal UI.
- **Risks:** Very large `#~` history increases maintenance noise and merge conflict likelihood.
- **Study notes:** Good historical record of removed/changed portal capabilities.

### `sources/desktop/xdg-desktop-portal-gnome/po/cs.po`
- **Purpose:** Czech translation catalog.
- **Important symbols/config:** Updated through 2026; plural `nplurals=3`; includes full modern dialog set.
- **Dependencies:** Gettext toolchain.
- **Integration role:** Localized runtime permission dialogs.
- **Risks:** Obsolete entries present; no major structural issues visible.
- **Study notes:** Solid “healthy catalog” example with expected modern msgids.

### `sources/desktop/xdg-desktop-portal-gnome/po/da.po`
- **Purpose:** Danish translation catalog.
- **Important symbols/config:** 2026 metadata, plural `nplurals=2`; includes translator context notes for wording decisions.
- **Dependencies:** Gettext extraction/merge/compile.
- **Integration role:** Danish strings for all key portal interactions.
- **Risks:** Accumulated obsolete strings; otherwise structurally consistent.
- **Study notes:** Translator notes help understand semantic choices (`_Display` as noun).

### `sources/desktop/xdg-desktop-portal-gnome/po/de.po`
- **Purpose:** German translation catalog.
- **Important symbols/config:** Fresh 2026 headers; broad coverage including USB/input capture/global shortcuts.
- **Dependencies:** Gettext.
- **Integration role:** German UX for portal confirmations and selectors.
- **Risks:** Large obsolete block; review burden but low immediate functional risk.
- **Study notes:** Includes explicit comments about non-translatable symbolic icon string.

### `sources/desktop/xdg-desktop-portal-gnome/po/el.po`
- **Purpose:** Greek translation catalog.
- **Important symbols/config:** 2026 revision; plural `nplurals=2`; complete modern message set.
- **Dependencies:** Gettext.
- **Integration role:** Greek localization across permission dialogs.
- **Risks:** Old obsolete entries retained; one wording string includes unusual spacing around delay phrase.
- **Study notes:** Good parity with current template.

### `sources/desktop/xdg-desktop-portal-gnome/po/en_GB.po`
- **Purpose:** British English locale variant catalog.
- **Important symbols/config:** Mostly identity translations; useful for locale-specific punctuation/spelling overrides.
- **Dependencies:** Gettext, same as other locales.
- **Integration role:** Provides `en_GB` runtime catalog while preserving source-style wording.
- **Risks:** Because strings are mostly unchanged, drift from upstream source can go unnoticed without strict merge discipline.
- **Study notes:** Good control file for verifying msgid coverage without language barrier.

### `sources/desktop/xdg-desktop-portal-gnome/po/eo.po`
- **Purpose:** Esperanto translation catalog.
- **Important symbols/config:** 2025-era template snapshot; plural `nplurals=2`.
- **Dependencies:** Gettext.
- **Integration role:** Esperanto UI for portal prompts.
- **Risks:** Slightly older code-line references (`settings.c:335`) suggest potential lag behind latest POT.
- **Study notes:** Mostly complete for its template generation date.

### `sources/desktop/xdg-desktop-portal-gnome/po/es.po`
- **Purpose:** Spanish (Spain) translation catalog.
- **Important symbols/config:** Active strings updated to 2026; large fuzzy obsolete block at end.
- **Dependencies:** Gettext.
- **Integration role:** Spanish localization for current portal workflows.
- **Risks:** Many `#, fuzzy` obsolete entries indicate unresolved historical quality in archived strings; maintenance noise.
- **Study notes:** Active section looks current; obsolete section should be pruned periodically.

### `sources/desktop/xdg-desktop-portal-gnome/po/eu.po`
- **Purpose:** Basque translation catalog.
- **Important symbols/config:** 2026 revision but header formatting is slightly irregular (compact `msgstr` header, no explicit `Plural-Forms` shown).
- **Dependencies:** Gettext parser tolerates header strings but expects valid metadata.
- **Integration role:** Basque translations for modern portal strings.
- **Risks:** Header metadata quality may affect tooling behavior (plural handling/QA checks).
- **Study notes:** Validate with `msgfmt --check-header` in CI.

### `sources/desktop/xdg-desktop-portal-gnome/po/fa.po`
- **Purpose:** Persian translation catalog.
- **Important symbols/config:** 2026 revision; RTL locale; no visible `Plural-Forms` header in excerpt.
- **Dependencies:** Gettext + RTL UI rendering in GNOME stack.
- **Integration role:** Persian localization of all major permission dialogs.
- **Risks:** Missing/incorrect plural metadata can cause runtime pluralization issues.
- **Study notes:** Verify header completeness and bidi punctuation consistency.

### `sources/desktop/xdg-desktop-portal-gnome/po/fi.po`
- **Purpose:** Finnish translation catalog.
- **Important symbols/config:** 2026-updated, plural `nplurals=2`, modern full coverage.
- **Dependencies:** Gettext.
- **Integration role:** Finnish portal text across account/screen/USB/input modules.
- **Risks:** Typical obsolete backlog only.
- **Study notes:** Strong-quality, current locale file.

### `sources/desktop/xdg-desktop-portal-gnome/po/fil.po`
- **Purpose:** Filipino translation catalog.
- **Important symbols/config:** 2025 metadata; `Last-Translator` field is empty; includes newer modules like USB/input capture.
- **Dependencies:** Gettext.
- **Integration role:** Filipino runtime localization.
- **Risks:** Maintainer metadata incompleteness and potentially lower review traceability.
- **Study notes:** Good functional coverage; governance metadata should be tightened.

### `sources/desktop/xdg-desktop-portal-gnome/po/fr.po`
- **Purpose:** French translation catalog.
- **Important symbols/config:** 2026 revision; plural rule `nplurals=2; plural=(n > 1);`; complete modern set.
- **Dependencies:** Gettext.
- **Integration role:** French localization for all major portal interactions.
- **Risks:** Obsolete history retained; otherwise healthy.
- **Study notes:** Clean active translations and strong consistency.

### `sources/desktop/xdg-desktop-portal-gnome/po/fur.po`
- **Purpose:** Friulian translation catalog.
- **Important symbols/config:** Older snapshot (`POT-Creation-Date: 2024-02-29`), includes legacy `filechooser` and older screencast labels.
- **Dependencies:** Gettext.
- **Integration role:** Friulian strings for an older portal string set.
- **Risks:** Likely lagging behind current POT; may miss newer msgids (global shortcuts/USB variants depending on code version).
- **Study notes:** Prioritize `msgmerge` refresh against current template.

### `sources/desktop/xdg-desktop-portal-gnome/po/gl.po`
- **Purpose:** Galician translation catalog.
- **Important symbols/config:** 2026 metadata; includes full modern module coverage.
- **Dependencies:** Gettext + GNOME Damned Lies metadata fields (`X-DL-*`).
- **Integration role:** Galician portal localization.
- **Risks:** Minor textual quality issues possible; structurally solid.
- **Study notes:** Good example of DL-integrated translation metadata.

### `sources/desktop/xdg-desktop-portal-gnome/po/he.po`
- **Purpose:** Hebrew translation catalog.
- **Important symbols/config:** 2026 revision; plural `nplurals=4`; RTL locale.
- **Dependencies:** Gettext + RTL-capable UI toolkit.
- **Integration role:** Hebrew localization of permission and share dialogs.
- **Risks:** Some wording appears typo-prone in active strings; needs native QA pass.
- **Study notes:** Confirm keyboard accelerator placement in RTL context.

### `sources/desktop/xdg-desktop-portal-gnome/po/hi.po`
- **Purpose:** Hindi translation catalog.
- **Important symbols/config:** Older 2024 template; includes legacy `filechooser` and older screencast widget labels.
- **Dependencies:** Gettext.
- **Integration role:** Hindi localization for a partial/older portal set.
- **Risks:** Outdated relative to newer msgid set; likely missing newer strings/modules.
- **Study notes:** Needs rebase/merge to current POT before quality review.

### `sources/desktop/xdg-desktop-portal-gnome/po/hr.po`
- **Purpose:** Croatian translation catalog.
- **Important symbols/config:** Oldest among listed (`POT-Creation-Date: 2022-07-09`), includes background activity strings and old dialog wording.
- **Dependencies:** Gettext.
- **Integration role:** Croatian localization but likely for legacy portal state.
- **Risks:** High staleness risk, missing modern msgids, and terminology drift.
- **Study notes:** High-priority modernization candidate.

### `sources/desktop/xdg-desktop-portal-gnome/po/hu.po`
- **Purpose:** Hungarian translation catalog.
- **Important symbols/config:** 2026 update, plural `nplurals=2`, full modern coverage including USB and global shortcuts.
- **Dependencies:** Gettext.
- **Integration role:** Hungarian user-facing portal prompts.
- **Risks:** Low structural risk; routine obsolete-string management.
- **Study notes:** Reliable current locale for comparison.

### `sources/desktop/xdg-desktop-portal-gnome/po/ia.po`
- **Purpose:** Interlingua translation catalog.
- **Important symbols/config:** 2025-era file with Damned Lies metadata; includes core portal and USB flows.
- **Dependencies:** Gettext.
- **Integration role:** Interlingua localization support.
- **Risks:** May lag latest template additions; one active string punctuation/placeholder phrasing should be QA-checked.
- **Study notes:** Newer locale with good base coverage but needs periodic sync to avoid drift.


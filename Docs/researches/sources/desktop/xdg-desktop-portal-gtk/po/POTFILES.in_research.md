# Research: sources/desktop/xdg-desktop-portal-gtk/po/POTFILES.in

Source group: `group-017671-4ab25d32712c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/LINGUAS`
- **Purpose:** Declares the set of locales to build/install for `xdg-desktop-portal-gtk`.
- **Important symbols/config:** Plain language-code list (`be`, `bg`, …, `zh_TW`), including regional variants (`pt`/`pt_BR`, `zh_CN`/`zh_TW`, `en_GB`).
- **Dependencies & integration role:** Used by gettext/meson i18n flow to decide which `.po` files become compiled catalogs.
- **Risks & study notes:** Missing/extra locale entries cause missing translations or dead files; verify it stays in sync with actual `.po` inventory and release policy.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/POTFILES.in`
- **Purpose:** Source manifest for translatable strings extraction.
- **Important symbols/config:** Lists `.c`, `.ui`, and desktop template files; currently includes `access`, `accountdialog`, `appchooserdialog`, `dynamic-launcher`, `filechooser`, `settings`, `wallpaper*`.
- **Dependencies & integration role:** Consumed by gettext tooling (`xgettext`/meson i18n) to generate/update template (`.pot`) and merge into `.po`.
- **Risks & study notes:** If new source files are omitted, strings never enter translations; compare this list against live modules (some PO files reference older/extra modules like background/screencast/remotedesktop).

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/be.po`
- **Purpose:** Belarusian catalog mapping msgids→localized strings.
- **Important symbols/config:** Header includes plural rule `nplurals=3`; contains active strings plus many obsolete (`#~`) historical entries.
- **Dependencies & integration role:** Built via gettext, loaded at runtime for locale `be`.
- **Risks & study notes:** References many features not in current `POTFILES.in` snapshot; re-run `msgmerge` against latest POT and validate format placeholders/fuzzy status.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/bg.po`
- **Purpose:** Bulgarian translation catalog.
- **Important symbols/config:** Fresh metadata (`POT-Creation-Date`/`PO-Revision-Date` both 2024-12-17), plural rule `n != 1`.
- **Dependencies & integration role:** Standard gettext PO used for `bg` runtime UI strings.
- **Risks & study notes:** Coverage appears aligned to a newer, reduced string set (no active background/screencast blocks here); check consistency with template version used for release.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/ca.po`
- **Purpose:** Catalan translation catalog.
- **Important symbols/config:** Full string set including background/remotedesktop/screencast/screenshot; classic gettext headers.
- **Dependencies & integration role:** Compiled to MO for locale `ca`.
- **Risks & study notes:** PO revision date predates POT creation date; likely merged over time but needs freshness audit and placeholder QA.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/cs.po`
- **Purpose:** Czech translation catalog.
- **Important symbols/config:** Plural rule with 3 forms; includes obsolete legacy entries (`#~`) from older UX texts.
- **Dependencies & integration role:** Gettext runtime localization for `cs`.
- **Risks & study notes:** Mixed active + historical strings imply template churn; run `msgattrib --no-obsolete` for cleanliness checks and verify current coverage.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/da.po`
- **Purpose:** Danish translation catalog.
- **Important symbols/config:** Older revision (2020) with POT 2022; full older feature set still active in file.
- **Dependencies & integration role:** Gettext localization for `da`.
- **Risks & study notes:** Staleness risk; review newer source msgids and ensure no untranslated additions post-2022.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/de.po`
- **Purpose:** German translation catalog.
- **Important symbols/config:** Updated in 2023; many strings moved to obsolete block (`#~`) for background/screenshot/etc.
- **Dependencies & integration role:** Used for `de` locale runtime.
- **Risks & study notes:** Current active scope appears narrower than older POs; confirm whether feature strings were intentionally removed or accidentally dropped from POT extraction.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/en_GB.po`
- **Purpose:** British English variant catalog (normalization/terminology locale).
- **Important symbols/config:** Mostly identity translations; contains fuzzy obsolete entries in historical section.
- **Dependencies & integration role:** Locale override for `en_GB` when differing from base English.
- **Risks & study notes:** Fuzzy/obsolete markers suggest incomplete modernization; ensure style differences are intentional and not stale carryover.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/es.po`
- **Purpose:** Spanish translation catalog.
- **Important symbols/config:** Mature, broad coverage including remote/screencast/screenshot and background activity texts.
- **Dependencies & integration role:** Gettext runtime locale `es`.
- **Risks & study notes:** Last revision 2021 with POT 2022; potential lag for recent strings and naming consistency (“Software”).

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/fr.po`
- **Purpose:** French translation catalog.
- **Important symbols/config:** Many empty translations and `fuzzy` flags; several msgstr fields blank.
- **Dependencies & integration role:** Intended for `fr` locale, but quality/completeness currently low.
- **Risks & study notes:** High fallback-to-English risk; prioritize this file for completion and fuzzy resolution before release.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/gl.po`
- **Purpose:** Galician translation catalog.
- **Important symbols/config:** Updated 2023; broad message coverage, minimal unresolved markers.
- **Dependencies & integration role:** Runtime locale support for `gl`.
- **Risks & study notes:** Check phrasing consistency and a few potentially awkward translated strings around screencast/requesting app wording.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/he.po`
- **Purpose:** Hebrew translation catalog.
- **Important symbols/config:** Recent revision (2024); active set narrower, older remote/screenshot strings retained as obsolete only.
- **Dependencies & integration role:** Gettext catalog for RTL locale `he`.
- **Risks & study notes:** Ensure RTL UI rendering and accelerator keys are validated; confirm intended feature-scope reduction vs template.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/hi.po`
- **Purpose:** Hindi translation catalog.
- **Important symbols/config:** Fresh 2024 metadata; focused active set around currently extracted modules.
- **Dependencies & integration role:** Locale `hi` runtime translation.
- **Risks & study notes:** QA for terminology consistency and keyboard accelerators in Devanagari context.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/hr.po`
- **Purpose:** Croatian translation catalog.
- **Important symbols/config:** Older revision (2020), full feature set including remote/screenshot/background.
- **Dependencies & integration role:** Gettext runtime for `hr`.
- **Risks & study notes:** Aging catalog may miss newer msgids; run merge/update and recheck plural/grammar edge cases.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/hu.po`
- **Purpose:** Hungarian translation catalog.
- **Important symbols/config:** Very recent (2025), line refs differ (`desktop.in.in:3`, shifted source lines), plural rule `n != 1`.
- **Dependencies & integration role:** Likely aligned with newer upstream template; runtime locale `hu`.
- **Risks & study notes:** Version skew risk versus older sibling POs; useful as a reference for latest msgid set during synchronization.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/id.po`
- **Purpose:** Indonesian translation catalog.
- **Important symbols/config:** Revised 2024; active set narrowed, no active background/remote sections.
- **Dependencies & integration role:** Locale `id` gettext catalog.
- **Risks & study notes:** Confirm whether reduced coverage matches current product scope; check consistency of quoted terms for app names.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/ie.po`
- **Purpose:** Interlingue translation catalog.
- **Important symbols/config:** Newly added (2024), relatively complete and modern header metadata.
- **Dependencies & integration role:** Locale `ie` support through gettext.
- **Risks & study notes:** As newer locale, prioritize linguistic QA and accelerator collision checks.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/it.po`
- **Purpose:** Italian translation catalog.
- **Important symbols/config:** Broad legacy coverage; revision date 2020 with POT 2022.
- **Dependencies & integration role:** Runtime translation for `it`.
- **Risks & study notes:** Stale-risk catalog; verify newer strings and product naming are still correct.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/ja.po`
- **Purpose:** Japanese translation catalog.
- **Important symbols/config:** 2024 file with complete active strings for current subset; `Report-Msgid-Bugs-To` is blank.
- **Dependencies & integration role:** Locale `ja` gettext catalog.
- **Risks & study notes:** Fill metadata field for reporting consistency; review punctuation/quotes style consistency with GNOME JP conventions.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/ka.po`
- **Purpose:** Georgian translation catalog.
- **Important symbols/config:** 2022-era catalog with broad feature coverage and standard plural rule.
- **Dependencies & integration role:** Locale `ka` runtime localization.
- **Risks & study notes:** Older file; verify against modern POT and normalize metadata placeholders (`Language-Team` currently placeholder-like).

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/lt.po`
- **Purpose:** Lithuanian translation catalog.
- **Important symbols/config:** Includes one active `fuzzy` marker (`_Select`) and several obsolete historical entries.
- **Dependencies & integration role:** Gettext runtime for `lt`.
- **Risks & study notes:** Resolve active fuzzy translation first; then review stale strings and harmonize with latest template.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/meson.build`
- **Purpose:** Hooks gettext i18n setup into Meson build.
- **Important symbols/config:** `i18n.gettext(meson.project_name(), preset: 'glib')` selects GLib gettext conventions.
- **Dependencies & integration role:** Depends on Meson `i18n` module and gettext tools; drives PO compilation/install behavior.
- **Risks & study notes:** Minimal file but central to l10n build path; any preset/project-name mismatch breaks catalog domain lookup.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/nl.po`
- **Purpose:** Dutch translation catalog.
- **Important symbols/config:** Well-populated with broad feature strings; revision 2021.
- **Dependencies & integration role:** Runtime gettext for `nl`.
- **Risks & study notes:** Validate freshness vs newer POT and ensure GNOME Software naming remains intentional.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/oc.po`
- **Purpose:** Occitan translation catalog.
- **Important symbols/config:** Broad coverage, older revision (2022/early), no obvious active fuzzy markers shown.
- **Dependencies & integration role:** Locale `oc` catalog integration via gettext.
- **Risks & study notes:** Check for minor wording/unit issues (e.g., seconds-related translation semantics) and update against current POT.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/pl.po`
- **Purpose:** Polish translation catalog.
- **Important symbols/config:** Strong metadata, complex 3-form plural rule, includes dynamic launcher strings.
- **Dependencies & integration role:** Runtime localization for `pl`.
- **Risks & study notes:** Generally healthy; keep synchronized with current template and confirm UI shortcut markers remain unique.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/pt.po`
- **Purpose:** Portuguese (Portugal) translation catalog.
- **Important symbols/config:** 2024 update with additional translation-platform metadata (`X-DL-*` fields).
- **Dependencies & integration role:** Gettext runtime for `pt`.
- **Risks & study notes:** Active file omits several older feature blocks (now obsolete); verify intended feature coverage and maintain terminology consistency with pt_BR divergence.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/pt_BR.po`
- **Purpose:** Brazilian Portuguese translation catalog.
- **Important symbols/config:** Revised 2024; active subset plus large obsolete section of older strings.
- **Dependencies & integration role:** Locale-specific gettext catalog for `pt_BR`.
- **Risks & study notes:** Ensure app-name translation consistency (“Software” vs localized “Programas”) and keep in lockstep with `pt` where desired.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/ro.po`
- **Purpose:** Romanian translation catalog.
- **Important symbols/config:** 2024 metadata; plural-forms header contains a double semicolon (`...);;`).
- **Dependencies & integration role:** Runtime locale `ro`.
- **Risks & study notes:** Validate header parsing/tool compatibility for plural expression; otherwise coverage appears modern and focused.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/ru.po`
- **Purpose:** Russian translation catalog.
- **Important symbols/config:** Updated 2023; active current subset plus extensive obsolete historical strings.
- **Dependencies & integration role:** Gettext runtime for `ru`.
- **Risks & study notes:** Good completeness for active set; periodically prune obsolete entries to reduce maintenance noise.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/sk.po`
- **Purpose:** Slovak translation catalog.
- **Important symbols/config:** 3-form plural rule expressed in nonstandard index ordering style but valid for gettext.
- **Dependencies & integration role:** Locale `sk` translation at runtime.
- **Risks & study notes:** Older revision (2020) implies staleness risk; verify terminology and synchronization with latest POT.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/sl.po`
- **Purpose:** Slovenian translation catalog.
- **Important symbols/config:** 4-form plural rule, fresh 2024 revision.
- **Dependencies & integration role:** Gettext locale `sl`.
- **Risks & study notes:** One apparent typo in translated question (“Želie”); run linguistic QA pass plus accelerator conflict checks.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/sr.po`
- **Purpose:** Serbian translation catalog.
- **Important symbols/config:** Very old (2016), many empty `msgstr` and `fuzzy` markers.
- **Dependencies & integration role:** Intended locale `sr` support but currently incomplete quality.
- **Risks & study notes:** High priority for refresh/translation completion; likely substantial fallback-to-English behavior in runtime dialogs.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/sv.po`
- **Purpose:** Swedish translation catalog.
- **Important symbols/config:** Updated 2023, broad and mostly complete coverage including dynamic launcher and remote/screenshot strings.
- **Dependencies & integration role:** Runtime gettext catalog for `sv`.
- **Risks & study notes:** Low immediate risk; keep aligned with template and remove stale obsolete entries over time.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/tr.po`
- **Purpose:** Turkish translation catalog.
- **Important symbols/config:** Revised 2024; plural rule single form (`nplurals=1`) as expected for Turkish.
- **Dependencies & integration role:** Locale `tr` runtime localization.
- **Risks & study notes:** Appears complete for listed msgids; verify consistency of capitalization/style in UI verbs.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/uk.po`
- **Purpose:** Ukrainian translation catalog.
- **Important symbols/config:** 4-form plural rule, older revision (2020), broad feature coverage.
- **Dependencies & integration role:** Gettext localization for `uk`.
- **Risks & study notes:** Staleness risk vs newer templates; verify modern wording and any changed module scope.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/zh_CN.po`
- **Purpose:** Simplified Chinese translation catalog.
- **Important symbols/config:** Updated 2023; comprehensive coverage including background/remote/screenshot paths.
- **Dependencies & integration role:** Runtime locale `zh_CN`.
- **Risks & study notes:** Generally solid; verify consistency of “Software” naming and punctuation style in newer strings.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/po/zh_TW.po`
- **Purpose:** Traditional Chinese (Taiwan) translation catalog.
- **Important symbols/config:** Very recent (2025) with shifted source line refs and reduced active scope; many older strings in obsolete block.
- **Dependencies & integration role:** Locale `zh_TW` gettext catalog, likely aligned to newer upstream code snapshot.
- **Risks & study notes:** Version skew against many older locales is clear; use this file as a signal of latest msgid baseline and backport updates to lagging locales.


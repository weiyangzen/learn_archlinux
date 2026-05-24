# Research: sources/base-system/polkit/po/POTFILES.skip

Source group: `group-004334-05dbe3d7e4a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/polkit/po/ChangeLog`
- **Purpose:** Historical translation/change tracking file for `po/`.
- **Current state:** Empty in this snapshot.
- **Risk/Study note:** No local audit trail here; rely on VCS history for translator and string evolution.

## FILE: `sources/base-system/polkit/po/LINGUAS`
- **Purpose:** Declares which locale catalogs are built/installed.
- **Important config:** Alphabetized locale list (`cs` … `zh_TW`), including both `pt` and `pt_BR`.
- **Integration/Risk:** Drives gettext build scope; adding/removing locale here changes shipped translations.

## FILE: `sources/base-system/polkit/po/Makevars`
- **Purpose:** GNU gettext build/extraction policy for `po/`.
- **Important symbols:** `DOMAIN=polkit-1`, `XGETTEXT_OPTIONS` (includes context keywords), `USE_MSGCTXT=yes`, `PO_DEPENDS_ON_POT=no`, `DIST_DEPENDS_ON_UPDATE_PO=no`.
- **Dependencies/Role/Risk:** Tied to gettext tools (`xgettext/msgmerge/msginit`); disabling POT/PO auto-regen reduces churn but increases stale-translation risk if updates are not done manually.

## FILE: `sources/base-system/polkit/po/POTFILES.in`
- **Purpose:** Canonical list of source files scanned for translatable strings.
- **Important entries:** Policy XML templates plus CLI sources (`pkaction.c`, `pkcheck.c`, `pkexec.c`, `pkttyagent.c`).
- **Integration/Risk:** Directly controls msgid coverage; omissions here create untranslated UI even if code is marked for translation.

## FILE: `sources/base-system/polkit/po/POTFILES.skip`
- **Purpose:** Exclusion list for translation scanning.
- **Important entry:** `.pc` (patch metadata dir).
- **Integration/Risk:** Prevents noise from packaging artifacts; low risk unless overused and hides real translatable files.

## FILE: `sources/base-system/polkit/po/cs.po`
- **Purpose:** Czech translations for policy descriptions and CLI/help/error text.
- **Important symbols:** Modern references and `$(cmdline_short)` placeholders preserved.
- **Risk/Study note:** Looks current (2023 metadata); verify placeholder integrity during `msgfmt -c` and runtime prompt rendering.

## FILE: `sources/base-system/polkit/po/da.po`
- **Purpose:** Danish translation catalog.
- **Important symbols:** Legacy source refs (`../...in.h`), older msgid set using `$(program)` in pkexec strings.
- **Risk/Study note:** High staleness risk (2011 POT/2019 revision); likely missing newer strings and wording parity with current code.

## FILE: `sources/base-system/polkit/po/de.po`
- **Purpose:** German translation catalog.
- **Important symbols:** Current-style refs and `$(cmdline_short)` usage.
- **Risk/Study note:** Appears up-to-date (2023); good baseline locale for modern string coverage.

## FILE: `sources/base-system/polkit/po/hr.po`
- **Purpose:** Croatian translation catalog.
- **Important symbols:** Legacy refs and old pkexec placeholder style.
- **Risk/Study note:** Contains placeholder mutations in one Frobnicate string (`$(korisnik)`, `$(naredbeni_redak)`), which can break runtime substitution.

## FILE: `sources/base-system/polkit/po/hu.po`
- **Purpose:** Hungarian translation catalog.
- **Important symbols:** Legacy refs; older pkexec placeholder form.
- **Risk/Study note:** Likely behind current templates (2020); review for missing msgids and formatting drift in long help text.

## FILE: `sources/base-system/polkit/po/id.po`
- **Purpose:** Indonesian translation catalog.
- **Important symbols:** Legacy refs and older template lineage.
- **Risk/Study note:** Some stylistic inconsistency (partially untranslated option/help fragments); validate completeness and command help readability.

## FILE: `sources/base-system/polkit/po/it.po`
- **Purpose:** Italian translation catalog.
- **Important symbols:** Legacy refs, older pkexec message style (`$(program)`).
- **Risk/Study note:** Dated catalog (2018); probable gap versus latest msgids.

## FILE: `sources/base-system/polkit/po/ka.po`
- **Purpose:** Georgian translation catalog.
- **Important symbols:** Modern refs, but `Report-Msgid-Bugs-To` is empty; pkexec strings contain `$(cmdlne_short)` typo.
- **Risk/Study note:** Placeholder typo is a concrete runtime risk (token not expanded); prioritize correction.

## FILE: `sources/base-system/polkit/po/meson.build`
- **Purpose:** Meson integration point for gettext generation/install.
- **Important symbols:** `i18n.gettext(pk_api_name, data_dirs: data_dir, preset: 'glib')`.
- **Dependencies/Role/Risk:** Depends on parent-defined `pk_api_name`/`data_dir`; if those drift, translation domain resolution/install paths can break.

## FILE: `sources/base-system/polkit/po/nl.po`
- **Purpose:** Dutch translation catalog.
- **Important symbols:** Mixed modern refs but older pkexec token set (`$(program)`).
- **Risk/Study note:** Medium staleness risk (2022); check against latest POT for added/changed strings.

## FILE: `sources/base-system/polkit/po/nn.po`
- **Purpose:** Norwegian Nynorsk translation catalog.
- **Important symbols:** Legacy refs and old pkexec placeholder style.
- **Risk/Study note:** Dated (2020); verify it still covers all current CLI diagnostics/options.

## FILE: `sources/base-system/polkit/po/pl.po`
- **Purpose:** Polish translation catalog.
- **Important symbols:** Modern refs and `$(cmdline_short)` tokens.
- **Risk/Study note:** Appears current (2023) and likely high quality; good candidate for reference during sync.

## FILE: `sources/base-system/polkit/po/pt.po`
- **Purpose:** European Portuguese translation catalog.
- **Important symbols:** Legacy refs and older msgid lineage.
- **Risk/Study note:** Potentially stale (2018 POT, 2021 revision); verify against current POT for missing strings.

## FILE: `sources/base-system/polkit/po/pt_BR.po`
- **Purpose:** Brazilian Portuguese translation catalog.
- **Important symbols:** Legacy refs and older template style.
- **Risk/Study note:** Old base (2018); possible translation typos/consistency issues and missing newer msgids.

## FILE: `sources/base-system/polkit/po/ro.po`
- **Purpose:** Romanian translation catalog.
- **Important symbols:** Legacy refs; header fields like `Project-Id-Version`/bug URL are blank.
- **Risk/Study note:** Metadata incompleteness and older template lineage increase maintenance friction.

## FILE: `sources/base-system/polkit/po/ru.po`
- **Purpose:** Russian translation catalog.
- **Important symbols:** Modern refs, current pkexec token style.
- **Risk/Study note:** Recent (2023) and aligned with newer strings; low immediate risk.

## FILE: `sources/base-system/polkit/po/sk.po`
- **Purpose:** Slovak translation catalog.
- **Important symbols:** Legacy refs, old bug-report URL (bugs.freedesktop.org).
- **Risk/Study note:** Very old template base (2016); strong candidate for refresh/remerge.

## FILE: `sources/base-system/polkit/po/sv.po`
- **Purpose:** Swedish translation catalog.
- **Important symbols:** Modern refs and `$(cmdline_short)` usage.
- **Risk/Study note:** Recent (2023), likely aligned with active string set.

## FILE: `sources/base-system/polkit/po/tr.po`
- **Purpose:** Turkish translation catalog.
- **Important symbols:** Modern refs, Turkish plural rule `nplurals=1`.
- **Risk/Study note:** Recent and structurally current; review terminology consistency only.

## FILE: `sources/base-system/polkit/po/uk.po`
- **Purpose:** Ukrainian translation catalog.
- **Important symbols:** Legacy refs and old pkexec placeholder style (`$(program)`).
- **Risk/Study note:** 2020-era template; check for missing modern strings and minor punctuation issues.

## FILE: `sources/base-system/polkit/po/zh_CN.po`
- **Purpose:** Simplified Chinese translation catalog.
- **Important symbols:** Very old refs/line numbers; one empty translation (`BUS_NAME`).
- **Risk/Study note:** High staleness risk (2015), probable missing/obsolete msgids and untranslated token.

## FILE: `sources/base-system/polkit/po/zh_TW.po`
- **Purpose:** Traditional Chinese translation catalog.
- **Important symbols:** Legacy refs and old string variant (“Register the agent owner of BUS_NAME” lineage).
- **Risk/Study note:** Aged catalog (2017); likely needs remerge with current POT to catch drift.


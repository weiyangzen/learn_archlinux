# Research: sources/base-system/linux-pam/po/Linux-PAM.pot

Source group: `group-003763-d2ed54d45f08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/linux-pam/po/LINGUAS`
- **Purpose:** Canonical language list for Linux-PAM gettext builds; controls which locale catalogs are built/distributed.
- **Important config:** One locale code per line (`sr@latin`, `pt_BR`, `zh_CN`, etc.), including script/region variants.
- **Dependencies:** Consumed by gettext/autotools i18n workflow.
- **Integration role:** Acts as the enablement gate for all `.po` files in `po/`.
- **Risks:** If a locale is missing here, its `.po` is ignored; nonstandard tags may cause tooling inconsistency.
- **Study notes:** Compare this file against actual `.po` filenames to detect drift.

### `sources/base-system/linux-pam/po/Linux-PAM.pot`
- **Purpose:** Master translation template containing all translatable PAM user-facing strings.
- **Important symbols/config:** Header metadata (`Project-Id-Version: Linux-PAM 1.7.2`, `POT-Creation-Date: 2026-01-20`), `msgid/msgstr`, `msgid_plural`, source references (`#: libpam/...`), translator comments.
- **Dependencies:** Generated from `POTFILES.in` + source scanning (xgettext), then merged into language `.po` files.
- **Integration role:** Source of truth for auth prompts, account/policy warnings, SELinux context messages, CLI usage text.
- **Risks:** String changes here ripple across all locales; plural/context mistakes directly affect authentication UX clarity.
- **Study notes:** High-security impact strings are concentrated in `pam_unix`, `pam_faillock`, `pam_selinux`, `pam_lastlog`.

### `sources/base-system/linux-pam/po/POTFILES.in`
- **Purpose:** Enumerates source files to scan for translatable strings.
- **Important symbols/config:** Flat list of C sources across `libpam`, `libpam_misc`, `libpamc`, and many `modules/*`.
- **Dependencies:** Consumed by gettext extraction tooling to build/update `Linux-PAM.pot`.
- **Integration role:** Defines i18n coverage boundary for the whole project.
- **Risks:** Missing files silently drop strings from translation; stale paths break extraction completeness.
- **Study notes:** Coverage is broad, including both library API/error surfaces and module utilities.

### `sources/base-system/linux-pam/po/af.po`
- **Purpose:** Afrikaans catalog.
- **Important symbols/config:** `Language: af`, `Plural-Forms: nplurals=2; plural=(n != 1);`, many `#, fuzzy`.
- **Dependencies:** Synced against `Linux-PAM.pot`.
- **Integration role:** Localizes PAM runtime/admin messages when `af` locale is active.
- **Risks:** Largely untranslated (`msgstr ""`), with fuzzy/possibly incorrect reused strings (e.g., shorter/longer password lines).
- **Study notes:** Header dates are old; likely low-maintenance locale requiring refresh merge and review.

### `sources/base-system/linux-pam/po/am.po`
- **Purpose:** Amharic catalog.
- **Important symbols/config:** `Language: am`, plural formula `nplurals=2; plural=(n > 1);`, fuzzy entries.
- **Dependencies:** Template merge and translator upkeep.
- **Integration role:** Provides Amharic UI text for PAM prompts/errors.
- **Risks:** Very incomplete translations and repeated fuzzy mistranslations around password length/change strings.
- **Study notes:** Old revision metadata suggests backlog vs current POT.

### `sources/base-system/linux-pam/po/ar.po`
- **Purpose:** Arabic catalog with comparatively recent updates.
- **Important symbols/config:** `Language: ar`, 6-form plural rule, recent `PO-Revision-Date: 2025-09-03`, Weblate metadata.
- **Dependencies:** Strong plural handling required because Arabic uses many forms.
- **Integration role:** Full/partial Arabic localization across login/password/account flows.
- **Risks:** Mixed quality: some strings translated, many still empty/fuzzy; at least one formatting/content anomaly (`Current password` translation includes `%s`).
- **Study notes:** This file is active; prioritize QA on placeholders and fuzzy entries before release.

### `sources/base-system/linux-pam/po/as.po`
- **Purpose:** Assamese catalog.
- **Important symbols/config:** `Language: as`, 2-form plural, many fuzzy flags and older translator pipeline markers.
- **Dependencies:** Standard gettext merge flow.
- **Integration role:** Assamese-facing auth and account messaging.
- **Risks:** Partial completion; several high-impact auth strings remain fuzzy or stale.
- **Study notes:** Includes historical obsolete entries (`#~`), indicating long evolution and potential cleanup needs.

### `sources/base-system/linux-pam/po/az.po`
- **Purpose:** Azerbaijani catalog.
- **Important symbols/config:** `Language: az`, `Project-Id-Version: Linux-PAM 1.4.0`, older revision (2020).
- **Dependencies:** Needs periodic re-merge with current POT.
- **Integration role:** Azerbaijani localization for PAM interactions.
- **Risks:** Large untranslated surface despite some core strings translated; version metadata lags current POT.
- **Study notes:** Candidate for bulk msgmerge update + focused translation sprint.

### `sources/base-system/linux-pam/po/be.po`
- **Purpose:** Belarusian catalog.
- **Important symbols/config:** `Language: be`, `nplurals=4` header with expression that appears to yield only 3 indices.
- **Dependencies:** GNU gettext plural evaluation.
- **Integration role:** Belarusian output for PAM if locale selected.
- **Risks:** Nearly all strings untranslated; plural-form header looks internally inconsistent and warrants verification.
- **Study notes:** High technical debt locale; validate plural config before investing in content translation.

### `sources/base-system/linux-pam/po/bg.po`
- **Purpose:** Bulgarian catalog with strong coverage.
- **Important symbols/config:** `Language: bg`, recent-ish revision (2020), many translated entries across modules.
- **Dependencies:** Standard gettext.
- **Integration role:** Bulgarian localization likely usable for most common PAM paths.
- **Risks:** Remaining fuzzy markers indicate some stale strings after template updates.
- **Study notes:** Good baseline locale for checking intended translation style and terminology consistency.

### `sources/base-system/linux-pam/po/bn.po`
- **Purpose:** Bengali catalog.
- **Important symbols/config:** `Language: bn`, 2-form plural, many translated strings plus fuzzy/obsolete entries.
- **Dependencies:** msgmerge and plural correctness.
- **Integration role:** Bengali login/auth/policy messaging.
- **Risks:** Aging metadata (2012), residual fuzzy text, and mixed formatting artifacts (escaped/newline style inconsistencies).
- **Study notes:** Reasonable coverage but likely requires modern QA pass for current strings.

### `sources/base-system/linux-pam/po/bn_IN.po`
- **Purpose:** Bengali (India) variant catalog.
- **Important symbols/config:** `Language: bn_IN`, plural header appears missing trailing semicolon.
- **Dependencies:** Same source domain as `bn.po`, likely forked historical variant.
- **Integration role:** Region-specific Bengali translation option.
- **Risks:** Significant duplication with `bn.po`, old revision date, fuzzy strings, and potential header syntax issue.
- **Study notes:** Evaluate whether `bn`/`bn_IN` should be harmonized to reduce maintenance divergence.

### `sources/base-system/linux-pam/po/bs.po`
- **Purpose:** Bosnian catalog.
- **Important symbols/config:** `Language: bs`, 3-form plural rule, most `msgstr` empty.
- **Dependencies:** Gettext plural handling.
- **Integration role:** Intended Bosnian localization path.
- **Risks:** Extremely low completion means likely English fallback at runtime.
- **Study notes:** Needs foundational translation work before meaningful coverage exists.

### `sources/base-system/linux-pam/po/ca.po`
- **Purpose:** Catalan catalog with good maturity.
- **Important symbols/config:** `Language: ca`, recent revision (2021), pluralized and module-specific strings broadly translated.
- **Dependencies:** Active Weblate workflow indicated.
- **Integration role:** High-quality Catalan runtime text for PAM.
- **Risks:** Some fuzzy leftovers and potential template drift for newly introduced strings.
- **Study notes:** Good reference locale for complete translation patterns including SELinux and faillock wording.

### `sources/base-system/linux-pam/po/cs.po`
- **Purpose:** Czech catalog, actively maintained.
- **Important symbols/config:** `Language: cs`, correct 3-form plural rule, revision in 2023.
- **Dependencies:** Current gettext tooling and translator maintenance.
- **Integration role:** Broad Czech coverage of prompts/errors/admin notices.
- **Risks:** Minor fuzzy remnants still present.
- **Study notes:** Strong candidate for regression checks of placeholder/plural correctness.

### `sources/base-system/linux-pam/po/cy.po`
- **Purpose:** Welsh catalog.
- **Important symbols/config:** `Language: cy`, 4-form plural rule, but translations largely missing.
- **Dependencies:** Gettext plural indexing.
- **Integration role:** Placeholder locale entry with minimal practical runtime localization.
- **Risks:** Very low translation completeness; user-facing mix likely defaults to English.
- **Study notes:** Prioritize core auth strings first if reviving this locale.

### `sources/base-system/linux-pam/po/da.po`
- **Purpose:** Danish catalog with modern updates.
- **Important symbols/config:** `Language: da`, revision 2024, Poedit/Weblate-era metadata, broad translated coverage.
- **Dependencies:** Standard gettext path from POT.
- **Integration role:** Robust Danish localization across core PAM modules.
- **Risks:** A few fuzzy strings remain; some phrasing quality may need native review after upstream string changes.
- **Study notes:** Appears production-usable; focus maintenance on new POT deltas rather than full rewrite.


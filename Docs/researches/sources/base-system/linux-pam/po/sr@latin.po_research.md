# Research: sources/base-system/linux-pam/po/sr@latin.po

Source group: `group-003767-af8ad4bc605b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/linux-pam/po/pt_BR.po`
- **Purpose:** Brazilian Portuguese localization catalog for Linux-PAM user-facing prompts/errors.
- **Important symbols/configuration:** `Language: pt_BR`, `Plural-Forms: nplurals=2; plural=n > 1;`, `PO-Revision-Date: 2023-09-18`, one visible `#, fuzzy` (`"Your password is not expired."`).
- **Dependencies:** GNU gettext PO workflow; msgids sourced from PAM core and modules (`libpam/*`, `modules/pam_*`).
- **Integration role:** Provides runtime strings for authentication, password changes, SELinux prompts, faillock output, etc.
- **Risks:** Mostly complete, but fuzzy/outdated entries can mislead users; at least one wording appears semantically wrong (timeout line translated as time increasing).
- **Study notes:** Good baseline locale; prioritize fuzzy cleanup and spot-check security-critical phrases.

### `sources/base-system/linux-pam/po/ro.po`
- **Purpose:** Romanian localization for Linux-PAM messages.
- **Important symbols/configuration:** `Language: ro`, 3-form plural rule, `PO-Revision-Date: 2023-04-09`, visible fuzzy on `"Your password is not expired."`.
- **Dependencies:** gettext toolchain; synchronized msgids from PAM C sources.
- **Integration role:** Localizes account/auth/failure messaging, including complex pluralized faillock and lastlog strings.
- **Risks:** Small residual fuzziness; security context terminology should remain precise.
- **Study notes:** Coverage appears high; review fuzzy + consistency of terms for “authentication token” vs “credential”.

### `sources/base-system/linux-pam/po/ru.po`
- **Purpose:** Russian translation catalog for PAM.
- **Important symbols/configuration:** `Language: ru`, 3-form Slavic plural rule, `PO-Revision-Date: 2021-07-21`, several visible `fuzzy` markers.
- **Dependencies:** gettext; PAM module msgids.
- **Integration role:** Supplies Russian text for interactive prompts and diagnostics.
- **Risks:** Older revision and multiple fuzzy entries raise drift risk against 2026 POT; possible mixed legacy wording.
- **Study notes:** Rebase against current template and clear fuzzy flags, especially faillock table/header and password-expiry lines.

### `sources/base-system/linux-pam/po/si.po`
- **Purpose:** Sinhala localization file.
- **Important symbols/configuration:** `Language: si`, `Plural-Forms: nplurals=2; plural=(n != 1);`, `PO-Revision-Date: 2020-03-06`, many `fuzzy` and many empty `msgstr`.
- **Dependencies:** gettext + PAM source string updates.
- **Integration role:** Intended to localize PAM dialogs, but currently partial.
- **Risks:** High incompleteness; untranslated/fuzzy strings likely fall back to English unpredictably.
- **Study notes:** Treat as recovery locale: fill empty entries first, then resolve fuzzy with native review.

### `sources/base-system/linux-pam/po/sk.po`
- **Purpose:** Slovak translation for PAM.
- **Important symbols/configuration:** `Language: sk`, 3-form plural rule, `PO-Revision-Date: 2023-05-16`, mostly complete with visible fuzzy for `"Your password is not expired."`.
- **Dependencies:** gettext and PAM module message inventory.
- **Integration role:** Full-stack auth/account/session messaging for Slovak users.
- **Risks:** Low; mainly stale fuzzy residue.
- **Study notes:** Minor maintenance locale; run msgfmt checks and finalize fuzzy entries.

### `sources/base-system/linux-pam/po/sl.po`
- **Purpose:** Slovenian localization catalog.
- **Important symbols/configuration:** `Language: sl`, 4-form plural rule, `PO-Revision-Date: 2024-08-17`, very current, one visible fuzzy at password-expiry status.
- **Dependencies:** gettext; PAM source references.
- **Integration role:** High-quality localization path for PAM interactions.
- **Risks:** Minimal; fuzzy leftovers can still degrade trust in account-state messaging.
- **Study notes:** Strong locale quality; quick fuzzy sweep likely sufficient.

### `sources/base-system/linux-pam/po/sq.po`
- **Purpose:** Albanian translation file (largely unmaintained).
- **Important symbols/configuration:** `Language: sq`, `PO-Revision-Date: 2011-11-30`, many `msgstr ""` (mostly untranslated), stale translator metadata.
- **Dependencies:** gettext pipeline, PAM msgids.
- **Integration role:** Currently acts mostly as a placeholder locale with fallback behavior.
- **Risks:** Very high incompleteness; users will mostly see English.
- **Study notes:** Requires near-full translation refresh from current POT.

### `sources/base-system/linux-pam/po/sr.po`
- **Purpose:** Serbian (Cyrillic) PAM localization.
- **Important symbols/configuration:** `Language: sr`, 3-form plural rule, `PO-Revision-Date: 2014-11-16`, many fuzzy entries and some empty plural translations.
- **Dependencies:** gettext and current PAM message set.
- **Integration role:** Should provide localized auth prompts/errors, but quality is mixed.
- **Risks:** Old catalog with partial updates; fuzzy/blank lines in faillock/SELinux-related entries may degrade UX.
- **Study notes:** Needs modernization pass and completion of blank plural blocks.

### `sources/base-system/linux-pam/po/sr@latin.po`
- **Purpose:** Serbian Latin-script localization.
- **Important symbols/configuration:** `Language: sr@latin`, 3-form plural rule, `PO-Revision-Date: 2011-11-30`, many fuzzy markers and empty segments.
- **Dependencies:** gettext; PAM msgids shared with `sr.po`.
- **Integration role:** Parallel locale path for Latin-script Serbian environments.
- **Risks:** Similar to `sr.po`: stale + partial; risk of inconsistent script/terminology parity with Cyrillic variant.
- **Study notes:** Coordinate updates with `sr.po` to keep semantic parity across scripts.

### `sources/base-system/linux-pam/po/sv.po`
- **Purpose:** Swedish localization catalog.
- **Important symbols/configuration:** `Language: sv`, `PO-Revision-Date: 2025-12-02`, plural rule `n != 1`, mostly complete; visible fuzzy for `"Your password is not expired."`.
- **Dependencies:** gettext tooling and PAM source strings.
- **Integration role:** Mature Swedish runtime messaging for PAM.
- **Risks:** Low, mainly minor stale fuzzy residue.
- **Study notes:** High-maintenance quality locale; finalize fuzzy and keep synced with new POT updates.

### `sources/base-system/linux-pam/po/ta.po`
- **Purpose:** Tamil translation file.
- **Important symbols/configuration:** `Language: ta`, `PO-Revision-Date: 2020-03-06`, multiple fuzzy entries, several untranslated/blank newer strings.
- **Dependencies:** gettext + PAM module strings.
- **Integration role:** Localizes core auth/password/SELinux communication for Tamil users.
- **Risks:** Mixed-language wording (“password” retained in English in many lines) and incompleteness may reduce clarity.
- **Study notes:** Prioritize consistency (Tamil vs borrowed English terms) and fill blank security/account strings.

### `sources/base-system/linux-pam/po/te.po`
- **Purpose:** Telugu localization for PAM.
- **Important symbols/configuration:** `Language: te`, `PO-Revision-Date: 2013-04-30`, many fuzzy entries and multiple missing translations in newer msgids.
- **Dependencies:** gettext, PAM source references.
- **Integration role:** Intended Telugu UI/error coverage across PAM modules.
- **Risks:** Very stale; partial coverage likely causes fallback-heavy UX.
- **Study notes:** Needs substantial retranslation and modernization of older terminology.

### `sources/base-system/linux-pam/po/tg.po`
- **Purpose:** Tajik localization placeholder.
- **Important symbols/configuration:** `Language: tg`, `PO-Revision-Date: 2011-11-30`, almost entirely untranslated (`msgstr ""` broadly), a few fuzzy tail entries.
- **Dependencies:** gettext infrastructure and updated PAM POT.
- **Integration role:** Minimal practical localization today.
- **Risks:** Extremely high incompleteness; effectively English fallback.
- **Study notes:** Requires full translation project from scratch against current template.

### `sources/base-system/linux-pam/po/th.po`
- **Purpose:** Thai PAM localization file.
- **Important symbols/configuration:** `Language: th`, `Plural-Forms: nplurals=1; plural=0;`, `PO-Revision-Date: 2011-11-30`, mostly untranslated.
- **Dependencies:** gettext + PAM msgids.
- **Integration role:** Placeholder locale with very limited actual Thai content.
- **Risks:** Near-total untranslated catalog; inconsistent user experience and poor accessibility for Thai-only users.
- **Study notes:** Full translation refresh needed; plural handling is simple (single form), which simplifies completion.


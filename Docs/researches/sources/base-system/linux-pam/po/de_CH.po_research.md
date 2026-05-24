# Research: sources/base-system/linux-pam/po/de_CH.po

Source group: `group-003764-361b0767c00d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/linux-pam/po/de.po`
- **Purpose:** German localization catalog for Linux-PAM user prompts/errors across core library and modules.
- **Important symbols/config:** Standard PO header, `Language: de`, `Plural-Forms: nplurals=2; plural=n != 1;`, many `c-format` entries and pluralized `msgid_plural` blocks.
- **Dependencies:** GNU gettext PO tooling; msgids are sourced from `libpam`, `libpam_misc`, and PAM modules (`pam_unix`, `pam_faillock`, `pam_selinux`, etc.).
- **Integration role:** Provides runtime German strings for PAM conversations, CLI diagnostics, and module messages.
- **Risks/study notes:** Mostly complete, but has fuzzy/wrong mapping for `Your password is not expired.` (translated as “No password supplied” meaning). Obsolete `#~` entries indicate drift/history that can confuse maintenance.

## `sources/base-system/linux-pam/po/de_CH.po`
- **Purpose:** Swiss German locale catalog.
- **Important symbols/config:** `Language: de_CH`, plural rule for 2 forms; very old metadata (`PO-Revision-Date: 2011`) and placeholder translator fields.
- **Dependencies:** Same gettext/PAM msgid pipeline as other locales.
- **Integration role:** Intended de_CH variant, but currently mostly a template shell.
- **Risks/study notes:** Nearly all `msgstr` are empty, so runtime will mostly fall back to source language. Contains fuzzy leftovers copied from other locale text; needs full refresh.

## `sources/base-system/linux-pam/po/el.po`
- **Purpose:** Greek localization catalog.
- **Important symbols/config:** `Language: el`, 2-form plural rule, recent revision date (2026-02-01).
- **Dependencies:** gettext + PAM source msgids.
- **Integration role:** Supplies Greek strings where translated; otherwise fallback behavior.
- **Risks/study notes:** Partial coverage despite recent update (many empty entries in auth/system/error paths). Prioritize core auth prompts and `pam_strerror` completeness.

## `sources/base-system/linux-pam/po/eo.po`
- **Purpose:** Esperanto localization.
- **Important symbols/config:** `Language: eo`, 2-form plurals; mix of translated/untranslated/fuzzy entries.
- **Dependencies:** gettext with PAM module msgids and format placeholders.
- **Integration role:** Enables Esperanto UI text for PAM interactions.
- **Risks/study notes:** Mid-level completeness; notable fuzzy items (`unlock` plural and some password/mail strings). Untranslated security/account messages reduce operational clarity.

## `sources/base-system/linux-pam/po/es.po`
- **Purpose:** Spanish localization.
- **Important symbols/config:** `Language: es`, 2-form plural rule, broad translation coverage including plurals and `c-format`.
- **Dependencies:** gettext PO flow and PAM module string extraction.
- **Integration role:** High-coverage Spanish runtime output for login, policy, SELinux, and account-state messaging.
- **Risks/study notes:** Strong coverage overall; fuzzy entry for `Your password is not expired.` appears semantically wrong. Obsolete entries present but normal for history.

## `sources/base-system/linux-pam/po/et.po`
- **Purpose:** Estonian localization.
- **Important symbols/config:** `Language: et`, 2-form plurals; many `#, fuzzy` markers.
- **Dependencies:** gettext + PAM message catalog generation.
- **Integration role:** Partial Estonian translation for user-facing auth flows.
- **Risks/study notes:** Significant incompleteness and fuzzy drift (including mismatched current/new password lines). High chance of mixed-language runtime output.

## `sources/base-system/linux-pam/po/eu.po`
- **Purpose:** Basque localization.
- **Important symbols/config:** `Language: eu`, old revision (2012), 2-form plurals.
- **Dependencies:** gettext tooling and PAM msgids.
- **Integration role:** Intended Basque support, currently sparse.
- **Risks/study notes:** Large untranslated surface and stale metadata; several fuzzy password-policy lines reuse incorrect strings.

## `sources/base-system/linux-pam/po/fa.po`
- **Purpose:** Persian localization.
- **Important symbols/config:** `Language: fa`, `Plural-Forms: nplurals=1; plural=0;` (single plural form), very old revision (2011).
- **Dependencies:** gettext/PAM catalog pipeline with plural handling sensitive to locale rule.
- **Integration role:** Planned Persian support but mostly placeholder.
- **Risks/study notes:** Nearly all entries empty; only a few fuzzy inherited strings exist. This locale is effectively untranslated in current state.

## `sources/base-system/linux-pam/po/fi.po`
- **Purpose:** Finnish localization.
- **Important symbols/config:** `Language: fi`, 2-form plural rule, recent revision (2025-10-03), extensive complete translations.
- **Dependencies:** gettext + PAM source references with many format placeholders.
- **Integration role:** Production-grade Finnish text coverage across PAM core/modules.
- **Risks/study notes:** High quality overall; fuzzy `Your password is not expired.` is mistranslated (copied from “No password has been supplied.”).

## `sources/base-system/linux-pam/po/fr.po`
- **Purpose:** French localization.
- **Important symbols/config:** `Language: fr`, plural rule `n > 1`, broad translated coverage.
- **Dependencies:** gettext and PAM multi-module msgid set.
- **Integration role:** Comprehensive French runtime messaging for authentication/account/session/security contexts.
- **Risks/study notes:** Mostly solid; fuzzy wrong mapping for `Your password is not expired.` should be fixed.

## `sources/base-system/linux-pam/po/ga.po`
- **Purpose:** Irish localization.
- **Important symbols/config:** `Language: ga`, complex 5-form plural rule; plural blocks are populated.
- **Dependencies:** gettext plural engine correctness is critical here due multi-form Gaelic rules.
- **Integration role:** Good Irish coverage for interactive and diagnostic PAM strings.
- **Risks/study notes:** Generally complete; fuzzy stale line for `Your password is not expired.` likely incorrect carryover.

## `sources/base-system/linux-pam/po/gl.po`
- **Purpose:** Galician localization.
- **Important symbols/config:** `Language: gl`, old metadata (2011), almost all translations blank.
- **Dependencies:** gettext + PAM msgids.
- **Integration role:** Currently functions mostly as untranslated template.
- **Risks/study notes:** Extremely low coverage; high fallback-to-English behavior.

## `sources/base-system/linux-pam/po/gu.po`
- **Purpose:** Gujarati localization.
- **Important symbols/config:** `Language: gu`, 2-form plurals, many translated strings but frequent fuzzy markers and some empty plural entries.
- **Dependencies:** gettext formatting/plurals and PAM module message compatibility.
- **Integration role:** Provides partial Gujarati output for PAM workflows.
- **Risks/study notes:** Mixed quality; several fuzzy/legacy translations and missing plural `unlock` strings can cause awkward or incomplete runtime messages.

## `sources/base-system/linux-pam/po/he.po`
- **Purpose:** Hebrew localization.
- **Important symbols/config:** `Language: he`, 2-form plurals, mostly complete modernized translation set.
- **Dependencies:** gettext plus correct handling of RTL language and format placeholders.
- **Integration role:** Strong Hebrew coverage for PAM prompts/errors.
- **Risks/study notes:** `Usage:` line remains English; singular unlock plural form drops `%d` placeholder (`msgstr[0]`), which is a formatting/consistency risk. Fuzzy bad mapping on `Your password is not expired.`

## `sources/base-system/linux-pam/po/hi.po`
- **Purpose:** Hindi localization.
- **Important symbols/config:** `Language: hi`, 2-form plurals, substantial translation with many fuzzy lines and mixed English technical tokens.
- **Dependencies:** gettext plural/format correctness; PAM module msgids.
- **Integration role:** Partial Hindi support in authentication and account messaging.
- **Risks/study notes:** Multiple fuzzy/outdated mappings, missing unlock plural translations, and inconsistent terminology (`password` vs Hindi terms).

## `sources/base-system/linux-pam/po/hr.po`
- **Purpose:** Croatian localization.
- **Important symbols/config:** `Language: hr`, 3-form Slavic plural rule; broad completion with pluralized lines filled.
- **Dependencies:** gettext plural selection and `c-format` compatibility across PAM modules.
- **Integration role:** Near-complete Croatian output for PAM core and module text.
- **Risks/study notes:** Fuzzy `Your password is not expired.` mismatch remains. Also a semantic inversion risk: translation of `Security context %s has been assigned.` says “not assigned” (`nije dodijeljen`), likely incorrect and user-impacting.


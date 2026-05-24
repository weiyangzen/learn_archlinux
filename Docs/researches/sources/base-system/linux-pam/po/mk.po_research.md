# Research: sources/base-system/linux-pam/po/mk.po

Source group: `group-003766-8dda3a65aa5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/linux-pam/po/mk.po`
- **Purpose:** Macedonian localization catalog for Linux-PAM user-facing prompts/errors.
- **Important symbols/config:** `Language: mk`, plural rule `nplurals=2; plural=(n % 10 == 1 && n % 100 != 11) ? 0 : 1;`; many `c-format` strings and plural entries.
- **Dependencies:** GNU gettext toolchain; msgids originate from `libpam`, `libpam_misc`, and PAM modules (`pam_unix`, `pam_faillock`, `pam_selinux`, etc.).
- **Integration role:** Compiled into `.mo`; used at runtime to localize authentication/lockout/password-change messaging.
- **Risks:** Almost all `msgstr` are empty; several `fuzzy` entries are semantically wrong (e.g., “longer password” mapped to “shorter” translation); stale translation metadata vs new POT date.
- **Study notes:** Treat as near-untranslated; prioritize security-critical prompts and all fuzzy items first.

## `sources/base-system/linux-pam/po/ml.po`
- **Purpose:** Malayalam localization for PAM prompts and diagnostics.
- **Important symbols/config:** `Language: ml`, plural `nplurals=2; plural=(n != 1);`; significant `fuzzy` markers; has obsolete `#~` historical strings.
- **Dependencies:** gettext + Linux-PAM source msgids across core library and modules.
- **Integration role:** Provides localized interactive text during login/password/SELinux/mail/faillock flows.
- **Risks:** Mixed quality: many translated strings, but fuzzy and missing plural unlock strings remain; some prompt text appears reused incorrectly from “new password” to “current password”.
- **Study notes:** Focus review on fuzzy prompts, faillock plural forms, and untranslated SELinux/context strings.

## `sources/base-system/linux-pam/po/mn.po`
- **Purpose:** Mongolian localization catalog.
- **Important symbols/config:** `Language: mn`, plural `nplurals=2; plural=(n != 1);`; includes `fuzzy` on password-length/wait messages.
- **Dependencies:** gettext + PAM module msgid set.
- **Integration role:** Intended runtime translations for auth/account/password/session messages.
- **Risks:** Effectively untranslated (`msgstr` mostly empty); fuzzy leftovers indicate partial/old work.
- **Study notes:** Baseline translation pass is needed before polish; prioritize lockout, expiry, and password-policy strings.

## `sources/base-system/linux-pam/po/mr.po`
- **Purpose:** Marathi localization for Linux-PAM.
- **Important symbols/config:** `Language: mr`, plural `nplurals=2; plural=(n != 1);`; many `fuzzy` entries; includes `#~` obsolete strings.
- **Dependencies:** gettext and PAM msgids from multiple modules.
- **Integration role:** Localizes end-user auth flow and admin-facing CLI status text (`pam_faillock` usage/output).
- **Risks:** Broad coverage but uneven quality; untranslated plural unlock strings; fuzzy prompts can mislead users.
- **Study notes:** Validate fuzzy entries against current English semantics and fill remaining plural/message gaps.

## `sources/base-system/linux-pam/po/ms.po`
- **Purpose:** Malay localization catalog.
- **Important symbols/config:** `Language: ms`, plural `nplurals=1; plural=0`; many entries flagged `fuzzy`.
- **Dependencies:** gettext + PAM source references.
- **Integration role:** Runtime localization layer for PAM conversations and module diagnostics.
- **Risks:** Mostly untranslated; several fuzzy password prompts still mapped to legacy “UNIX password” wording; potential user confusion in password change dialogs.
- **Study notes:** Prioritize replacing fuzzy prompt family (`Current/New/Retype`) and core error strings.

## `sources/base-system/linux-pam/po/my.po`
- **Purpose:** Burmese localization catalog.
- **Important symbols/config:** `Language: my`, plural `nplurals=1; plural=0`; many `c-format`/plural msgids.
- **Dependencies:** gettext + full PAM message surface.
- **Integration role:** Intended localization for login/password lifecycle and security notices.
- **Risks:** Nearly all translations missing; a few fuzzy entries present with probable semantic drift.
- **Study notes:** Start with complete translation coverage; then resolve fuzzy password-policy lines.

## `sources/base-system/linux-pam/po/nb.po`
- **Purpose:** Norwegian Bokmål translation, relatively mature.
- **Important symbols/config:** `Language: nb`, plural `nplurals=2; plural=n != 1;`; Weblate-managed metadata; some `fuzzy` markers on newer/changed strings.
- **Dependencies:** gettext + PAM core/module message catalog.
- **Integration role:** High-coverage runtime localization for PAM and related helper output.
- **Risks:** Mostly strong, but fuzzy lines (e.g., updated `pam_faillock` usage/header, “password not expired”) may ship stale phrasing.
- **Study notes:** Low-effort maintenance pass: clear remaining fuzzy flags and revalidate changed upstream msgids.

## `sources/base-system/linux-pam/po/ne.po`
- **Purpose:** Nepali localization catalog.
- **Important symbols/config:** `Language: ne`, plural `nplurals=2; plural=(n != 1);`; mostly blank `msgstr`.
- **Dependencies:** gettext and Linux-PAM message sources.
- **Integration role:** Placeholder for Nepali runtime localization.
- **Risks:** Effectively untranslated; fuzzy remnants for password policy lines.
- **Study notes:** Requires full translation bootstrap; prioritize authentication and lockout messaging first.

## `sources/base-system/linux-pam/po/nl.po`
- **Purpose:** Dutch translation with broad coverage.
- **Important symbols/config:** `Language: nl`, plural `nplurals=2; plural=n != 1;`; Weblate metadata; limited fuzzy markers on updated strings.
- **Dependencies:** gettext + PAM core/module strings.
- **Integration role:** Production-grade localization for user and admin-visible PAM output.
- **Risks:** Small set of fuzzy entries can hide outdated text (notably updated faillock usage/header and “password not expired”).
- **Study notes:** Mainly upkeep, not initial translation; resolve fuzzy statuses and verify consistency in security terminology.

## `sources/base-system/linux-pam/po/nn.po`
- **Purpose:** Norwegian Nynorsk localization, generally high coverage.
- **Important symbols/config:** `Language: nn`, plural `nplurals=2; plural=n != 1;`; recent Weblate activity.
- **Dependencies:** gettext + PAM msgids.
- **Integration role:** Localized runtime prompts across authentication/account flows.
- **Risks:** Some fuzzy entries remain; one visible semantic issue: “You must choose a longer password.” translated same as shorter-password wording.
- **Study notes:** Targeted correctness audit on password-policy lines and remaining fuzzy items.

## `sources/base-system/linux-pam/po/or.po`
- **Purpose:** Odia localization with strong coverage.
- **Important symbols/config:** `Language: or`, plural `nplurals=2; plural=n != 1;`; Weblate-era updates; some fuzzy lines.
- **Dependencies:** gettext + multi-module PAM message set.
- **Integration role:** Localizes interactive login/password/SELinux/faillock flows.
- **Risks:** Most content translated, but some plural unlock strings are still empty and certain recently changed msgids remain fuzzy.
- **Study notes:** Fill missing plural unlock forms and refresh fuzzy lines tied to updated CLI usage text.

## `sources/base-system/linux-pam/po/pa.po`
- **Purpose:** Punjabi localization, high completeness.
- **Important symbols/config:** `Language: pa`, plural `nplurals=2; plural=(n != 1);`; modern Weblate metadata.
- **Dependencies:** gettext + PAM modules.
- **Integration role:** Provides Punjabi text for auth conversations, policy failures, and status output.
- **Risks:** Mostly solid; remaining fuzzy marker(s) suggest at least one changed msgid not fully reconciled.
- **Study notes:** Quick fuzzy cleanup and spot-check for consistency of “login/authentication/password” terminology.

## `sources/base-system/linux-pam/po/pl.po`
- **Purpose:** Polish localization, mature and detailed (including 3-form plural handling).
- **Important symbols/config:** `Language: pl`, plural `nplurals=3; ...`; high-quality pluralized translations and localized date format string.
- **Dependencies:** gettext + PAM core/module references.
- **Integration role:** Near-production-complete localization for broad PAM message surface.
- **Risks:** Limited to a few fuzzy leftovers (e.g., “password not expired”) and potential drift when upstream strings change.
- **Study notes:** Maintenance mode: clear fuzzy markers and run `msgfmt --check` for plural/format validation.

## `sources/base-system/linux-pam/po/pt.po`
- **Purpose:** Portuguese localization with broad coverage.
- **Important symbols/config:** `Language: pt`, plural `nplurals=2; plural=(n != 1);`; has several fuzzy markers on changed msgids.
- **Dependencies:** gettext + Linux-PAM source catalogs.
- **Integration role:** Runtime localization for PAM UI/diagnostic strings across modules.
- **Risks:** Mostly translated, but fuzzy entries and minor phrasing inconsistencies (“senha” vs “palavra-passe”) may reduce consistency.
- **Study notes:** Reconcile terminology style and clear fuzzy statuses for updated faillock/mail/password-expiry lines.


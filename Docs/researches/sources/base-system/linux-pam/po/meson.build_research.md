# Research: sources/base-system/linux-pam/po/meson.build

Source group: `group-003765-039a9137ba7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/linux-pam/po/hu.po`
- **Purpose:** Hungarian localization catalog for Linux-PAM user-facing prompts/errors across core `libpam` and many modules (`pam_unix`, `pam_faillock`, `pam_selinux`, etc.).
- **Important symbols/config:** Standard PO header (`Language: hu`, `Plural-Forms: nplurals=2; plural=n != 1;`), many `c-format` entries, plural pairs via `msgid_plural`, translator comments for context-sensitive strings.
- **Dependencies:** Consumes msgids extracted from PAM C sources; loaded through gettext runtime in PAM-linked binaries.
- **Integration role:** Provides full-ish Hungarian UX for authentication prompts, account status, login failure messaging.
- **Risks:** Contains `#, fuzzy` entries (e.g., “Your password is not expired.”) and obsolete/fuzzy historical strings, which can yield incorrect or stale translations.
- **Study notes:** Compare fuzzy entries against current POT; verify placeholder fidelity (`%s`, `%d`, `%ld`) and terminology consistency for security-critical prompts.

## `sources/base-system/linux-pam/po/ia.po`
- **Purpose:** Interlingua localization catalog for Linux-PAM.
- **Important symbols/config:** Header is old (`PO-Revision-Date: 2012`), `Plural-Forms: nplurals=2; plural=(n != 1);`; many entries marked `fuzzy`; several plural msgstr blocks are empty.
- **Dependencies:** Same gettext/PAM msgid extraction pipeline.
- **Integration role:** Partial translation coverage for PAM runtime messages.
- **Risks:** High incompleteness: empty translations and fuzzy mappings can cause fallback to English or misleading text.
- **Study notes:** Prioritize untranslated plural entries and fuzzy auth/account strings; likely needs full refresh against current POT.

## `sources/base-system/linux-pam/po/id.po`
- **Purpose:** Indonesian localization catalog.
- **Important symbols/config:** `Plural-Forms: nplurals=1; plural=0;` (single plural form language), recent revision (`2024`), broad translation coverage, limited fuzzy leftovers.
- **Dependencies:** Gettext runtime with PAM modules.
- **Integration role:** Near-complete Indonesian message set for login/password/account flows.
- **Risks:** A few fuzzy/outdated mappings remain (notably around password-expiry-negative case).
- **Study notes:** Validate wording consistency (`kata sandi`, `log masuk`) and ensure remaining fuzzy entries are resolved.

## `sources/base-system/linux-pam/po/is.po`
- **Purpose:** Icelandic localization file placeholder/legacy catalog.
- **Important symbols/config:** Almost all `msgstr` are empty; old metadata (`2011`); few fuzzy strings with Icelandic text.
- **Dependencies:** Standard gettext linkage.
- **Integration role:** Effectively minimal; mostly falls back to English at runtime.
- **Risks:** Very low localization completeness; user-facing inconsistency likely.
- **Study notes:** Treat as backlog language: either complete translation pass or explicitly deprioritize in release QA.

## `sources/base-system/linux-pam/po/it.po`
- **Purpose:** Italian localization catalog.
- **Important symbols/config:** Recent header (`2025`), `Plural-Forms: nplurals=2; plural=n != 1;`, broad complete coverage, includes obsolete historical strings.
- **Dependencies:** Gettext + PAM module message extraction.
- **Integration role:** Strong Italian coverage across core auth/account/session messaging.
- **Risks:** One visible fuzzy for “Your password is not expired.”; possible minor grammar issues in some translated usage/help lines.
- **Study notes:** Run msgfmt checks and manual review for fuzzy entries and CLI help formatting alignment.

## `sources/base-system/linux-pam/po/ja.po`
- **Purpose:** Japanese localization catalog.
- **Important symbols/config:** `Plural-Forms: nplurals=1; plural=0;`, recent revision (`2024`), rich complete coverage with formatted date/localized host/terminal fragments.
- **Dependencies:** Same gettext runtime flow.
- **Integration role:** Full Japanese user experience for PAM auth and module diagnostics.
- **Risks:** Fuzzy marker remains on one password-expiry-negative string; mixed full-width/ASCII punctuation choices may affect style consistency.
- **Study notes:** Verify tone consistency for imperative prompts and reconcile remaining fuzzy translations.

## `sources/base-system/linux-pam/po/ka.po`
- **Purpose:** Georgian localization catalog.
- **Important symbols/config:** Recent revision (`2025`), `Plural-Forms: nplurals=1; plural=0;`, broad translation coverage.
- **Dependencies:** Gettext/PAM pipeline.
- **Integration role:** High-coverage Georgian UI for login, password management, SELinux and faillock messages.
- **Risks:** At least one fuzzy mapping (password not expired), plus possible typo in one msgid translation context (`pam_set_tem()` typo appears in translation text).
- **Study notes:** Audit technical strings for function-name fidelity and fuzzy cleanup.

## `sources/base-system/linux-pam/po/kk.po`
- **Purpose:** Kazakh localization catalog.
- **Important symbols/config:** `Plural-Forms: nplurals=1; plural=0;`, revision `2022`, mostly complete translation.
- **Dependencies:** Gettext integration with PAM.
- **Integration role:** Provides Kazakh prompts/errors across modules.
- **Risks:** Apparently incorrect translations for generic “New password:”/“Retype new password:” (contain extra “үшін” context artifact), and fuzzy leftover for password-expiry-negative string.
- **Study notes:** Prioritize semantic correctness for password prompts (high UX/security sensitivity).

## `sources/base-system/linux-pam/po/km.po`
- **Purpose:** Khmer localization catalog.
- **Important symbols/config:** Very old (`2011`), many `fuzzy` entries and many untranslated msgstrs.
- **Dependencies:** Standard gettext path.
- **Integration role:** Partial Khmer support; significant fallback behavior expected.
- **Risks:** High incompleteness and mistranslation risk, especially in auth prompts and account-state messaging.
- **Study notes:** Needs systematic refresh from POT; start with interactive prompts and lockout messages.

## `sources/base-system/linux-pam/po/kn.po`
- **Purpose:** Kannada localization catalog.
- **Important symbols/config:** Old revision (`2013`), `nplurals=1`, many translated entries but numerous fuzzy markers and some empty plural translations.
- **Dependencies:** gettext + PAM message extraction.
- **Integration role:** Medium coverage Kannada support.
- **Risks:** Fuzzy critical strings (password lifecycle, account lock), inconsistent spacing in `%s` prompt strings (e.g., `%sಗುಪ್ತಪದ`).
- **Study notes:** Review formatting/whitespace around placeholders and fill missing plural lockout messages.

## `sources/base-system/linux-pam/po/ko.po`
- **Purpose:** Korean localization catalog.
- **Important symbols/config:** Recent (`2024`), `nplurals=1`, extensive coverage with naturalized terminology.
- **Dependencies:** Gettext runtime in PAM/libpam.
- **Integration role:** High-quality Korean messages across authentication and policy modules.
- **Risks:** One fuzzy entry persists (“Your password is not expired.”), plus minor typo in translated diagnostic (“pam_set_item() 실패에 실패함”).
- **Study notes:** Clean fuzzy/typo issues; otherwise appears production-grade.

## `sources/base-system/linux-pam/po/kw_GB.po`
- **Purpose:** Cornish (UK) locale catalog scaffold.
- **Important symbols/config:** Header includes `Plural-Forms: nplurals=4 ...`; essentially all msgstr empty.
- **Dependencies:** gettext infrastructure; plural rule support is defined but unused due to missing translations.
- **Integration role:** Placeholder locale with no practical translation coverage.
- **Risks:** Full fallback to source English; potential false sense of locale support.
- **Study notes:** Decide whether to maintain as template-only or recruit translation completion.

## `sources/base-system/linux-pam/po/ky.po`
- **Purpose:** Kyrgyz localization catalog (legacy/mostly empty).
- **Important symbols/config:** Old metadata (`2011`), almost all msgstr empty, a few fuzzy translations only.
- **Dependencies:** Standard gettext/PAM.
- **Integration role:** Minimal effective localization.
- **Risks:** Near-total untranslated runtime strings; fuzzy leftovers may be misleading.
- **Study notes:** Similar to `is/kw_GB`: requires full translation effort to be user-meaningful.

## `sources/base-system/linux-pam/po/lt.po`
- **Purpose:** Lithuanian localization catalog (mostly unfilled).
- **Important symbols/config:** Plural rule defined for 3 forms; msgstr entries largely empty; old revision.
- **Dependencies:** gettext plural handling and PAM message keys.
- **Integration role:** Structural placeholder with little runtime localization.
- **Risks:** Missing plural translations for lockout/password expiry can degrade UX clarity.
- **Study notes:** If enabling Lithuanian support, plural-heavy strings should be first validation target.

## `sources/base-system/linux-pam/po/lv.po`
- **Purpose:** Latvian localization catalog (mostly unfilled).
- **Important symbols/config:** 3-form plural rule present; most msgstr empty; old metadata.
- **Dependencies:** gettext + PAM catalogs.
- **Integration role:** Placeholder rather than active translation.
- **Risks:** Translation coverage too low for reliable localized auth flows.
- **Study notes:** Same remediation pattern as `lt.po`: fill core prompts/errors and plural lockout messages first.

## `sources/base-system/linux-pam/po/meson.build`
- **Purpose:** Meson i18n build wiring for Linux-PAM PO processing.
- **Important symbols/config:**  
  - Guard: skip `po/` subdir when `gettext` not found and `i18n` option doesn’t require it.  
  - `i18n.gettext(meson.project_name(), preset: 'glib', data_dirs: '.', args: [...])`  
  - Metadata args set copyright holder, bug URL, and package version (`1.7.2`).
- **Dependencies:** Meson `i18n` module and native `gettext` tooling.
- **Integration role:** Central hook that generates/maintains gettext artifacts and embeds project metadata into POT/PO workflow.
- **Risks:** Hardcoded `--package-version=1.7.2` can drift from actual project version if not synchronized; missing gettext silently disables translation build path when optional.
- **Study notes:** Check where `i18n` option is defined and whether version should be derived from Meson project version to avoid metadata skew.


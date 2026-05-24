# Research: sources/base-system/linux-pam/po/zh_TW.po

Source group: `group-003768-73017f3b8249`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [tr.po](/home/sansha/Github/learn_archlinux/sources/base-system/linux-pam/po/tr.po)
- **Purpose:** Turkish gettext catalog for Linux-PAM user-facing prompts/errors across core `libpam` and PAM modules.
- **Important symbols/config:** Header uses `Plural-Forms: nplurals=2; plural=(n>1);`; many `c-format` strings (`%s`, `%d`, `%u`, `%ld`) and plural pairs (`msgid`/`msgid_plural`).
- **Dependencies:** Bound to msgids extracted from files like `libpam/pam_strerror.c`, `libpam/pam_get_authtok.c`, `modules/pam_faillock/*`, `modules/pam_unix/*`.
- **Integration role:** Loaded by gettext at runtime for Turkish locale; directly affects authentication UX and operator diagnostics.
- **Risks:** One visible `#, fuzzy` at `pam_unix_passwd.c:703` with mismatched meaning (`"Your password is not expired."` mapped to translation of “No password supplied”); stale `PO-Revision-Date` (2022) vs POT 2026.
- **Study notes:** Prioritize fuzzy cleanup and `msgfmt --check-format`; re-review security/account-state strings for semantic accuracy.

### FILE: [uk.po](/home/sansha/Github/learn_archlinux/sources/base-system/linux-pam/po/uk.po)
- **Purpose:** Ukrainian localization for the same Linux-PAM message surface.
- **Important symbols/config:** `Plural-Forms` has 3-form Slavic rule; pluralized lockout/login-attempt messages are fully represented.
- **Dependencies:** Same msgid set from PAM core/module sources; relies on stable placeholder ordering in `c-format` entries.
- **Integration role:** Provides localized auth prompts, lockout messaging, and password-policy feedback for `uk` users/admins.
- **Risks:** Contains a `#, fuzzy` at `pam_unix_passwd.c:703` with incorrect carryover text; otherwise appears broadly complete in this snapshot.
- **Study notes:** Validate fuzzy entries first, then run consistency checks for terminology (`розпізнавання`/credentials wording) across auth/token errors.

### FILE: [ur.po](/home/sansha/Github/learn_archlinux/sources/base-system/linux-pam/po/ur.po)
- **Purpose:** Urdu catalog scaffold for Linux-PAM.
- **Important symbols/config:** Header defines `Plural-Forms: nplurals=2; plural=(n != 1);`; many entries retain empty `msgstr`.
- **Dependencies:** Same upstream PAM msgids; format placeholders remain in source strings and must be preserved in translations.
- **Integration role:** Currently functions mostly as untranslated fallback dataset rather than usable Urdu localization.
- **Risks:** Very high untranslated coverage; several `fuzzy` markers (including password length/wait strings) risk wrong semantics if shipped.
- **Study notes:** Treat as backlog locale: fill critical auth-path strings first (`Password`, expiry/lockout/account state), then full pass with `msgfmt` and fuzzy resolution.

### FILE: [vi.po](/home/sansha/Github/learn_archlinux/sources/base-system/linux-pam/po/vi.po)
- **Purpose:** Vietnamese localization for PAM prompts/errors.
- **Important symbols/config:** `Plural-Forms: nplurals=1; plural=0;`; numerous `fuzzy` flags and mixed translation quality.
- **Dependencies:** Same PAM source references; strong dependency on correct `%` placeholder retention in `c-format` lines.
- **Integration role:** Provides partial Vietnamese UX but with uneven reliability for security/account policy strings.
- **Risks:** Multiple fuzzy/misaligned lines (e.g., current/new password prompts, lockout usage strings), some awkward or mistranslated technical phrases.
- **Study notes:** Run targeted QA on high-impact flows (`pam_unix`, `pam_faillock`, `pam_selinux`); normalize terminology and punctuation; verify all format specifiers.

### FILE: [yo.po](/home/sansha/Github/learn_archlinux/sources/base-system/linux-pam/po/yo.po)
- **Purpose:** Yoruba translation template for Linux-PAM.
- **Important symbols/config:** Header present (`nplurals=2`) but almost all `msgstr` entries are empty.
- **Dependencies:** Same gettext/PAM msgid pipeline; all runtime strings currently depend on fallback behavior.
- **Integration role:** Essentially non-functional as localization in current state; likely falls back to English at runtime.
- **Risks:** Near-total untranslated state plus some fuzzy leftovers for password-policy lines; poor usability for Yoruba users.
- **Study notes:** Bootstrap locale by translating auth-critical subset first, then complete module-by-module; enforce `msgfmt --check`.

### FILE: [zh_CN.po](/home/sansha/Github/learn_archlinux/sources/base-system/linux-pam/po/zh_CN.po)
- **Purpose:** Simplified Chinese localization for Linux-PAM.
- **Important symbols/config:** `Plural-Forms: nplurals=1; plural=0;`; broad coverage with minor fuzzy residues.
- **Dependencies:** Same PAM msgids; includes many `c-format` security/account messages and lockout plural handling collapsed to single form.
- **Integration role:** Primary Chinese locale for PAM CLI prompts, errors, account expiry, lockout and SELinux context dialogs.
- **Risks:** At least one fuzzy mismatch (`pam_unix_passwd.c:703`), and visible wording issue (`检索神身份验证信息`) suggests typo/translation artifact.
- **Study notes:** Low-to-medium maintenance: clear fuzzy flags, fix lexical errors, and verify sensitive auth phrasing consistency.

### FILE: [zh_HK.po](/home/sansha/Github/learn_archlinux/sources/base-system/linux-pam/po/zh_HK.po)
- **Purpose:** Chinese (Hong Kong) locale catalog for PAM.
- **Important symbols/config:** `nplurals=1`; only initial `"Password: "` translated, most entries empty.
- **Dependencies:** Same msgid map from PAM sources; currently incomplete mapping prevents meaningful locale coverage.
- **Integration role:** Acts as partial locale stub; runtime likely mixes one translated prompt with many fallback English strings.
- **Risks:** High incompleteness, potential inconsistent user experience in authentication path, and unresolved fuzzy entries.
- **Study notes:** Requires substantial translation completion; prioritize full `pam_get_authtok` and `pam_unix` sets before less critical modules.

### FILE: [zh_TW.po](/home/sansha/Github/learn_archlinux/sources/base-system/linux-pam/po/zh_TW.po)
- **Purpose:** Traditional Chinese localization for Linux-PAM.
- **Important symbols/config:** `nplurals=1`; mostly complete with several fuzzy entries.
- **Dependencies:** Same PAM source msgids; formatting placeholders and pluralized English originals mapped to single-form Chinese output.
- **Integration role:** Provides broad Traditional Chinese coverage for login/password/lockout/SELinux/account lifecycle messaging.
- **Risks:** Quality outliers exist (e.g., `Changing password for %s.` translated with extra “STRESS” token); fuzzy at `pam_unix_passwd.c:703` appears semantically wrong.
- **Study notes:** Focused cleanup pass should fix most issues: remove fuzzy carryovers, correct anomalous strings, run format checks.

### FILE: [zu.po](/home/sansha/Github/learn_archlinux/sources/base-system/linux-pam/po/zu.po)
- **Purpose:** Zulu translation catalog for PAM.
- **Important symbols/config:** `nplurals=2`; partial coverage with many untranslated/fuzzy entries.
- **Dependencies:** Tied to full PAM msgid surface including lockout, SELinux, password, and account expiry messages.
- **Integration role:** Delivers partial localized experience; significant fallback-to-English likely in many modules.
- **Risks:** Numerous blanks in critical paths (`pam_exec`, `pam_faillock`, `pam_selinux`, `pam_unix` portions), plus fuzzy carryover strings that can mislead users.
- **Study notes:** Prioritize completion of security-critical/authentication messages; validate `%` placeholders and plural forms before enabling as production-grade locale.


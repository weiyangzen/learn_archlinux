# Research: sources/base-system/shadow/po/ka.po

Source group: `group-004523-c74768ac38c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/po/ja.po`
- **Purpose:** Japanese gettext catalog for `shadow`/`shadow-utils` CLI and PAM-facing messages (login, passwd, user/group management, SELinux, chroot, subuid/subgid, BTRFS, etc.).
- **Important symbols/configuration:** Standard PO header with `Language: ja`, `Plural-Forms: nplurals=1; plural=0;`, many `#, c-format` entries, and many `#, fuzzy` markers. Header shows very old `PO-Revision-Date: 2012-05-21` versus newer POT timestamp (`2025-12-30`).
- **Dependencies:** GNU gettext toolchain (`msgfmt`, `msgmerge`, `msgattrib`), shadow-utils message domains, and libc/PAM/SELinux/libcrypt-facing strings that require exact format placeholders.
- **Integration role:** Runtime localization layer for system-account tools; affects admin/operator UX in security-critical flows (password expiry, lock/unlock, privilege drop, auth errors, policy failures).
- **Risks:** High staleness and incomplete localization (empty `msgstr`, many fuzzy entries) can cause mixed-language UX; potential semantic drift for new options/features; `c-format` placeholder mismatches would be high-impact if introduced.
- **Study notes:** Prioritize fuzzy/empty entries, validate with `msgfmt --check-format`, and diff against current POT to identify untranslated new security/identity-management messages.

## `sources/base-system/shadow/po/ka.po`
- **Purpose:** Georgian gettext catalog for the same shadow-utils command surface, with broad coverage of modern options and error paths.
- **Important symbols/configuration:** Header indicates active maintenance (`PO-Revision-Date: 2026-04-19`, `X-Generator: Poedit 3.9`), `Language: ka`, `Plural-Forms: nplurals=2; plural=(n != 1);`, extensive `c-format` usage and far fewer unresolved entries than `ja.po`.
- **Dependencies:** Same gettext/shadow runtime pipeline; correctness depends on preserving format specifiers (`%s`, `%lu`, `%jd`, `%ju`, `%m`) and newline structure used by CLI output.
- **Integration role:** Provides near-current Georgian UX for authentication/account lifecycle tooling, including newer capabilities (subids, SELinux range options, BTRFS, stdin password input, lastlog/faillog extensions).
- **Risks:** Even with high coverage, individual semantic inaccuracies can mislead users in auth/security prompts; formatting/terminology consistency across long help blocks can drift as upstream options evolve.
- **Study notes:** Run automated format checks plus targeted linguistic QA on security-sensitive prompts (`su`, `passwd`, lock/unlock/expiry warnings), and keep synced with POT updates to avoid regressions.


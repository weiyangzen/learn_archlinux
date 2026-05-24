# Research: sources/base-system/shadow/po/zh_CN.po

Source group: `group-004536-2f58a05fee0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/po/vi.po`
- **Purpose**: Vietnamese gettext catalog for `shadow` user/group/account-management utilities; maps English `msgid` UI/error/help strings to `msgstr` Vietnamese text.
- **Important symbols/config**: Standard PO header (`Language: vi`, `Plural-Forms: nplurals=1; plural=0;`), many `#, c-format` entries (must preserve `%s/%ld/%ju` placeholders), plural block via `msgid_plural`, `#, fuzzy` markers, and many obsolete strings (`#~`) retained for history.
- **Dependencies**: Consumed by gettext/libintl in shadow binaries; content references runtime subsystems (PAM, SELinux, libsemanage, libcrypt, chroot, BTRFS, subuid/subgid), but this file itself is data-only localization.
- **Integration role**: Loaded when locale is Vietnamese to localize CLI prompts, warnings, usage text, and account/security workflow messages across tools like `passwd`, `useradd`, `usermod`, `group*`, `su`, `login`.
- **Risks/quality concerns**: Very old translation revision date vs newer POT date; multiple empty `msgstr` entries; many `fuzzy` entries likely outdated; possible wording/typo issues; potential format-string drift risk in translated `c-format` messages if placeholders diverge.
- **Study notes**: Run `msgfmt --check --check-format` and fuzzy/untranslated coverage checks; prioritize security-sensitive and admin-action messages; reconcile with latest POT and prune/refresh obsolete entries.

### `sources/base-system/shadow/po/zh_CN.po`
- **Purpose**: Simplified Chinese gettext catalog for `shadow`; provides Chinese CLI/diagnostic/help text for account and authentication tooling.
- **Important symbols/config**: Header shows `Language: zh_CN`, single-form plural rule (`nplurals=1`), POT date newer than PO revision date; extensive `c-format` usage; plural entries; `fuzzy` and obsolete (`#~`) sections indicate ongoing/stale translation maintenance.
- **Dependencies**: Same gettext integration path; message surface spans PAM/SELinux/libcrypt/chroot/BTRFS/subid/tally/lastlog flows, reflecting broad shadow feature coverage.
- **Integration role**: Primary zh_CN localization layer for nearly all interactive/admin-facing text in shadow suite, affecting usability and operator correctness in Chinese environments.
- **Risks/quality concerns**: Some untranslated `msgstr ""` remain; fuzzy entries may be semantically stale; visible terminology inconsistencies and occasional likely mistranslations/typos in technical fields/options could mislead admins; format-specifier integrity must be validated for `%jd/%ju/%lu/%s`.
- **Study notes**: Validate with `msgfmt` format checks, then diff against current POT to identify regressions; review high-impact command usage/help strings first (`useradd/usermod/passwd/su/login`) and normalize technical terminology (UID/GID/subordinate ranges, SELinux, BTRFS).


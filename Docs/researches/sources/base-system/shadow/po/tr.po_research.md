# Research: sources/base-system/shadow/po/tr.po

Source group: `group-004534-5572c9787fa7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/po/tr.po`

- **Purpose**: Turkish gettext catalog for the `shadow` user/group/account-management suite. It localizes CLI usage text, authentication prompts, account-aging messages, and system/admin errors.
- **Important symbols/configuration**:
  - PO header metadata is notable: `POT-Creation-Date: 2025-12-30` vs `PO-Revision-Date: 2008-03-29` (very stale translation base).
  - `Plural-Forms: nplurals=1; plural=0;` matches Turkish plural rules.
  - Many entries are marked `#, fuzzy`, and multiple `msgstr ""` are still untranslated.
  - Extensive `c-format` strings (`%s`, `%ld`, `%ju`, etc.) require strict placeholder parity with `msgid`.
- **Dependencies**:
  - GNU gettext toolchain/runtime (`msgfmt`, `libintl` behavior).
  - Upstream `shadow` command set (`login`, `passwd`, `useradd`, `usermod`, `group*`, `vipw`, etc.).
  - Messages reference subsystems like PAM, SELinux/libsemanage, libcrypt, nscd, tcb, BTRFS.
- **Integration role**:
  - This file is a central localization input consumed during build/install; at runtime, translated strings are selected by locale (`tr`).
  - Because it covers many binaries, quality here directly affects UX and operability for Turkish-speaking admins/users.
- **Risks**:
  - Stale catalog likely misses semantic updates from newer `msgid`s.
  - `fuzzy`/empty translations can cause mixed-language output and ambiguous diagnostics.
  - Potential format-string mismatch risk in translated `c-format` messages.
  - Legacy obsolete entries (`#~`) add maintenance noise and can hide current gaps.
- **Study notes**:
  - Prioritize high-impact paths: authentication failures, account lock/expiry, destructive operations (`userdel`, `groupdel`), and SELinux errors.
  - Run validation (`msgfmt --check-format`, untranslated/fuzzy counts) before shipping.
  - Rebase against current POT, then do consistency pass for terminology (`password/parola`, `account/hesap`, `lock/kilit`).


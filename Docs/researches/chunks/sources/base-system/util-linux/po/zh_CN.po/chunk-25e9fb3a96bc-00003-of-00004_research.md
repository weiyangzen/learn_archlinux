## `sources/base-system/util-linux/po/zh_CN.po` (chunk `25e9fb3a96bc-00003-of-00004`)

- **Purpose**
  - This chunk is a mid-file slice of the Simplified Chinese gettext catalog for util-linux.
  - It maps English `msgid` CLI/help/error strings to Chinese `msgstr` for many `sys-utils/*` and `term-utils/*` commands.

- **Important symbols/configuration**
  - PO markers seen: `#, fuzzy`, `#, c-format`, `msgid_plural`, translator comments (`TRANSLATORS:`).
  - Many format-sensitive tokens appear and must stay exact in translation: `%s`, `%d`, `%ju`, `%<PRId64>`, `%<PRIu64>`, escaped newlines, tabular spacing.
  - This chunk contains many newly added or changed option/help texts (for example in `mount`, `nsenter`, `unshare`, `setpriv`, `lscpu`, `irqtop`, `script*`, `wdctl`, `zramctl`).

- **Dependencies**
  - Upstream C sources referenced by location comments (for example `sys-utils/hwclock.c`, `sys-utils/mount.c`, `term-utils/agetty.c`).
  - GNU gettext toolchain (`xgettext`/`msgmerge`/`msgfmt`) validates and compiles this PO into runtime catalogs.

- **Integration role**
  - This file is the i18n layer for util-linux command UX; it affects help output, warnings, and errors when locale is `zh_CN`.
  - The breadth of touched commands shows it is a cross-cutting localization artifact, not command-specific logic.

- **Risks**
  - `fuzzy` entries indicate unreviewed/possibly stale translations.
  - Several `msgstr` are empty or semantically suspicious, which can degrade UX or fall back to English.
  - Format-placeholder drift risk is high in this chunk due to wide migration from `%ld`-style to `%<PRId64>`-style specifiers; mismatches can trigger `msgfmt -c` failures.
  - Terminology consistency risk across System V IPC, POSIX IPC, namespace, and mount-related options.

- **Study notes**
  - High-change domains in this slice: RTC/hwclock enhancements, POSIX IPC support paths, namespace tooling (`lsns/nsenter/unshare`), mount/umount option expansion, terminal/session tooling (`script`, `agetty`, `setterm`).
  - Prioritize QA passes on: all `c-format`/plural messages, all `fuzzy` entries, and lines where command semantics changed (new options, new defaults, new constraints).

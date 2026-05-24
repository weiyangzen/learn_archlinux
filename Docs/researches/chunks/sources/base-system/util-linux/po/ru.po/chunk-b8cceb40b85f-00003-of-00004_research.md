## Chunk Research Notes: `sources/base-system/util-linux/po/ru.po` (bytes `524288-786432`)

### Purpose
- This chunk is part of the Russian gettext catalog for util-linux (`ru.po`), mapping English `msgid` strings to Russian `msgstr` translations.
- It mainly covers CLI help/error/output text for many `sys-utils` tools (for example `blk*`, `dmesg`, `eject`, `fallocate`, `flock`, `hwclock`, `ipc*`, `lscpu`, `mount/umount`, `nsenter/unshare`, `swapon/swapoff`, `wdctl`, `zramctl`).

### Important Symbols / Configuration Signals
- `#: path:line` references link each message to originating C sources (traceability for translators/maintainers).
- `#, c-format` marks strings with printf-style placeholders; these must preserve specifiers exactly (`%s`, `%d`, `%<PRIu64>`, etc.).
- `#, fuzzy` indicates potentially outdated/uncertain translations requiring review.
- Pluralized entries (`msgid`/`msgid_plural`) appear and depend on Russian plural-form rules defined elsewhere in the PO header.
- Many strings are usage/help text; option spellings (`--foo`, `-x`) are part of command UX contract and must remain exact.

### Dependencies
- Runtime i18n stack: gettext/libintl message lookup using locale.
- Build-time extraction/merge pipeline from upstream C sources (`xgettext`, `msgmerge`-style workflow implied by PO structure).
- Tight coupling to util-linux source strings in referenced `sys-utils/*.c` files; source churn can invalidate existing translations.

### Integration Role
- Provides localized CLI experience for Russian users across core system utilities.
- Affects both interactive/operator output and script-visible error/help text.
- High-impact areas in this chunk include storage ops (`blkdiscard`, `blkzone`, `losetup`, `swapon`), namespace/process tools (`nsenter`, `unshare`, `setpriv`), and system introspection tools (`dmesg`, `lscpu`, `lsipc`, `lsns`).

### Risks
- `fuzzy` or empty `msgstr` entries can cause mixed-language output or fallback to English.
- Placeholder mismatch in `c-format` entries can cause malformed output or runtime format issues.
- Terminology inconsistency across related tools (IPC, namespace, mount, CPU/memory hotplug) can reduce operator clarity.
- Multi-line help text formatting/alignment drift can make `--help` output harder to parse.
- Translation of safety-critical warnings (destructive ops, privilege/capability behavior) must stay semantically precise.

### Study Notes
- Prioritize auditing `c-format` + `fuzzy` entries first; they are correctness-critical.
- Validate command option tokens are untouched and punctuation/newlines mirror source intent.
- For this chunk specifically, focus review on dense operational/safety messages in `dmesg`, `mount/umount`, `swapon`, `hwclock`, and namespace tooling.
- Because this is a partial chunk, cross-check against PO header/plural rules and adjacent chunks before final quality conclusions.

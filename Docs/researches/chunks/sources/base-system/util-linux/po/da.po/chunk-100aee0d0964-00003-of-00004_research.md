## `sources/base-system/util-linux/po/da.po` (CHUNK `chunk-100aee0d0964-00003-of-00004`)

### Purpose
This chunk is part of the Danish gettext catalog for `util-linux`, mapping English UI/help/error strings (`msgid`) to Danish translations (`msgstr`) across many tools (`dmesg`, `mount`, `umount`, `lscpu`, `nsenter`, `unshare`, `setpriv`, `swapon`, `wdctl`, `agetty`, etc.).

### Important symbols / configuration patterns
- `#, fuzzy` marks uncertain/outdated translations that need review before finalizing.
- `#, c-format` marks format-checked strings with placeholders (`%s`, `%ju`, `%<PRId64>`, plural forms), requiring strict placeholder compatibility.
- Empty `msgstr ""` entries indicate untranslated strings in this chunk.
- Pluralized entries use `msgid`/`msgid_plural` with `msgstr[0]`, `msgstr[1]`.
- Translator comments (`TRANSLATORS:`) include formatting constraints (date/time ordering, wording context).

### Dependencies
- Depends on GNU gettext toolchain behavior (`xgettext`, `msgfmt`, runtime locale loading).
- Bound to source references in `sys-utils/*.c` and `term-utils/*.c`; message keys must track upstream source exactly.
- Runtime integration depends on locale selection (`LANG/LC_MESSAGES`) and compiled `.mo` generation from this `.po`.

### Integration role
- Provides localized CLI UX for core system utilities in Arch/base-system packaging.
- Covers user-facing interfaces heavily: help text, diagnostics, option descriptions, and status outputs.
- Tracks newer upstream feature surfaces (for example: POSIX IPC additions, namespace/time features, newer mount options, IRQ tools, watchdog pre-timeout/governor, Landlock/seccomp related setpriv text).

### Risks
- `fuzzy` and empty translations can degrade UX consistency and leave partial English output.
- Placeholder drift risk is high in this chunk due to many width/type-specific formats (`%<PRId64>`, `%zu`, `%ju`); mismatches can fail `msgfmt --check-format` or produce broken output.
- Terminology inconsistency appears across related tools/options (some legacy wording, mixed style), increasing maintenance burden.
- Large option-help blocks are prone to becoming stale when upstream adds/removes flags.

### Study notes
- Prioritize auditing all `#, fuzzy` and empty `msgstr` entries in this segment.
- Run strict format validation during research/QA (`msgfmt -c --check-format`) focused on `c-format` lines.
- Compare this file against current util-linux POT to identify newly introduced or changed strings in `sys-utils`/`term-utils`.
- Maintain a glossary for recurring technical terms (namespace, mount propagation, capabilities, IPC, swap, RTC) to reduce drift across tools.

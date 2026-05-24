## CHUNK: `sources/base-system/util-linux/po/et.po` (bytes `524288-786432`)

### Purpose
This chunk is part of the Estonian gettext catalog for `util-linux`. It localizes CLI help text, diagnostics, and status output for many binaries (not source logic), notably `losetup`, `lscpu*`, `lsipc`, `lsmem`, `lsns`, `mount/umount`, `nsenter/unshare`, `setpriv`, `swapon/swapoff`, `zramctl`, `agetty`, `script*`, `setterm`, `wall/write`, `column`, `more`, `pg`, etc.

### Important symbols/configuration seen
- `msgid` / `msgstr`: source English string to Estonian translation mapping.
- `#:` references (e.g., `sys-utils/lscpu.c:1201`): exact producer callsites in code.
- Flags:
  - `#, c-format`: translation must preserve format specifiers (`%s`, `%d`, `%<PRIu64>`, positional `%1$s`).
  - `#, fuzzy`: translation is tentative/outdated and may be ignored or require review.
- Plurals: `msgid_plural` with `msgstr[0]`, `msgstr[1]`.
- Obsolete history: `#~ msgid` / `#~ msgstr` entries at end (retained old strings).

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and libc locale runtime (`setlocale`, `gettext`).
- Tight coupling to upstream util-linux source string stability; line references and exact format tokens matter.

### Integration role
This file is a distribution-facing UX layer: it controls localized output quality for core system tools without changing behavior. It is consumed at build/install time into binary `.mo` catalogs and used at runtime when locale is Estonian.

### Risks
- Many untranslated/empty `msgstr` entries in this chunk reduce localization coverage.
- Heavy presence of `fuzzy` entries risks stale or semantically wrong messages.
- Encoding artifacts (visible mojibake in old Estonian text) suggest charset/history issues.
- Any `c-format` placeholder mismatch can cause runtime formatting errors or broken messages.
- Option/help text translation must avoid altering literal tokens users type.

### Study notes
- Prioritize QA on `c-format` and plural entries first.
- Run `msgfmt --check-format` and fuzzy review passes before release.
- Obsolete `#~` content indicates churn; useful for history, but should not be treated as active translations.

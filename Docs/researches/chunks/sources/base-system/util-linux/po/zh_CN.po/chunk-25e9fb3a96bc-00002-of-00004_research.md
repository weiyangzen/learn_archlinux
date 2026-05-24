## `sources/base-system/util-linux/po/zh_CN.po` (chunk `00002/00004`)

### Purpose
This chunk is a **gettext PO localization segment** for util-linux Simplified Chinese (`zh_CN`), mapping English UI/CLI strings (`msgid`) to Chinese (`msgstr`) for many tools (`lslogins`, `su`, `sulogin`, `lsfd`, `findmnt`, `lsblk`, `dmesg`, `eject`, `fallocate`, etc.).

### Important symbols / configuration
- `#: <file>:<line>`: source reference to C files where string is used.
- `msgid` / `msgstr`: original vs translated text.
- `#, fuzzy`: translation marked uncertain/outdated; needs review before final release quality.
- `msgid_plural` + `msgstr[0]`: plural handling entries (present in this chunk).
- Empty `msgstr ""` entries indicate untranslated strings in this segment.
- Many entries are help/usage/options text; exact flag semantics must stay aligned with code.

### Dependencies
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and runtime locale loading.
- util-linux binaries that call translation macros at runtime.
- Locale environment (`LANG=zh_CN.*`) to activate these messages.

### Integration role
- This file is a **shared i18n layer** across util-linux subcommands.
- Changes here directly affect CLI help text, errors, warnings, and diagnostics shown to Chinese users.
- Because one PO file serves many binaries, quality issues propagate broadly across the base system UX.

### Risks observed in this chunk
- **Fuzzy entries** are common; likely stale after upstream msgid changes.
- **Untranslated items** exist (`msgstr ""`), causing English fallback.
- Potential **semantic drift/mismatch** in option text (some msgstr seem copied from old options or wrong flags).
- High chance of **terminology inconsistency** across tools (e.g., shell/context/namespace wording varies).
- Formatting-sensitive strings (placeholders, newlines, `%` specifiers) can break output if edited incorrectly.

### Study notes
- Prioritize review of `#, fuzzy` and empty `msgstr` first.
- Validate placeholders (`%s`, `%d`, `%ju`, `\n`) exactly match `msgid`.
- Re-check option/help lines against current source options to catch stale translations.
- For this file, treat localization QA as functional QA: mistranslation can mislead system administration actions.

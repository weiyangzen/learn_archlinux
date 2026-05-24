## `sources/virtualization-containers/libvirt/po/bg.po` (CHUNK `00001/00004`)

### Purpose
Bulgarian (`bg`) gettext catalog for libvirt user-facing text: CLI help, daemon usage output, runtime errors/warnings, and status messages across tools/drivers.

### Important symbols/configuration observed
- PO header metadata:
  - `Language: bg`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2021-01-04`
  - `X-Generator: Weblate 4.4`
- Many `#, c-format` entries with positional placeholders (`%1$s`, `%2$d`, etc.).
- Multiple `#, fuzzy` entries (translation may be outdated/uncertain).
- Many `msgstr ""` entries are untranslated in this chunk.
- Includes formatted multiline help/usage blocks (newlines and indentation are semantically important).

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgfmt`, runtime `libintl` loading of `.mo` files).
- Libvirt codebase message IDs (`msgid`) generated from current source/POT.
- Formatting safety relies on gettext format checks (`c-format` correctness).

### Integration role
- Locale layer for libvirt components (e.g., virsh/admin CLI, virtlockd/virtlogd, domain/network/storage operations, migration/checkpoint/snapshot flows).
- If translation is missing/fuzzy, users may see English fallback while still using localized surrounding text.

### Risks in this chunk
- **Placeholder mismatch risk** in `c-format` strings (can cause runtime formatting issues or dropped translations).
- **Staleness risk**: PO revision is much older than POT date; likely drift vs newer libvirt messages.
- **Coverage risk**: high number of empty `msgstr` means partial localization quality.
- **Fuzzy entries** may carry incorrect semantics in critical error/help output.
- **CLI help block integrity** risk if whitespace/newlines are altered.

### Study notes
- Prioritize QA on:
  - `c-format` entries with reordered placeholders.
  - `fuzzy` entries and empty `msgstr`.
  - Daemon path/help blocks (`virtlockd`, `virtlogd`) and security-sensitive warnings (SSH host key verification, auth errors).
- For later chunks, track whether untranslated/fuzzy density stays high and whether terminology is consistent across domain/network/storage/migration verbs.

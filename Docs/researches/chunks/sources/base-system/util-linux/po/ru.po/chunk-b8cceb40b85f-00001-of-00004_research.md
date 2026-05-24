## `sources/base-system/util-linux/po/ru.po` (chunk `00001/00004`)

### Purpose
Russian localization catalog for `util-linux` user-facing strings.  
This chunk is a gettext `.po` partial containing translated CLI help/error/status text for many tools (`fdisk`, `sfdisk`, `cfdisk`, `mkswap`, `fsck*`, `partx`, `blockdev`, etc.).

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: util-linux 2.27-rc2`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2015-12-29`
  - `Language: ru`, `charset=UTF-8`
  - `Plural-Forms: nplurals=3; ...` (critical for Russian plural selection)
- Standard gettext entries:
  - `msgid` (source English), `msgstr` (Russian translation)
  - Source references like `#: disk-utils/fdisk.c:...`
  - `#, c-format` indicates format-string-sensitive translation
  - `#, fuzzy` marks possibly stale/unreviewed translations
- Contains many translated partition type names from `include/pt-gpt-partnames.h` and `include/pt-mbr-partnames.h`.

### Dependencies
- GNU gettext tooling/runtime (`msgfmt`, locale loading).
- util-linux binaries compiled with NLS support.
- Source string stability in referenced C files and headers.

### Integration role
- Provides runtime Russian UI/CLI output across util-linux commands.
- Supports man/help UX consistency for Russian users, including diagnostics, prompts, and safety warnings.
- Acts as a cross-cutting localization layer over many subsystems (disk utils, libfdisk, sys-utils, misc-utils).

### Risks / quality concerns seen in this chunk
- Clear staleness signal: POT date (2026) vs PO revision (2015) suggests drift.
- Many `fuzzy` entries imply incomplete review after upstream string changes.
- Some translations appear inconsistent/awkward or possibly incorrect in technical context.
- High `c-format` density means placeholder/order mismatches can cause runtime formatting issues if not validated.
- Chunk is partial and ends mid-entry, so completeness cannot be assessed from this segment alone.

### Study notes
- Treat this file as data, not control logic; behavior impact is UX/text correctness.
- Prioritize auditing:
  1. `fuzzy` entries,
  2. `c-format` entries,
  3. safety-critical prompts/warnings (partitioning/wipe operations),
  4. pluralized messages (`msgid_plural` + 3-form Russian rules).
- Compare with current `.pot` to quantify untranslated/obsolete/fuzzy coverage before deeper semantic review.

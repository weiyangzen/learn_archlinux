## `sources/virtualization-containers/libvirt/po/da.po` (chunk 1/4)

### Purpose
Danish (`da`) gettext catalog for libvirt user-facing text.  
This chunk is mostly core CLI/daemon help, status, and error strings (`msgid`/`msgstr`) used across virsh, libvirt daemons, and drivers.

### Important symbols/configuration seen
- PO header metadata:
  - `Project-Id-Version: libvirt 6.0.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2015-02-26` (much older than POT)
  - `Language: da`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Format-sensitive entries:
  - `#, c-format` and `#, sh-format` markers
  - Positional placeholders like `%1$s`, `%2$d`, `%1$llu`
- Translation state markers:
  - many empty `msgstr ""` (untranslated)
  - `#, fuzzy` entries (needs review)

### Dependencies
- GNU gettext toolchain (`msgfmt`, `msgmerge`, runtime `libintl` behavior).
- Libvirt source strings extracted from many components (qemu/network/storage/security/auth/migration paths).
- Correct locale/runtime environment to load `da` catalog.

### Integration role
This file is part of libvirt i18n packaging. At runtime, if Danish locale is active, these translations replace English UI/error/help text.  
Because strings include operational and security messages (auth, TLS, migration, host key checks), translation quality directly affects operator comprehension.

### Risks in this chunk
- **Staleness risk:** PO revision date is old relative to POT date, indicating potential large untranslated drift.
- **Format-string risk:** mismatched or dropped placeholders in translated entries can cause runtime formatting issues.
- **Semantic risk:** fuzzy/incomplete translations may leave mixed-language output or unclear critical warnings.
- **Terminology consistency risk:** mixed wording (some translated, many untranslated) can reduce usability in CLI troubleshooting.

### Study notes
- Validate with format checks (`msgfmt --check-format`) to catch placeholder errors.
- Quantify completeness (`translated/fuzzy/untranslated`) before relying on locale quality.
- Prioritize review of high-impact strings: auth/TLS, migration, storage/network failure paths, and command help text.
- Continue with later chunks to confirm whether this pattern persists and to capture end-of-file catalog health.

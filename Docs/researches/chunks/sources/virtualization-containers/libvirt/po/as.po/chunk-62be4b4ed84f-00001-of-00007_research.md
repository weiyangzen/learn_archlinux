## `sources/virtualization-containers/libvirt/po/as.po` (chunk `00001/00007`)

### Purpose
- Assamese (`as`) gettext catalog for libvirt user-facing text.
- Maps `msgid` (source English) to `msgstr` (Assamese) for CLI help, daemon usage text, and a large set of runtime error/status messages.

### Important symbols / configuration
- PO header metadata is present and significant:
  - `Project-Id-Version: libvirt 6.0.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2015-02-26` (very old vs POT date)
  - `Language: as`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Many entries are `c-format` with positional placeholders (`%1$s`, `%2$d`, `%1$llu`, etc.).
- Multiple entries are marked `#, fuzzy`.
- Many messages have empty `msgstr ""` (untranslated in this chunk).

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and runtime locale loading.
- libvirt code paths that call translation macros for virsh/libvirtd/virt* daemons and drivers.
- Translation platform workflow references (Zanata/Transifex metadata in header/comments).

### Integration role
- Built into locale catalogs (`.mo`) consumed when system/user locale is Assamese.
- Covers broad subsystems: virsh command help, daemon path/help text, migration, storage, networking, CPU/QEMU capability errors, access-control/auth errors.
- Acts as a compatibility surface: source format strings must stay aligned with translated format strings.

### Risks observed in this chunk
- Staleness risk: PO revision is much older than POT creation date, suggesting drift.
- `fuzzy` entries may be semantically wrong (example pattern: `virtlogd` text translated with `virtlockd` paths).
- Format-string mismatch risk in `c-format` entries (placeholder count/order/type must match exactly).
- Large untranslated area (`msgstr ""`) means Assamese users may get English fallback inconsistently.

### Study notes
- Run strict validation on this file: `msgfmt --check --check-format`.
- Prioritize reviewing `fuzzy` + daemon path/help entries first (high user-visible impact).
- Track placeholder integrity during updates; positional specifiers must be preserved exactly.
- Since this is chunk `1/7`, completion and consistency should be re-evaluated after reviewing remaining chunks.

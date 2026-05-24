## Chunk Notes: `sources/virtualization-containers/libvirt/po/en_GB.po` (chunk-0ba110cbe835-00001-of-00005)

### Purpose
This chunk is the beginning of libvirt’s UK English gettext catalog (`.po`). It maps source strings (`msgid`) to UK-localized output (`msgstr`) used across CLI tools, daemons, and drivers.

### Important symbols / configuration
- PO header metadata is present and important for tooling/versioning:
  - `Project-Id-Version: libvirt 6.0.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2026-04-07`
  - `Language: en_GB`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `X-Generator: Weblate 5.16.2`
- Translation entry structure:
  - `msgid` = source string
  - `msgstr` = localized string
  - flags like `c-format`, `sh-format`, `fuzzy` affect validation/quality.
- Extensive use of positional format placeholders (`%1$s`, `%2$d`, `%1$llu`, etc.), which must be preserved exactly.

### Dependencies
- GNU gettext PO ecosystem (msgfmt/msgmerge/Weblate-style workflow).
- Libvirt i18n plumbing that loads locale catalogs at runtime.
- C/C shell format-string semantics (because of `c-format`/`sh-format` entries).

### Integration role
- Centralized user-facing text layer for libvirt components:
  - command help/usage (`virsh`, admin tools, daemons),
  - validation and error messages (QEMU/Xen/network/storage/security/cgroups/certs/migration/etc.),
  - status/event output.
- This file helps keep behavior text-consistent while allowing locale-specific spelling/style (e.g., “authorisation”, “initialisation”, “recognised”).

### Risks / quality concerns seen in this chunk
- `fuzzy` entries indicate uncertain/outdated translations and require review.
- Placeholder mismatch risk is high; incorrect specifier/order can break runtime formatting.
- Some strings are intentionally unchanged (en_US==en_GB), so subtle edits can unintentionally diverge from upstream meaning.
- Partial chunk ends mid-entry, so completeness/consistency checks need full-file pass.

### Study notes
- Group entries by domain (`Domain`, `Network`, `Storage`, `Checkpoint`, `Migration`, `CPU`, `TLS`) to understand libvirt subsystem surface area quickly.
- Prioritize auditing:
  1. all `#, fuzzy` entries,
  2. all `c-format` entries for placeholder parity,
  3. daemon/help path strings where docs or flags may have changed.
- This chunk already reveals broad feature coverage (checkpoints, incremental backup, CH/Cloud-Hypervisor, security/auth paths), so translation maintenance is tightly coupled to active libvirt feature evolution.

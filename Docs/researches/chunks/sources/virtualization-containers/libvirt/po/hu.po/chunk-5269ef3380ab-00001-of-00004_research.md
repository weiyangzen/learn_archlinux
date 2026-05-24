## `sources/virtualization-containers/libvirt/po/hu.po` (chunk `0-262144`)
### Purpose
Hungarian gettext catalog for libvirt user-facing strings (CLI help, errors, status, validation messages). This chunk is a large early segment of message keys used across libvirt daemons/tools.

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: libvirt 6.0.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2023-05-12`
  - `Language: hu`, `Plural-Forms: nplurals=2; plural=n != 1;`
- Core PO constructs:
  - `msgid` source strings, `msgstr` Hungarian translations.
  - `#, c-format` indicates positional printf placeholders (`%1$s`, `%2$d`) that must be preserved exactly.
  - `#, fuzzy` marks uncertain/outdated translations needing review.
- Content coverage in this chunk:
  - Command help/synopsis/options text.
  - Extensive runtime/validation errors (domain/network/storage/cpu/migration/security/auth).

### Dependencies
- GNU gettext PO tooling and libvirt i18n extraction pipeline.
- Runtime formatting subsystem expecting exact placeholder compatibility.
- Upstream libvirt POT updates (new/changed msgids create untranslated entries).

### Integration role
This file localizes diagnostics and CLI UX for Hungarian users across `virsh` and libvirt services. Accuracy here directly affects operator comprehension during failures, migrations, and configuration tasks.

### Risks
- High untranslated volume (`msgstr ""`) in this chunk can cause fallback to English and mixed-language UX.
- `fuzzy` entries may be semantically stale.
- Placeholder/order mismatch in translated `c-format` strings can cause formatting errors or misleading messages.
- Old `PO-Revision-Date` vs newer POT date suggests translation drift.

### Study notes
- Prioritize review of:
  - Safety/operational messages (migration, storage, auth, TLS, CPU compatibility).
  - All `#, c-format` and multiline help blocks.
  - `fuzzy` entries first, then empty `msgstr`.
- Run strict checks (`msgfmt --check --check-format`) after edits to catch placeholder/plural issues early.

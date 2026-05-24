## File: `sources/virtualization-containers/libvirt/po/pl.po` (chunk 1/5)

### Purpose
Polish gettext catalog for libvirt user-facing strings (CLI help, daemon/runtime errors, virtualization/network/storage/domain operations).

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: libvirt 6.0.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2023-02-13`
  - `Language: pl`
  - `Plural-Forms: nplurals=3; ...` (Polish plural rules)
- Extensive `c-format` messages with positional placeholders like `%1$s`, `%2$d`, `%1$llu`.
- Many entries are translated, but many are still empty (`msgstr ""`) or marked `#, fuzzy`.

### Dependencies
- GNU gettext workflow (`msgid`/`msgstr`, `msgfmt` validation).
- Upstream libvirt source strings extracted into POT.
- Translation platform/tooling noted by `X-Generator: Weblate 4.15.2`.

### Integration role
- Loaded by libvirt tooling/daemons to localize output for Polish users.
- Covers broad subsystems visible in this chunk: virsh/admin CLI usage, domain lifecycle, migration, storage, networking, security/auth, low-level runtime and parse errors.

### Risks
- **Staleness risk:** POT date (2026) newer than PO revision (2023) suggests translation lag.
- **Quality risk:** `fuzzy` entries may be semantically outdated.
- **Coverage risk:** empty `msgstr` entries likely fall back to English.
- **Runtime format risk:** placeholder mismatch in translated `c-format` strings could cause formatting/runtime issues if not checked by gettext tooling.
- **Chunk-boundary risk:** this is a partial file view (ends mid-entry), so completeness cannot be assessed yet.

### Study notes
- Prioritize auditing:
  1. `#, fuzzy` entries.
  2. Empty `msgstr` entries for high-frequency CLI/errors.
  3. `c-format` entries for placeholder/order correctness.
- When reviewing next chunks, track consistency of virtualization terminology (domain/snapshot/checkpoint/pool/filter) and punctuation/style across long help blocks.

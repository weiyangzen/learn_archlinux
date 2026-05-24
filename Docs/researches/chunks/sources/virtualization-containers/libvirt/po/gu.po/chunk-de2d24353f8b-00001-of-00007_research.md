## CHUNK Notes: `sources/virtualization-containers/libvirt/po/gu.po` (bytes 0–262144)

### Purpose
Gujarati (`Language: gu`) gettext catalog for libvirt user-facing text: CLI help, daemon usage, validation errors, runtime/event messages, and status output.

### Important symbols / configuration seen
- PO header metadata:
  - `Project-Id-Version: libvirt 6.0.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2015-02-23`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Zanata 4.6.2`
- gettext entry structure:
  - `msgid` source English, `msgstr` Gujarati translation.
  - Many entries marked `#, fuzzy` (needs review).
  - Many `#, c-format` entries using positional placeholders (`%1$s`, `%2$d`, `%1$llu`, etc.).
- Large volume of libvirt surface text:
  - CLI usage/help blocks (`virsh`-style commands/options)
  - Hypervisor/device/network/storage/CPU validation errors
  - Auth/TLS/certificate and permission messages
  - Domain/snapshot/checkpoint/backup lifecycle text

### Dependencies
- GNU gettext toolchain (`xgettext/msgfmt/msgmerge`) semantics.
- libvirt i18n runtime loading compiled catalogs (`.mo`) via locale settings.
- Tight coupling to upstream libvirt message templates (`.pot`), especially format placeholders.

### Integration role
This file is part of libvirt localization packaging; at build/release it is compiled and shipped so Gujarati users get localized diagnostics and command help across libvirt tools/daemons.

### Risks observed in this chunk
- **Staleness drift**: POT date is 2026 while PO revision is 2015; many untranslated `msgstr ""` entries indicate incomplete coverage.
- **Fuzzy carry-over errors**: some fuzzy translations appear copied from related but different daemon strings (example pattern around `virtlockd` vs `virtlogd` default-path blocks), risking incorrect docs/help text.
- **Format-string risk**: positional specifiers must match exactly; mistranslation can break runtime formatting or misreport values.
- **Operational clarity risk**: untranslated/incorrect security and failure messages can reduce incident/debug quality for Gujarati users.

### Study notes
- For future edits, preserve placeholders and newline structure exactly.
- Prioritize resolving `fuzzy` entries and empty `msgstr`.
- Validate with format checks (`msgfmt --check-format`) before merge.
- Because this is only chunk 1/7, final quality assessment should include cross-chunk consistency and duplicate/conflicting translations.

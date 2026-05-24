## `sources/virtualization-containers/libvirt/po/mk.po` (chunk `19e2b5a572a1-00001-of-00004`)

### Purpose
- Macedonian (`Language: mk`) gettext catalog for libvirt UI/CLI/daemon strings.
- Maps English `msgid` text to localized `msgstr` text for user-facing output (help, errors, status, auth prompts, migration/storage/network/domain operations).

### Important symbols/configuration
- PO header metadata is present and important for tooling/runtime:
  - `Project-Id-Version: libvirt 6.0.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2015-02-27`
  - `Plural-Forms: nplurals=2; plural=(n % 10 == 1 && n % 100 != 11) ? 0 : 1;`
- Many entries are marked `#, c-format`; positional placeholders like `%1$s`, `%2$d`, `%1$llu` must be preserved exactly in translations.
- Numerous entries are untranslated (`msgstr ""`) or `fuzzy`, indicating incomplete/outdated localization state in this chunk.
- Strings span multiple libvirt components (`virsh`-style command help, `virtlockd`, `virtlogd`, migration, CPU/device/network/storage paths, auth/TLS/SSH, etc.).

### Dependencies
- GNU gettext PO format and libvirt i18n extraction/merge workflow (`POT` → language PO files).
- Runtime locale selection in libvirt clients/daemons to resolve translated messages.
- Correct formatter compatibility with libc `printf`-style specifiers due heavy `c-format` usage.

### Integration role
- Acts as locale resource consumed by libvirt’s message catalogs at runtime.
- Affects operator UX and troubleshooting quality across CLI and daemon logs for Macedonian users.
- Cross-cuts many subsystems because this catalog aggregates strings from broad source coverage.

### Risks
- Header date mismatch (new POT vs old PO revision) suggests stale translations.
- `fuzzy`/empty translations can cause mixed-language output and reduced usability.
- Placeholder mismatch risk in translated `c-format` entries can cause runtime formatting errors or misleading messages.
- Security/operational prompts (SSH host key verification, auth failures, migration safety warnings) are high-impact if mistranslated or missing.

### Study notes
- Prioritize review of `c-format` + security/auth/migration strings first.
- Validate placeholder parity (`msgid` vs `msgstr`) and plural handling compliance for Macedonian.
- For this chunk specifically, treat it as partial: the content ends mid-entry (`msgid "Missing`), so full-file consistency checks require remaining chunks.

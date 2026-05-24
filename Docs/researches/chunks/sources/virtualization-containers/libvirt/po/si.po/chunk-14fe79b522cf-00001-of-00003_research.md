## `sources/virtualization-containers/libvirt/po/si.po` (chunk `00001-of-00003`)

### Purpose
This is a GNU gettext PO catalog for **Sinhala (`si`) localization** of libvirt user-facing text.  
The chunk contains help text, status messages, and large volumes of error/validation strings used across libvirt tooling and daemons.

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: libvirt 7.1.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2021-08-18`
  - `Language: si`
  - `Plural-Forms: nplurals=2; plural=n > 1;`
- Format-sensitive entries:
  - Many `#, c-format` messages with positional placeholders like `%1$s`, `%2$d`, `%1$llu`.
  - These placeholders are contract-critical and must be preserved exactly in translations.
- `msgid`/`msgstr` pairs:
  - In this chunk, many `msgstr` are empty, indicating untranslated or not yet updated strings.

### Dependencies
- GNU gettext toolchain (`.po` -> `.mo`).
- libvirt i18n loading at runtime (locale-dependent message lookup).
- Message producers span many libvirt components (CLI help, QEMU/Xen drivers, network/storage/auth subsystems).

### Integration role
- Provides localized output for libvirt commands/daemons (e.g., virsh/admin help and runtime diagnostics).
- Acts as a cross-cutting UX layer for operational and error feedback across virtualization/container workflows.

### Risks
- **Staleness risk:** header shows old PO revision vs newer POT creation date; translation coverage likely lagging.
- **Runtime clarity risk:** empty `msgstr` means fallback to English, giving mixed-language UX.
- **Formatting risk:** any placeholder mismatch in translated strings can break formatting or produce misleading errors.
- **Operational/security messaging risk:** prompts/errors related to TLS/SSH/auth/migration need precise translation to avoid operator mistakes.

### Study notes
- This chunk is heavily weighted toward:
  - CLI usage/help text,
  - domain/network/storage lifecycle operations,
  - strict validation and parsing failures.
- It is useful as an index of libvirt’s user-visible failure modes and feature surface.
- The chunk ends mid-entry (`"Refresh a given ..."`), so full semantic grouping requires chunks 2/3 and 3/3.

## File: `sources/virtualization-containers/libvirt/po/pa.po` (Chunk `00001/00007`)

### Purpose
Punjabi (`pa`) gettext catalog for libvirt user-facing strings (CLI help, daemon/runtime errors, validation messages, auth/security prompts, migration/storage/network/domain operations).

### Important symbols / configuration
- **PO header metadata**:
  - `Language: pa`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2026-01-09`
  - Old `PO-Revision-Date` indicates translation lag.
- **Format-sensitive entries**:
  - Many `#, c-format` messages with positional placeholders (`%1$s`, `%2$d`, `%1$llu`, etc.).
- **Workflow markers**:
  - `#, fuzzy` indicates uncertain/stale translations needing review.
  - Many `msgstr ""` entries remain untranslated in this chunk.

### Dependencies
- GNU gettext PO/MO toolchain.
- libvirt source `msgid` extraction from POT templates.
- Runtime locale loading (`pa`) in libvirt/virsh/daemon tools.

### Integration role
- This file is part of libvirt i18n packaging: compiled into locale catalogs and used at runtime when Punjabi locale is active.
- Covers broad subsystems: domain lifecycle, storage, networking, migration, auth, ACL/authorization, device attach/detach, and diagnostics.

### Risks observed in this chunk
- **Stale/incorrect fuzzy mappings**: e.g., `virtlogd` default-path strings translated with `virtlockd` paths (semantic mismatch).
- **Placeholder mismatch risk** in translated `c-format` entries can cause runtime formatting issues.
- **Partial localization** (`msgstr ""`) causes mixed English/Punjabi UX.
- **Security-critical text quality** (SSH host key verification, auth failures) must stay precise to avoid operator confusion.
- Chunk ends mid-entry (`"Failed to ge...`), so completeness cannot be assessed here.

### Study notes
- Prioritize QA on:
  - `fuzzy` entries,
  - daemon/path-specific strings (`virtlogd` vs `virtlockd`),
  - all `c-format` placeholder parity.
- Compare with upstream POT and run `msgfmt --check-format` during validation.
- Since this is chunk `1/7`, final conclusions should wait for full-file pass across remaining chunks.

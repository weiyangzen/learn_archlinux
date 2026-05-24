## File: `sources/virtualization-containers/libvirt/po/nb.po` (chunk `chunk-9f5bce22cdcf-00001-of-00004`)

**Purpose**
- GNU gettext PO catalog for **Norwegian Bokmål (`nb`)** translations of libvirt user-facing strings.
- Covers CLI help text, daemon messages, runtime errors, auth/security prompts, migration/storage/network/CPU/NUMA diagnostics.

**Important symbols / configuration seen**
- PO header metadata:
  - `Project-Id-Version: libvirt 6.0.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2015-02-24`
  - `Language: nb`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Format control markers:
  - `#, c-format` with positional placeholders like `%1$s`, `%2$d`, `%1$llu`.
  - `#, fuzzy` marks uncertain/outdated translations.
- Many entries currently have empty `msgstr ""` (untranslated in this chunk).
- Some translated core labels exist (e.g., `NAVN`, `VALG`, `CPU-frekvens`).

**Dependencies**
- gettext/libintl toolchain (`msgfmt`, `xgettext`, runtime locale loading).
- Upstream libvirt message template (`.pot`) generation process.
- Translation workflow tooling references in header (`Zanata`, `Transifex` links).

**Integration role**
- Runtime i18n resource consumed by libvirt binaries (virsh, daemons, helpers) when locale is `nb`.
- Directly affects operator UX, troubleshooting quality, and localization completeness.

**Risks / quality concerns in this chunk**
- **Staleness risk:** very old `PO-Revision-Date` vs recent `POT-Creation-Date` suggests drift.
- **Coverage risk:** large untranslated surface (`msgstr ""`) means fallback to English.
- **Correctness risk:** `fuzzy` entries and many `c-format` strings increase placeholder-mismatch risk.
- **Operational clarity risk:** security/auth/migration error text may remain untranslated or ambiguous.
- Chunk ends mid-entry (`"One or more references w...`), so full-file consistency can’t be concluded from this slice alone.

**Study notes**
- Verify with `msgfmt --check-format` for placeholder safety.
- Audit untranslated/fuzzy counts (`msgattrib --untranslated --fuzzy`).
- Diff against current POT to prioritize high-impact strings (auth, migration, storage/network failures).
- When editing, preserve positional placeholders and newline/layout structure exactly.

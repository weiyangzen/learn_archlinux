# Research: sources/virtualization-containers/libvirt/po/ar.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/po/ar.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/ar.po/chunk-17ebb49eb2c4-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/ar.po/chunk-17ebb49eb2c4-00002-of-00003_research.md` |
| 3 | 524288-748921 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/ar.po/chunk-17ebb49eb2c4-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-17ebb49eb2c4-00001-of-00003`

### File: `sources/virtualization-containers/libvirt/po/ar.po` (chunk `00001-of-00003`)

- **Purpose**
  - Arabic gettext catalog for libvirt UI/CLI/help/error strings.
  - Maps English `msgid` strings to Arabic `msgstr` translations for runtime localization.

- **Important symbols / configuration**
  - PO header fields show catalog metadata: `Project-Id-Version: libvirt 11.7.0`, `POT-Creation-Date: 2026-01-09`.
  - Language config is explicit: `Language: ar`.
  - Plural logic is critical: `Plural-Forms: nplurals=6; ...` (Arabic has 6 plural categories).
  - Many entries are `#, c-format` with positional placeholders (`%1$s`, `%2$d`, `%1$llu`) that must be preserved exactly.
  - In this chunk, almost all `msgstr` are empty, indicating untranslated or not yet reviewed strings.

- **Dependencies**
  - GNU gettext PO pipeline (`xgettext/msgmerge/msgfmt`) and libvirt i18n loading at runtime.
  - Source-code `msgid` stability: any upstream string change affects match/translation reuse.
  - Formatting correctness depends on C `printf`-style specifiers and plural rules.

- **Integration role**
  - Covers cross-cutting libvirt text domains: virsh command help, daemon usage text, auth messages, migration/storage/network/domain errors.
  - Acts as a locale overlay on core libvirt behavior without changing logic.

- **Risks**
  - Empty `msgstr` means Arabic users likely see English fallback for many paths.
  - Placeholder/order mismatches in translated `c-format` entries can cause runtime formatting errors.
  - Security/operations messages (TLS/SSH/auth/migration failures) require high translation accuracy to avoid operator confusion.
  - Chunk ends mid-entry (`"Refresh a give`), so validation must include following chunks before quality conclusions.

- **Study notes**
  - In next chunks, verify whether later `msgstr` entries are actually translated or also empty.
  - Prioritize review of high-impact message groups: auth, storage/migration failures, destructive operations.
  - Run format/plural checks (`msgfmt --check`) once full file is assembled.

### Chunk 2: `chunk-17ebb49eb2c4-00002-of-00003`

### `sources/virtualization-containers/libvirt/po/ar.po` (chunk `00002/00003`)
- **Purpose**: This chunk is part of libvirt’s Arabic gettext catalog, containing user-facing strings for `virsh`/`virt-admin` help, runtime errors, authorization prompts, migration/snapshot/storage/network/device operations, and backend capability checks.
- **Important symbols/configuration**:  
  - Uses gettext pairs `msgid` (source English) / `msgstr` (Arabic translation).  
  - Format-critical markers appear frequently: `#, c-format` and `#, sh-format`.  
  - Positional placeholders like `%1$s`, `%2$d`, `%1$llu` must be preserved exactly (type + index).  
  - Many strings embed domain XML terms/options (`<domain>`, `<source>`, `VIR_DOMAIN_AFFECT_LIVE`, protocol/driver names), so technical tokens must remain unchanged in translation.
- **Dependencies**: Relies on libvirt/virsh code emitting exact `msgid` keys, and gettext/libintl tooling at build/runtime (`msgfmt`, locale loading) to resolve translations.
- **Integration role**: Acts as the localization layer between core libvirt subsystems and Arabic users; this chunk specifically covers large operational surfaces (migration compatibility checks, storage/snapshot lifecycle, TLS/SASL/certificate validation, host/device capability gating, and extensive “Unable to … / failed to …” paths).
- **Risks observed in this chunk**:  
  - `msgstr` entries shown are empty, so Arabic UI likely falls back to English for these messages.  
  - High placeholder density creates regression risk if translators alter specifiers/order incorrectly.  
  - Security/ops guidance text (permissions, cert paths, auth failures) is sensitive; mistranslation can cause unsafe operator actions.  
  - Long technical strings with XML/CLI syntax are error-prone for wrapping and punctuation.
- **Study notes**:  
  - Treat this file as **high-impact UX for failure diagnosis**, not just cosmetic text.  
  - Prioritize QA on: format-specifier integrity, command/option literals, and consistency for repeated terms (domain/snapshot/pool/volume/auth).  
  - Validate updates with `msgfmt -c` and targeted runtime checks for migration/snapshot/storage/auth flows.

### Chunk 3: `chunk-17ebb49eb2c4-00003-of-00003`

## `sources/virtualization-containers/libvirt/po/ar.po` (chunk `chunk-17ebb49eb2c4-00003-of-00003`)

### Purpose
This chunk is the tail segment of libvirt’s Arabic gettext catalog, containing `msgid` strings for CLI help, runtime errors, validation failures, and feature/support diagnostics (roughly `g` through `z` lexical range).

### Important symbols / configuration patterns
- Core gettext units: `msgid` (English source text) + `msgstr` (Arabic translation target).
- Heavy use of printf-style placeholders with positional specifiers (`%1$s`, `%2$d`, `%1$zu`), which are localization-critical.
- Many strings encode capability gates and policy constraints (for QEMU/libvirt features, migration modes, storage/network backends, security labels, etc.).
- Entries include virsh command descriptions/options, not only error messages.

### Dependencies
- Depends on gettext tooling/runtime (`msgfmt`, libintl behavior).
- Bound to libvirt source callsites that emit these exact message IDs.
- Interacts with translators and l10n QA pipelines; format placeholders must match C call signatures.

### Integration role
- User-facing localization layer for virsh/libvirt daemons and drivers (qemu, xen, lxc, network, storage, migration, security subsystems).
- This specific chunk covers advanced operational surfaces: migration/post-copy, snapshots/checkpoints, iothreads/vcpus, SEV/SGX/TPM, backend protocol handling, and extensive “unsupported/invalid/missing” diagnostics.

### Risks
- `msgstr` entries appear empty in this chunk, implying untranslated/fuzzy/pending localization for many high-impact messages.
- Placeholder mismatch risk is high due to many positional and typed specifiers; incorrect translation can crash formatting or corrupt diagnostics.
- Terminology consistency risk across related strings (`invalid` vs `unsupported` vs `missing`) can affect operator troubleshooting quality.

### Study notes
- Prioritize QA on format-specifier integrity and placeholder order preservation.
- Cluster translations by subsystem (migration, storage, networking, security) to keep terminology coherent.
- Compare against other locale catalogs (e.g., fully translated languages) to establish consistent phrasing for repeated command/help patterns.

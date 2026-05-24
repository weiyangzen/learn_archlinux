## Chunk Notes: `sources/virtualization-containers/libvirt/po/zh_CN.po` (bytes 0–262144)

### Purpose
- Chinese (`zh_CN`) localization catalog for libvirt user-facing text.
- Maps English `msgid` strings to Simplified Chinese `msgstr` for CLI help, errors, status, and daemon/runtime messages.
- This chunk is an early-to-mid alphabetical slice (A–F-ish), not the whole file.

### Important Symbols / Configuration
- PO header metadata:
  - `Project-Id-Version: libvirt 6.0.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2026-03-15`
  - `Plural-Forms: nplurals=1; plural=0;`
  - `X-Generator: Weblate 5.16.2`
- Core PO constructs used heavily:
  - `msgid` / `msgstr`
  - flags: `c-format`, `sh-format`, `fuzzy`
- Format placeholders are positional and must stay intact:
  - `%1$s`, `%2$d`, `%1$llu`, etc.
- Many strings embed command/options/XML literals that must remain syntactically stable:
  - `--option`, `<domain>`, `<virtualport>`, path literals, protocol names.

### Dependencies
- GNU gettext toolchain (`.po` consumed from `.pot`, compiled to `.mo` or equivalent runtime catalog).
- libvirt source code `gettext()` callsites using format-checked strings (`c-format`).
- Weblate/translation workflow for updates and reviewer state (`fuzzy` markers).

### Integration Role
- Feeds localized output across libvirt components:
  - `virsh`, `virt-admin`, daemon/service help (`virtlogd`, `virtlockd`, etc.).
  - Runtime diagnostics for domains, storage, network, migration, security, and auth.
- Broad subsystem coverage in this chunk indicates centralized i18n surface shared by many modules.

### Risks / Quality Findings in This Chunk
- Placeholder safety risk:
  - Any mismatch in `%N$...` placeholders can cause runtime formatting errors or wrong variable substitution.
- `fuzzy` entries exist:
  - Indicates potentially stale/unverified translations.
- Semantic inconsistencies visible in sampled lines:
  - Some translations appear copied from wrong daemon context (e.g., `virtlogd` default-path/help text translated as `virtlockd` paths).
  - Minor option/text glitches (example: `'-wipe-storage'` vs `'--wipe-storage'`).
  - Mixed untranslated English in some Chinese strings.
- UX/ops risk:
  - Incorrect help or path text can mislead troubleshooting and command usage.

### Study Notes
- Treat this file as “interface contract text,” not just documentation.
- Prioritize QA checks on:
  - `c-format` placeholder parity.
  - Option/token integrity (`--flags`, XML element names, file paths).
  - `fuzzy` entries and daemon-specific path/help correctness.
- Since this is a partial chunk, final conclusions on overall catalog health require scanning remaining chunks for repeated patterns.

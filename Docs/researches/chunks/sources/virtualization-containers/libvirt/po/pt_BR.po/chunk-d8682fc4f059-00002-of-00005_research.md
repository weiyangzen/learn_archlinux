## File: `sources/virtualization-containers/libvirt/po/pt_BR.po` (chunk `00002/00005`)

### Purpose
This chunk is part of libvirt’s Brazilian Portuguese gettext catalog, translating runtime/CLI diagnostics (`msgid` → `msgstr`) for many subsystems (QEMU, Xen, bhyve, network, storage, migration, security, authz, device hotplug/topology).

### Important symbols/configuration
- Gettext entry structure: `msgid`, `msgstr`.
- Format flags:
  - `#, c-format` and `#, sh-format` indicate placeholder-sensitive strings.
  - Positional placeholders like `%1$s`, `%2$d`, `%1$zu` must stay semantically and type aligned.
- Translation state flags:
  - `#, fuzzy` indicates potentially outdated/inexact translations.
  - Many `msgstr ""` entries are untranslated in this chunk.
- Message families heavily present here:
  - Validation: `Invalid ...`, `Malformed ...`, `Missing ...`, `No ...`
  - Compatibility/support matrix: `... is not supported ...`
  - Migration/source-vs-target checks: large set of `Target ... does not match source ...`
  - Authorization policy: `... requires authorization`

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and libvirt i18n pipeline.
- Runtime locale selection via libvirt/virsh environment.
- Upstream source error keys from multiple drivers (`qemu`, `vz`, `xen`, `vbox`, networking/storage stacks).

### Integration role
- User-facing operational layer for errors/warnings/help in `pt_BR`.
- Critical for debugging migration incompatibilities, device model constraints, and permission failures in localized environments.
- Encodes cross-component surface area: one `.po` file aggregates messages emitted across many libvirt modules.

### Risks
- Placeholder mismatch risk in translated strings (can break formatting or misreport values).
- `fuzzy`/empty translations can degrade clarity or fall back to English inconsistently.
- Terminology inconsistency and occasional typos in translated text can mislead operators during incidents.
- Broad support-matrix messaging (QEMU/machine/arch/device constraints) is high-change; translation drift is likely across releases.

### Study notes
- This chunk is strongly diagnostic-heavy and useful for mapping libvirt’s validation model.
- Useful taxonomy for architecture study:
  1. Input/schema validation (`Invalid/Malformed/Missing`)
  2. Capability gating (`not supported` by driver/arch/machine/QEMU)
  3. Security/authz/TLS/cert checks
  4. Migration compatibility diff engine (`Target ... source ...`)
- For deeper research, compare with source English catalogs and inspect `fuzzy` + untranslated entries as maintenance hotspots.

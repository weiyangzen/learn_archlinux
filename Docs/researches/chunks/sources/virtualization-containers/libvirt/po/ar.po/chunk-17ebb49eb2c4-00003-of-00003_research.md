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

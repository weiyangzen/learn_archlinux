## CHUNK Notes — `sources/virtualization-containers/libvirt/po/as.po` (bytes 524288–786432)

### Purpose
This chunk is part of libvirt’s Assamese gettext catalog for user-facing and operator-facing text (`msgid`/`msgstr`).  
It covers a dense set of runtime errors, capability checks, and virsh/virt-admin command help around operations starting roughly from `R` through `X` (reset/restore/save/snapshot/start/stop/storage/TLS/TPM/USB/URI/Unable to.../Unknown.../Unsupported.../XML...).

### Important symbols/configuration patterns
- `#, c-format` / `#, sh-format`: strings require strict placeholder preservation (`%1$s`, `%1$d`, `%1$llu`, `$name`, `$uri`).
- `#, fuzzy`: translation marked uncertain/outdated; needs review.
- Empty `msgstr ""`: untranslated entries remain in this chunk.
- Many policy/feature/config terms appear and should stay consistent across translations:
  - migration knobs (`--postcopy`, downtime, compression, bandwidth)
  - security/auth (`TLS`, `SASL`, certificates, ACL, SELinux, AppArmor, secure boot)
  - device/bus models (`SCSI`, `SATA`, `TPM`, `USB`, `VFIO`, `virtio`, `PCI`)
  - daemon/admin surfaces (`threadpool`, client limits, authorization-required messages)
  - URI/transport semantics (`qemu:///embed`, `secret:///embed`, UNIX/TCP/TLS).

### Dependencies and integration role
- This file integrates with libvirt i18n via gettext at build/runtime.
- Messages map to many subsystems: virsh CLI, virt-admin, qemu driver, network/storage backends, security stack, migration engine.
- Correctness here directly affects operator diagnostics, API/CLI usability, and support workflows in Assamese locales.

### Risks observed in this chunk
- Placeholder safety risk: many formatted strings; any `%` token mismatch can break runtime formatting or produce wrong diagnostics.
- Coverage risk: numerous `fuzzy` and empty `msgstr` entries indicate incomplete/stale localization.
- Semantic drift risk: newer concepts (`passt`, resctrl, threadpool/client-limits, modern TPM/secure-boot constraints) may be untranslated or inconsistently rendered.
- Quality issues visible in some entries:
  - repeated fragments/duplication in some Assamese outputs
  - occasional likely mistranslations (source/target meaning shifts)
  - inconsistent terminology for the same domain concepts (device, domain, pool, state).

### Study notes
- Prioritize review of:
  1. all `c-format`/`sh-format` entries (placeholder parity check),
  2. all `fuzzy` + empty `msgstr`,
  3. high-impact operational paths (`Unable to...`, `Unknown...`, `Unsupported...`, authorization strings).
- Build a terminology glossary for repeated core terms (domain, pool, volume, migration, snapshot, controller, interface, authorization) to improve consistency across the whole `as.po`.


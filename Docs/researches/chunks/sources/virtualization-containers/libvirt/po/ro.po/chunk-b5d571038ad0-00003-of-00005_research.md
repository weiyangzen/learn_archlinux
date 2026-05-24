## `sources/virtualization-containers/libvirt/po/ro.po` (chunk `00003/00005`)

### Purpose
This chunk is Romanian localization data for libvirt/libvirtd/virsh/virt-admin messages, especially runtime errors, authorization prompts, migration checks, and device/config validation diagnostics.

### Important Symbols / Configuration Surface
- Format markers and placeholders are critical:
  - `#, c-format`, `#, sh-format`
  - Positional args like `%1$s`, `%2$d`, `%1$llu`, `%1$zu`
- Recurring policy/flag/config terms exposed to users:
  - `VIR_DOMAIN_AFFECT_LIVE`
  - URI constraints (`qemu:///embed`, `secret:///embed`)
  - TLS/PKI paths and checks (`backup_tls_x509_cert_dir`, CA/client/server cert/key permission guidance)
  - Migration/compression knobs (`post-copy`, `xbzrle`, `zlib`, `zstd`, parallel migration)
- Large validation/error families in this slice:
  - “Target … does not match source …” (CPU, NUMA, TPM, USB, disks, timers, controllers, sysinfo)
  - “Unsupported …”, “Unknown …”, “Unable to …”, “cannot …”

### Dependencies and Cross-Subsystem Signals
- Depends on GNU gettext PO pipeline (`msgid`/`msgstr`) and libvirt message catalogs.
- Strong coupling to many backends/subsystems by referenced strings:
  - QEMU/KVM, Xen, VirtualBox, vCenter, VFIO, TPM, SELinux/AppArmor
  - Storage pools/volumes, network bridges/OVS, TLS/X.509, guest agent RPC
- Indicates integration with authorization/policy layers (many “requires authorization” strings).

### Integration Role
- Provides operator-facing text for CLI and daemon workflows:
  - lifecycle operations (start/stop/suspend/undefine/update)
  - migration compatibility and failure reasons
  - security/cert validation instructions
  - device attach/detach/config mutation failures
- This is not logic code, but it directly affects debuggability and admin UX quality across libvirt tools.

### Risks Observed in This Chunk
- Placeholder integrity risk: any mismatch in `%n$` variables or type (`%d` vs `%s`) can break runtime formatting.
- Translation consistency risk:
  - Mixed terminology and occasional awkward/inconsistent phrasing.
  - Typos exist in source msgids too (for example “Unnkown”), which may propagate confusion.
- Coverage risk at chunk boundary:
  - The end enters a sequence where `msgstr` appears empty/incomplete in this partial view; may indicate untranslated entries in later chunk or just truncation by chunk split.
- High-volume near-duplicate diagnostics increase chance of subtle translation drift across similar errors.

### Study Notes
- For future review/QA, prioritize:
  - format-string validation (`msgfmt --check-format`)
  - consistency checks for repeated templates (“Target X does not match source Y”)
  - security-sensitive guidance text (TLS cert/key permission commands)
  - operational verbs tied to authorization (“requires authorization”) for precise admin meaning.

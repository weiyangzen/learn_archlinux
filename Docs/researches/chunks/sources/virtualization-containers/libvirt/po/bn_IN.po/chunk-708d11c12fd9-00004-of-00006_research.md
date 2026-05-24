## `sources/virtualization-containers/libvirt/po/bn_IN.po` (CHUNK `chunk-708d11c12fd9-00004-of-00006`)

### Purpose
- Bengali (`bn_IN`) gettext catalog for libvirt/virsh user-facing text.
- This chunk is heavily focused on:
  - runtime errors (`could not...`, `failed to...`, `invalid...`, `missing...`, `malformed...`)
  - CLI command/help descriptions (`create`, `delete`, `list`, `migrate`, snapshot/checkpoint operations)
  - domain/device/network/storage/migration event and status messages.

### Important symbols/config patterns
- `msgid` = source English string; `msgstr` = Bengali translation.
- Frequent `#, c-format` and positional placeholders (`%1$s`, `%2$d`, `%1$llu`): translation must preserve format placeholders exactly.
- Many entries are `#, fuzzy` or empty `msgstr ""`, indicating untranslated or review-needed strings.
- Mixed technical namespaces visible in messages: `QEMU`, `Xen/libxenlight`, `RBD/RADOS`, `iSCSI`, `vhostuser`, `NUMA`, `IOMMU`, `guest agent`, `TLS`, `SASL`, `dnsmasq`, `firewalld`.

### Dependencies
- GNU gettext/libintl toolchain (`.po` consumption and runtime locale lookup).
- Depends semantically on libvirt subsystems that emit these strings (driver layers, virsh command handlers, migration/storage/network backends).
- Formatting safety depends on strict compatibility with C `printf`-style substitution.

### Integration role
- Acts as localization layer between libvirt internals and Bengali-speaking operators.
- Affects UX and operability in:
  - CLI command discovery/help
  - debugging via error diagnostics
  - interpreting migration/snapshot/device lifecycle events.

### Risks
- `fuzzy` or empty translations can cause inconsistent language output (English fallback mixed with Bengali).
- Placeholder mismatch risk in translated `c-format` entries can cause runtime formatting errors or misleading output.
- Terminology inconsistency across storage/network/migration domains may reduce troubleshooting clarity.
- Chunk starts mid-string (boundary artifact), so line-level continuity/review must be done on full file.

### Study notes
- Prioritize QA on high-impact families present here:
  - `failed to...`, `invalid...`, `missing...` diagnostics
  - snapshot/checkpoint and migration command strings
  - storage/network device hotplug/hotunplug constraints.
- Run gettext validation checks (`msgfmt --check-format`) on full file to catch placeholder issues.
- Track and resolve `fuzzy` entries systematically, especially for operational/error paths.

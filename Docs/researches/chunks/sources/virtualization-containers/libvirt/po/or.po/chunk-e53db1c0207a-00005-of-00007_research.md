## `sources/virtualization-containers/libvirt/po/or.po` (CHUNK `chunk-e53db1c0207a-00005-of-00007`)

**Purpose**
- Odia (`or`) gettext catalog for libvirt/virsh messages.
- This chunk is a mid-file slice (starts/ends inside entries) covering many runtime errors, validation diagnostics, and CLI help strings.

**Important symbols/configuration**
- `msgid` = source English string; `msgstr` = Odia translation.
- Flags seen here:
- `#, c-format`: entry contains printf-style placeholders (`%1$s`, `%1$d`, `%2$u`, etc.); placeholder integrity is critical.
- `#, fuzzy`: translation marked uncertain/outdated.
- Many entries have empty `msgstr ""` (untranslated in this locale snapshot).

**Dependencies**
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and libvirt i18n build/install path.
- Runtime locale selection (`LANG/LC_MESSAGES`) in libvirt daemons and virsh clients.
- Tight coupling to source code message keys in libvirt C modules (migration, qemu capability checks, hostdev, storage, networking, guest agent, snapshots, CLI option parser).

**Integration role**
- Provides localized operator-facing output for:
- Virsh command descriptions/options (`list`, `migrate`, `get/set`, snapshot/checkpoint verbs).
- Validation and failure paths (invalid/missing XML attributes, unsupported feature combinations).
- QEMU/libxenlight/driver capability and migration lifecycle errors.

**Risks**
- `fuzzy` or empty translations cause mixed-language UX and reduced clarity.
- Placeholder mismatch in `c-format` entries can break formatting at runtime or produce wrong diagnostics.
- Large churn area: new features (post-copy migration, SGX/SEV, iothreads, vhostuser, firmware/NVRAM rules) increases stale-translation risk.

**Study notes**
- This chunk is especially useful for mapping libvirt feature surface by message taxonomy:
- Migration/post-copy/tunnel/TLS/NBD behavior.
- Host/guest capability gating (QEMU binary support checks).
- XML schema constraints (`missing/invalid/malformed` families).
- Device classes: hostdev, network ports/filters, memory hotplug/NVDIMM, iothreads, graphics, storage backends.
- For audit passes, prioritize `fuzzy` + empty `msgstr` + `c-format` entries first.

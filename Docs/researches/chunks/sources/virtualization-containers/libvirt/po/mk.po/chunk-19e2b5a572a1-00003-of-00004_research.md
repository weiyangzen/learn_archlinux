### CHUNK: `sources/virtualization-containers/libvirt/po/mk.po` (bytes 524288–786432)

**Purpose**
- This is a GNU gettext `.po` localization segment for libvirt (Macedonian, `mk`), mapping English `msgid` runtime/CLI strings to localized `msgstr`.
- The chunk heavily covers operational/error text for `virsh` and libvirt drivers (domain lifecycle, migration, storage, network, snapshots, device hotplug, auth, parsing).

**Important symbols / configuration**
- `msgid` / `msgstr`: source string and translation target.
- `#, c-format`: marks format-string entries; placeholders like `%1$s`, `%2$d` must be preserved exactly.
- `#, fuzzy`: translation flagged as uncertain/outdated.
- Many entries have empty `msgstr ""` here, meaning untranslated in this snapshot.
- Strings include command help/options and low-level diagnostics; consistency matters across CLI UX.

**Dependencies**
- GNU gettext toolchain (`msgfmt`, merge/update workflows).
- Libvirt/virsh runtime emits these keys from C code paths.
- Formatting correctness depends on C printf-style argument ordering and types.

**Integration role**
- User-facing localization layer for libvirt tooling and daemon messages.
- Affects:
  - `virsh` command help/usage text.
  - Error reporting from hypervisor backends (QEMU/Xen/libxl/network/storage).
  - Operational observability during migration/snapshot/attach/detach flows.

**Risks**
- Empty or fuzzy translations degrade UX (fallback to English, mixed-language output).
- Placeholder mismatch in `c-format` strings can cause runtime formatting errors or wrong data insertion.
- Subtle semantic drift in high-stakes messages (migration/snapshot/storage errors) can mislead operators.
- Large volume of near-duplicate error strings increases translation consistency risk.

**Study notes**
- This chunk is useful for feature-surface mapping: many strings enumerate supported/unsupported combinations (disk bus, snapshot modes, migration flags, backend limitations).
- Dense coverage of “missing/invalid/malformed” messages reveals validation boundaries and expected XML/JSON schema points.
- For source research, correlate recurring phrasing (e.g., migration/disk/network families) back to validation and driver modules to understand failure taxonomy.

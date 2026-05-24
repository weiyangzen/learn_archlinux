### CHUNK Notes — `sources/virtualization-containers/libvirt/po/pa.po` (bytes `1048576-1310720`)

**Purpose**
- This chunk is Punjabi (`pa`) localization data for libvirt, mapping English `msgid` strings to Punjabi `msgstr`.
- Content is heavily focused on validation errors, capability checks, and CLI help text across domain, migration, storage, network, memory, and security workflows.

**Important symbols / structure**
- `msgid` / `msgstr`: source string to translation mapping.
- Flags:
  - `#, c-format`: string contains positional format placeholders like `%1$s`, `%2$d`.
  - `#, fuzzy`: translation is marked uncertain/outdated.
- Many entries have empty `msgstr ""`, indicating untranslated strings in this chunk.
- Positional placeholders (`%1$s`, `%1$u`, etc.) must be preserved exactly.

**Dependencies**
- GNU gettext PO tooling (merge/update/compile flow).
- Upstream libvirt source strings (daemon, drivers, virsh CLI/QEMU integration).
- Runtime locale/i18n path where compiled message catalogs are loaded.

**Integration role**
- These messages are shown to operators/admins via libvirt APIs and virsh outputs.
- They directly affect debuggability for failures like migration issues, QEMU capability mismatches, malformed XML/JSON, and missing config attributes.

**Risks observed in this chunk**
- High number of `fuzzy` and untranslated entries can cause mixed-language UX and lower troubleshooting quality.
- Any placeholder mismatch in `c-format` entries can cause runtime formatting errors.
- Some translated strings appear semantically drifted from source intent, risking misleading diagnostics.
- Rapidly evolving features (SEV/SGX, post-copy migration, vhostuser/virtiofs, iothreads) show many untranslated/uncertain strings.

**Study notes**
- This chunk is a good map of libvirt’s failure surface: input validation (`invalid/malformed/missing`), capability gating (`not supported by this QEMU binary`), and resource/state constraints.
- For review priority: check `fuzzy` + empty `msgstr` first, then verify all `c-format` placeholder fidelity.
- Useful thematic buckets in this chunk: migration, memory hotplug/NVDIMM, network ports/filters, storage backends/protocols, and QEMU capability cache parsing.

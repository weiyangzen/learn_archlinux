### `sources/virtualization-containers/libvirt/po/de.po` (CHUNK `chunk-ce20cd40c8dc-00003-of-00005`)

**Purpose**
- This chunk is part of libvirt’s German gettext catalog (`de.po`), mapping English runtime/CLI messages (`msgid`) to German translations (`msgstr`).
- The sampled region is heavily error/diagnostic text (`Unable to...`, `Unknown...`, `Unsupported...`, `failed to...`) plus virsh/virt-admin usage/help strings.

**Important symbols/configuration**
- `msgid` / `msgstr`: source string to localized output.
- Flags:
  - `#, c-format` and `#, sh-format`: format-checked strings with placeholders.
  - `#, fuzzy`: translation is tentative/outdated and needs review.
- Positional format tokens are common: `%1$s`, `%2$d`, `%1$llu`, etc.; order and type must remain compatible.
- Multiline help text includes embedded newlines (`\n`) and command templates, which are format-sensitive.

**Dependencies and integration role**
- Depends on gettext/i18n loading in libvirt tooling and daemons.
- Integrates across many libvirt subsystems visible in this chunk: QEMU/Xen/VirtualBox paths, migration, snapshots/checkpoints, networking, storage (RBD), security (SELinux/AppArmor/TLS/SASL), cgroups, and device hotplug paths.
- Affects operator-facing UX in `virsh`, `virt-admin`, and daemon logs/errors.

**Risks**
- Many `msgstr ""` entries indicate untranslated output (English fallback at runtime).
- Numerous `fuzzy` entries may be semantically stale, especially for newer features (checkpoint, vfio, vhostuser, launch security, cloud-hypervisor).
- Placeholder mismatch risk in formatted strings can cause incorrect output or runtime format issues.
- Terminology drift/inconsistency risk (`snapshot` vs `checkpoint`, technical verbs like `undefine`, `throttle`, `pivot`, etc.).

**Study notes**
- High-priority review targets: all `fuzzy` + empty `msgstr` in this chunk.
- Validate placeholder parity (`%...`) between `msgid` and `msgstr` for every `c-format`/`sh-format` entry.
- Keep CLI/help strings exact in structure (options, spacing, line breaks), since these are user-invocation references.
- Given this is a mid-file chunk, treat conclusions as partial and defer global consistency checks (plural forms/header rules) to full-file review.

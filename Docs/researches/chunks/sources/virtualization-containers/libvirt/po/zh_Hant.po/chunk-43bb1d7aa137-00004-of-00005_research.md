## File: `sources/virtualization-containers/libvirt/po/zh_Hant.po` (chunk `43bb1d7aa137-00004-of-00005`)

### Purpose
This chunk is part of libvirt’s Traditional Chinese gettext catalog. It maps English runtime/UI strings (`msgid`) to Traditional Chinese translations (`msgstr`), covering daemon errors, driver validation failures, and `virsh`/`virt-admin` CLI help and event output.

### Important symbols and configuration surface
- PO primitives: `msgid`, `msgstr`, source refs `#:` and formatting flags like `#, c-format`.
- Positional format placeholders are heavily used (`%1$s`, `%2$d`, `%1$llu`), plus embedded newlines in multi-line event text.
- Major semantic clusters in this chunk:
  - Domain/network/node/pool/secret event messages (`event '...' for domain ...`).
  - Validation failures (`invalid ...`, `missing ...`, `only ... supported`).
  - Migration/snapshot/hotplug constraints (live/offline migration, internal/external snapshots, post-copy, iothreads, hostdev, TPM, NVRAM).
  - Storage/backend protocol errors (RBD, iSCSI, NFS, Gluster, qcow2/raw constraints).
  - CLI option/help text for `virsh` commands.

### Dependencies
- GNU gettext runtime and locale selection (`zh_Hant`).
- Extraction pipeline from C sources (`xgettext`/build tooling) using source references to `src/*` and `tools/*`.
- Strong coupling to libvirt format-string contracts in C code (`c-format` placeholders must stay exact).

### Integration role
- User-facing localization layer for both:
  - CLI tools (`virsh`, `virt-admin`, `vsh`).
  - Core/libvirt driver error paths (QEMU, LXC, libxl, network/storage/node-device subsystems).
- Acts as a cross-module UX consistency layer: identical English error families become consistent translated terminology.

### Risks
- Many entries in this slice show empty `msgstr`, implying untranslated fallback to English.
- Placeholder mismatch risk is high due to positional specifiers and multiline formatting.
- Ambiguous short strings (`no`, `failed`, `internal`) need context-sensitive translation to avoid incorrect tone/meaning.
- Terminology drift risk across subsystems (e.g., snapshot vs checkpoint, hostdev vs interface, migration states).

### Study notes
- Treat this chunk as a taxonomy map of libvirt failure/validation surfaces; it’s useful for quickly identifying feature boundaries and unsupported combinations.
- Prioritize QA on:
  - `c-format` placeholder integrity.
  - Event message line breaks and indentation.
  - Highly repeated prefixes (`failed to`, `missing`, `invalid`, `only ... supported`) for translation consistency.

### CHUNK Notes — `sources/virtualization-containers/libvirt/po/kn.po` (`chunk-f5a588b11a5d-00005-of-00008`)

**Purpose**
- This is a GNU gettext PO localization segment for Kannada (`kn`) in libvirt.
- It maps English runtime/UI strings (`msgid`) to Kannada translations (`msgstr`) used across libvirt/virsh error reporting and CLI help.

**Important symbols / configuration patterns**
- `msgid` / `msgstr`: source string and localized output.
- `#, c-format`: format-string entries with positional placeholders like `%1$s`, `%2$d`, `%1$llu`; translators must preserve placeholder structure.
- `#, fuzzy`: translation marked uncertain/outdated and needs review.
- Many `msgstr ""` entries indicate untranslated strings (fallback likely stays English at runtime).
- Content covers command help text, state names, and detailed errors.

**What this chunk covers functionally**
- Heavy concentration on:
  - Disk/storage ops (snapshots, iothreads, backing stores, RBD, vhostuser constraints).
  - Domain lifecycle/migration events and failure paths.
  - Device hotplug/hotunplug validation.
  - Parsing/validation errors (`invalid ...`, `missing ...`, `malformed ...`, `failed to ...`).
  - virsh listing/filter options (`list domains`, checkpoints/snapshots filters, etc.).

**Dependencies**
- gettext toolchain/runtime (`libintl`) and locale loading.
- Tight coupling to libvirt source strings: if upstream `msgid` changes, translations become stale/fuzzy/unmatched.
- Runtime components referenced by text include QEMU, Xen/libxenlight, cgroups/BPF, network backends, storage backends.

**Integration role**
- User-facing localization layer for CLI and daemon messages.
- Improves operability for Kannada users during normal administration and troubleshooting.
- Critical in error-heavy workflows (migration/storage/network failures) where precise wording matters.

**Risks observed in this chunk**
- High count of fuzzy/untranslated entries can cause mixed-language UX and inconsistent troubleshooting guidance.
- Placeholder-sensitive messages are high risk: any `%N$...` mismatch can break formatting or produce wrong diagnostics.
- This chunk starts/ends mid-stream; manual edits here can accidentally corrupt PO syntax if context boundaries are not preserved.

**Study notes**
- Prioritize QA on `c-format` entries and high-impact domains (migration, snapshot, storage failures).
- Run `msgfmt --check` and placeholder consistency checks after edits.
- Review fuzzy entries first; then fill empty `msgstr` for commonly encountered virsh/libvirt operations.

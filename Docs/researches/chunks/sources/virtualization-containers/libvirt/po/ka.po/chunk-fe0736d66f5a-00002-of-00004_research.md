## `sources/virtualization-containers/libvirt/po/ka.po` (chunk `00002/00004`)

- **Purpose**
  - Georgian (`ka`) gettext catalog for libvirt user-facing text.
  - This chunk is dominated by `msgid`/`msgstr` pairs for runtime errors, capability/validation messages, and virsh/virt-admin command help text.

- **Important symbols / format rules**
  - `msgid` = source English string; `msgstr` = Georgian translation (many still empty in this chunk).
  - `#, c-format` / `#, sh-format` markers indicate printf/shell placeholders must be preserved exactly (e.g., `%1$s`, `%2$d`, `%1$llu`).
  - Many strings are strict validation text (`Only ... supported`, `Unable to ...`, `Unsupported ...`, `cannot ...`) and migration/device compatibility diagnostics.
  - Some entries already translated, confirming active but incomplete localization coverage.

- **Dependencies**
  - GNU gettext localization pipeline (`po` files compiled to `.mo`).
  - Libvirt codebase message emission sites (virsh CLI, daemon, drivers such as QEMU/Xen/VZ/network/storage/security paths).

- **Integration role**
  - Provides localized output for CLI/help/errors when Georgian locale is active.
  - Central to operator UX: storage, networking, migration, snapshots, security/TLS, authorization, and device hotplug flows.

- **Risks**
  - Empty `msgstr` entries fall back to English, causing mixed-language UX.
  - Placeholder/order mistakes in translated `c-format` strings can cause runtime formatting issues.
  - High-density technical wording increases risk of mistranslation (especially constraints/ranges and negations like “not supported” vs “required”).
  - Chunk boundary truncation means context for adjacent entries is incomplete here; avoid over-interpreting missing neighbors.

- **Study notes**
  - This segment is useful for subsystem mapping: recurring terms expose libvirt surface areas (migration, CPU topology, PCI/SCSI/USB, auth/TLS, snapshots, network filters).
  - Prioritize review of formatted and safety-critical strings first (`authorization`, `TLS`, `migration`, `cannot/unsupported` families).
  - Keep positional placeholders unchanged and verify with gettext checks (`msgfmt --check-format`) during localization QA.

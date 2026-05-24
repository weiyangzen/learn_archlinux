## Chunk Notes: `sources/virtualization-containers/libvirt/po/el.po` (`chunk-4014c84dd73f-00003-of-00004`)

**Purpose**
- This chunk is part of libvirt’s Greek gettext catalog (`.po`) for user-facing CLI/runtime messages.
- It localizes a wide range of operational text: command help, validation errors, migration/snapshot/storage/network/domain lifecycle messages, and QEMU/libvirt backend failures.

**Important symbols/configuration**
- Core gettext fields appear repeatedly:
  - `msgid` = source English string.
  - `msgstr` = Greek translation target.
  - Flags like `#, c-format` indicate printf-style placeholder validation requirements.
  - Flags like `#, fuzzy` mark uncertain/outdated translations.
- Many entries in this chunk have empty `msgstr`, so translation coverage is incomplete here.
- Placeholder-heavy messages (`%1$s`, `%2$d`, etc.) are common and must preserve ordering/types exactly.

**Dependencies**
- Depends on gettext tooling/runtime behavior (`msgfmt`, locale catalogs).
- Tightly coupled to libvirt/virsh message keys in source code; catalog correctness depends on upstream string stability.
- Format-checking depends on `c-format` compliance and plural/context rules in gettext workflow.

**Integration role**
- Acts as a presentation layer for diagnostics/help emitted by libvirt components (domain, network, storage, migration, device hotplug, auth, security labels, QEMU monitor interactions).
- Improves operator usability in Greek locales without changing core execution logic.

**Risks**
- Empty `msgstr` entries cause fallback to English, giving mixed-language UX.
- `fuzzy` entries may be semantically stale after upstream msgid changes.
- Any placeholder mismatch in translated `c-format` strings can cause runtime formatting errors or broken diagnostics.
- Highly technical terms (migration, snapshots, hostdev, iothreads, cgroups, SEV/SGX) are easy to mistranslate and can mislead troubleshooting.

**Study notes**
- Prioritize audit of `#, c-format` + `#, fuzzy` entries first.
- Run strict catalog checks (`msgfmt --check-format --check`) before shipping locale updates.
- For consistency, align terminology for recurring objects: domain, pool, volume, snapshot, checkpoint, interface, hostdev, migration, and security label.
- Because this is chunk 3/4, final quality conclusions should wait until all chunks of `el.po` are reviewed.

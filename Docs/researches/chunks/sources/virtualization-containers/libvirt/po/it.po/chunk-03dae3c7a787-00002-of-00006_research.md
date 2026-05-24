## `sources/virtualization-containers/libvirt/po/it.po` (chunk `03dae3c7a787-00002-of-00006`)

**Purpose**
- This chunk is part of libvirt’s Italian gettext catalog, mapping English `msgid` runtime/CLI strings to Italian `msgstr`.
- It covers a large error/diagnostic surface: parsing, device setup, migration, auth, networking, storage, NUMA/CPU, snapshots, and virsh command help text.

**Important symbols/configuration**
- `msgid` / `msgstr`: source-to-translation key/value pairs.
- Flags:
  - `#, c-format` and `#, sh-format`: format-string semantics; placeholders like `%1$s`, `%2$d` must be preserved.
  - `#, fuzzy`: translation is uncertain/outdated and needs review.
- Some entries in this chunk appear untranslated (`msgstr ""`), indicating pending localization.

**Dependencies**
- GNU gettext toolchain and PO validation (`msgfmt`-style checks).
- Libvirt source code message IDs must remain stable enough for translation reuse.
- Runtime locale plumbing in libvirt/virsh for selecting this catalog.

**Integration role**
- Directly shapes user-facing UX for Italian users across daemon errors, driver capability checks, and CLI command descriptions.
- Strongly coupled to many subsystems (QEMU/Xen/LXC, storage pools/volumes, network filters/ports, migration, security policies).

**Risks**
- Placeholder/order mismatch in `c-format` strings can break output or cause runtime formatting issues.
- `fuzzy` entries can produce misleading or stale messages.
- Untranslated strings create mixed-language output and inconsistent operator experience.
- Terminology drift across subsystems (e.g., snapshot/save/migration verbs) can reduce clarity.

**Study notes**
- This chunk is effectively a cross-subsystem error lexicon; useful for identifying operational pain points by frequency of “Failed/Invalid/Missing/No…” patterns.
- High-value QA targets: all `fuzzy` + empty `msgstr` + complex formatted messages with multiple indexed placeholders.

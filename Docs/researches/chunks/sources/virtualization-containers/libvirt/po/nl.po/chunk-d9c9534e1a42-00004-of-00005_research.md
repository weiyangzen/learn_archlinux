## `sources/virtualization-containers/libvirt/po/nl.po` (CHUNK `chunk-d9c9534e1a42-00004-of-00005`)

- **Purpose**: This chunk is part of libvirt’s Dutch (`nl`) gettext catalog, mapping English runtime/CLI strings (`msgid`) to Dutch translations (`msgstr`) for errors, warnings, and command help text.

- **Important symbols/config**:  
  - `msgid` / `msgstr` pairs define source-to-translation mapping.  
  - Format placeholders are heavily used: `%1$s`, `%1$d`, `%1$zu`, etc.  
  - `#, fuzzy` marks uncertain/outdated translations needing review.  
  - `#~` marks obsolete/deprecated entries retained by gettext tooling.  
  - Many entries have empty `msgstr ""`, indicating untranslated strings in this chunk.

- **Dependencies**: Relies on GNU gettext/libintl workflow (`xgettext`/`msgmerge`/`msgfmt`) and on libvirt source code emitting stable message IDs. Placeholder syntax must match C `printf`-style formatting expectations.

- **Integration role**: This file is the localization layer for libvirt/virsh UX. When Dutch locale is active, these strings are shown for domain/network/storage/migration/QEMU capability parsing, validation failures, and operational state reporting.

- **Risks**:  
  - Empty translations cause English fallback or mixed-language UX.  
  - `fuzzy` translations may be semantically stale after upstream `msgid` changes.  
  - Placeholder mismatch risk (type/order/count) can cause malformed output or runtime formatting issues.  
  - This chunk includes many high-frequency diagnostics (`missing`, `unsupported`, `unknown`, `unable to`), so quality issues here have broad user impact.

- **Study notes**:  
  - Message families are strongly patterned by parser/validator outcomes: “missing …”, “unsupported …”, “unknown …”, “unexpected …”, “unable to …”.  
  - Coverage spans key libvirt subsystems: QEMU capabilities, migration modes, storage backends, network/port/NWFilter, snapshots/checkpoints, device hotplug/topology.  
  - Because this is a partial chunk (starts/ends mid-flow), metadata/header context and exact source references are not visible here.

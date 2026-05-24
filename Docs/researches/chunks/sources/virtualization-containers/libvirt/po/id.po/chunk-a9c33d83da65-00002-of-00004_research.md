## `sources/virtualization-containers/libvirt/po/id.po` (chunk `00002/00004`)
**Purpose**
- This chunk is part of libvirt’s Indonesian gettext catalog (`id.po`), mapping English `msgid` runtime/CLI strings to Indonesian `msgstr`.
- It mainly covers operational/error/help text for domain lifecycle, migration, storage, network, PCI/USB/SCSI, TLS/auth, snapshots/checkpoints, and capability validation.

**Important symbols/configuration**
- PO structure: `msgid` (source string) + `msgstr` (translation).
- Format flags appear heavily: `#, c-format`, `#, sh-format`, `#, fuzzy`.
- Positional placeholders are pervasive (`%1$s`, `%2$d`, `%1$llu`), requiring strict placeholder parity in translations.
- Many entries in this chunk have empty `msgstr ""` (untranslated) and some are marked `fuzzy` (needs review).

**Dependencies**
- GNU gettext/libintl PO compilation and runtime locale selection.
- Libvirt/virsh/virt-admin code paths that emit these exact message keys.
- Build/release tooling that compiles PO to MO and ships locale assets.

**Integration role**
- Provides Indonesian UX for diagnostics and command help across libvirt daemons/tools.
- Acts as a thin localization layer only; behavior is defined in C code, while this file controls displayed language and clarity.

**Risks**
- Empty or fuzzy translations cause mixed-language output and inconsistent operator experience.
- Placeholder mismatch in translated strings can trigger formatting/runtime issues.
- Error text here includes security/authorization/TLS guidance; weak or stale translation can mislead troubleshooting.
- Because this is only one chunk, consistency with other chunks (terminology, style, placeholder use) remains an open quality risk.

**Study notes**
- High concentration of “Unsupported/Unable to/Unknown/cannot …” strings indicates this section is heavily diagnostic.
- Repeated subsystem patterns suggest useful future QA passes by category (migration, storage, network, security, device hotplug).
- Prioritize review of `fuzzy` entries and all `c-format`/`sh-format` rows before translation completeness passes.

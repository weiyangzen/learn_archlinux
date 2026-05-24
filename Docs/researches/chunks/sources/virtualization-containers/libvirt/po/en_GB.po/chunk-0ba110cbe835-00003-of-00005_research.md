## `sources/virtualization-containers/libvirt/po/en_GB.po` (chunk `00003/00005`)

**Purpose**
- GNU gettext PO catalog for libvirt’s `en_GB` locale, mapping `msgid` (source strings) to UK-English `msgstr` output.
- This chunk is dominated by operational/error text and virsh/virt-admin help/CLI strings (roughly `Unable...`, `Unknown...`, `Unsupported...`, `cannot...`, `failed to...`).

**Important symbols / configuration patterns**
- `#, c-format` / `#, sh-format`: marks printf/shell-style placeholders that must be preserved.
- Positional placeholders like `%1$s`, `%2$d`, `%1$llu`: reordering-safe formatting contracts with C callers.
- `#, fuzzy`: translation marked uncertain/outdated; often indicates needs review after upstream string change.
- Empty `msgstr ""`: untranslated entries (runtime typically falls back to source `msgid`).
- Domain-specific namespaces appear via message text: QEMU, Xen, VFIO, SELinux, AppArmor, cgroups, OVS, RBD, TLS, migration/checkpoints/snapshots.

**Dependencies**
- Depends on gettext tooling/runtime (`msgfmt`, `libintl`) and libvirt message extraction/update flow.
- Coupled to libvirt source callsites that emit these exact `msgid`s with matching argument counts/types.

**Integration role**
- User-facing diagnostics and command help across daemon + CLI paths.
- Helps keep UK spelling/wording consistency where translated (`virtualisation`, `initialise`, etc.), while still sharing source-English base.

**Risks observed in this chunk**
- High volume of `fuzzy`/empty translations can yield mixed quality and inconsistent output.
- Placeholder mismatch risk in translated strings (type/order must match `msgid`) can cause format/runtime issues.
- Text quality defects present in source/translation corpus (example typo: `Unnkown proxy type`), which can leak to user-facing output.
- Chunk starts/ends mid-entry, so local review can miss context continuity and nearby plural/header metadata.

**Study notes**
- Prioritize QA on `fuzzy` entries with `c-format`.
- Run `msgfmt --check-format` and PO linting during updates.
- For localization research, track clusters by subsystem terms in `msgid` (networking, storage, migration, security) to map where libvirt surfaces errors most densely.

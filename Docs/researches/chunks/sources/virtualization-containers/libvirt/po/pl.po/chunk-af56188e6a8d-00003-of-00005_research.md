## `sources/virtualization-containers/libvirt/po/pl.po` (Chunk `af56188e6a8d` 00003/00005)

**Purpose**
- Polish gettext catalog segment for libvirt user-facing text: errors, capability/validation messages, migration/snapshot/storage/network diagnostics, and `virsh`/`virt-*` CLI help text.
- This chunk is a mid-file alphabetical slice (mostly `U...` through `i...` msgids), not a complete file view.

**Important symbols / configuration patterns**
- Gettext entry structure: `msgid` (English source) + `msgstr` (Polish translation).
- Flags seen: `#, fuzzy` (needs review), `#, c-format` / `#, sh-format` (format-string checked by tooling/caller contract).
- Positional format placeholders are heavily used: `%1$s`, `%1$d`, `%1$llu`, `%1$zu`, etc.; ordering must remain semantically correct in translation.
- Many entries have empty `msgstr ""` (currently untranslated in this locale section).
- Contains literal technical tokens that must remain intact: XML tags (`<dns>`, `<ip>`, etc.), CLI flags (`--live`, `--config`), protocol/driver names (`QEMU`, `VFIO`, `vhostuser`, `SASL`, `TLS`).

**Dependencies**
- GNU gettext toolchain (`msgfmt`, PO/MO generation and format checks).
- Libvirt components that call these msgids (`libvirtd`, drivers, `virsh`, `virt-admin`); runtime locale resolution maps msgid -> Polish msgstr.
- Upstream msgid stability: any source text change invalidates translation matching.

**Integration role**
- Provides operator-facing localization for critical workflows: VM lifecycle, migration, block jobs, snapshots/checkpoints, storage pools/volumes, networking, auth/authorization, and device hotplug/hotunplug.
- Affects UX and incident response quality for Polish-speaking admins using CLI and daemon logs.

**Risks**
- `fuzzy` entries may be stale/inaccurate relative to current code behavior.
- Format-specifier mismatch can cause runtime formatting failures or incorrect diagnostics.
- Empty translations cause mixed-language output (English fallback among Polish strings), reducing readability.
- High density of low-level error messages increases risk of mistranslation of nuanced state distinctions (`running` vs `active`, checkpoint vs snapshot, config vs live).

**Study notes**
- Prioritize review of `fuzzy` + empty `msgstr` entries tied to destructive/operational actions (migration abort/pivot, snapshot delete/restore, auth failures).
- Validate with format checks (`msgfmt --check-format`) and placeholder parity auditing.
- Cross-check terminology consistency for recurring nouns (`domain`, `network`, `pool`, `volume`, `checkpoint`, `snapshot`) to reduce operator confusion.


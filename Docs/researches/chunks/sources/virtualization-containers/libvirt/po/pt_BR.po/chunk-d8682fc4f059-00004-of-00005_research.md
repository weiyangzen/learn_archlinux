## `sources/virtualization-containers/libvirt/po/pt_BR.po` (Chunk `d8682fc4f059-00004-of-00005`, bytes `786432-1048576`)

**Purpose**
- This chunk is part of libvirt’s Brazilian Portuguese gettext catalog (`msgid` English source strings, `msgstr` translations).
- It localizes user-facing diagnostics/help text for `virsh`, libvirt daemons, and drivers (especially QEMU/Xen/network/storage paths).

**Important symbols/configuration**
- `#, c-format` marks format-sensitive strings with positional placeholders (`%1$s`, `%2$d`, `%1$zu`); translation must preserve placeholders and type semantics.
- `#, fuzzy` marks provisional/outdated translations needing review.
- Many entries here still have empty `msgstr ""` (untranslated) and will likely fall back to English.
- The chunk contains dense error/help text for features like migration, snapshots/checkpoints, network filters/ports, hostdev, iothreads, vhostuser, SGX/SEV, TLS, storage backends.

**Dependencies**
- GNU gettext PO workflow (`msgid`/`msgstr`, fuzzy state, format checks).
- Tight coupling to upstream libvirt source strings: when source messages change, translations become fuzzy/missing.
- Runtime depends on locale selection (`pt_BR`) and message catalog loading.

**Integration role**
- Acts as the localization layer between low-level libvirt code paths and Brazilian Portuguese operators.
- Improves operability of CLI/admin flows by translating command help, validation failures, and runtime error explanations.

**Risks**
- Placeholder mismatch in translated `c-format` strings can cause runtime formatting errors or broken output.
- Fuzzy/outdated translations can invert meaning for high-impact ops (migration, storage deletion, security flags).
- Inconsistent terminology across entries (domain/guest, snapshot/checkpoint, pool/volume) can confuse troubleshooting.

**Study notes**
- Prioritize QA on:
  - `c-format` + `fuzzy` entries.
  - Empty `msgstr` in high-frequency operational messages.
  - Newer feature areas visible in this chunk (post-copy migration, qemu capabilities cache, SGX/SEV, vhostuser, network port/filter binding).
- Use gettext validation tooling (`msgfmt --check-format`) and terminology consistency passes before release.

### `sources/virtualization-containers/libvirt/po/da.po` (chunk `524288-786432`)

**Purpose**
- Danish localization catalog for libvirt/virsh user-facing text.
- This chunk is heavily focused on operational/error messaging: domain lifecycle, migration, snapshots/checkpoints, storage/network, device hotplug, guest agent/QEMU interactions.

**Important symbols / configuration patterns**
- `msgid` (source English) and `msgstr` (Danish translation).
- Flags:
- `#, fuzzy` marks uncertain/outdated translations needing review.
- `#, c-format` marks printf-style strings with positional placeholders like `%1$s`, `%2$d`, `%2$.60s`.
- Many `msgstr ""` entries indicate untranslated strings in this chunk.
- Formatting-sensitive content appears often (`\n`, `%llu`, `%zu`, etc.), so placeholder order/type is significant.

**Dependencies**
- GNU gettext workflow (`.po` consumed into `.mo` at build/package time).
- Runtime consumers are libvirt daemon/driver layers and virsh CLI (errors, help, status/event output).
- Tight coupling to libvirt source message IDs; changes upstream require `msgmerge`/translation refresh.

**Integration role**
- Acts as the Danish language layer over a very broad libvirt feature surface (QEMU/Xen/lxc, networking, storage pools/volumes, RPC limits, security labels, migration modes).
- If translation is missing or fuzzy, users see English fallback or inconsistent mixed-language output.

**Risks**
- High untranslated density in this chunk reduces localization quality for advanced operations.
- `c-format` mistranslation risk: incorrect placeholders can break output or produce runtime format issues.
- Fuzzy entries around critical actions/errors (migration, snapshot, storage) can mislead operators.
- Similar error strings (`failed to`, `invalid`, `missing`, `unexpected`, `unknown`) are easy to translate inconsistently, harming troubleshooting clarity.

**Study notes**
- Prioritize translating high-impact operator paths first: migration, snapshot/restore, storage errors, authentication/security failures.
- Run format validation (`msgfmt --check-format`) before accepting changes.
- Standardize Danish terminology for recurring entities (`domain`, `network`, `pool`, `snapshot`, `checkpoint`, `hostdev`, `iothread`) to avoid mixed vocabulary.
- Review all `fuzzy` entries in this range as likely stale against current upstream semantics.

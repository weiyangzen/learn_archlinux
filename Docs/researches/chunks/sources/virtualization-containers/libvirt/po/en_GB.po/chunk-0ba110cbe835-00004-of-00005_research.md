## `sources/virtualization-containers/libvirt/po/en_GB.po` (chunk `786432-1048576`)

**Purpose**
- This chunk is part of libvirt’s British English gettext catalog, defining user-facing diagnostics and CLI/help text.
- It mainly covers validation and runtime error strings (`invalid`, `missing`, `unknown`, `unsupported`, `unable to...`) plus command descriptions (`list`, `set`, `start`, `snapshot`, `migration`, etc.).

**Important symbols/configuration**
- `msgid` = source string key; `msgstr` = en_GB translation.
- Flags seen:
  - `#, c-format`: string uses C printf placeholders (often positional like `%1$s`, `%2$d`).
  - `#, fuzzy`: translation may be stale or uncertain.
- Many entries have empty `msgstr ""` (not yet translated/reviewed).
- Numbered placeholders are heavily used, so argument order safety is a key concern.

**Dependencies (from content pattern)**
- Gettext/i18n toolchain (`.po` processing, msgfmt-like validation).
- libvirt subsystems referenced in messages: QEMU, libxenlight, migration, storage pools/volumes, network/nwfilter, node devices, TPM/SEV/SGX, iothreads, vhostuser, snapshots/checkpoints.
- CLI surface appears to include `virsh` command help/options and daemon/admin messages.

**Integration role**
- Central text layer for errors/help emitted across libvirt drivers and management commands.
- Provides localization boundary without changing backend logic; message IDs must stay stable for translation reuse.
- This section is especially rich in operational diagnostics, so it impacts debuggability and operator UX.

**Risks**
- Placeholder mismatch risk in `c-format` entries (runtime formatting errors or wrong values shown).
- `fuzzy`/empty translations can regress clarity or fall back unexpectedly.
- Terminology drift across subsystems (e.g., checkpoint vs snapshot, network port vs interface) can confuse users.
- Mixed wording consistency issues (US/UK spelling and legacy phrasing) may indicate partial updates.

**Study notes**
- Useful way to study this file is by grouping `msgid` prefixes:
  - `invalid/missing/unknown/unsupported/unable/unexpected` for parser+validation behavior.
  - `list/set/start/print/report` for CLI command surface.
- Track newer features by keywords in this chunk (`vhostuser`, `iothread`, `SEV/SGX`, `virtiofs`, `post-copy`) to infer active capability areas.
- For change review, prioritize `#, fuzzy` + `c-format` entries first, then empty `msgstr` items.

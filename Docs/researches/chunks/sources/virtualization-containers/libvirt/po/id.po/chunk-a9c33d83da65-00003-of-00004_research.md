## File: `sources/virtualization-containers/libvirt/po/id.po` (chunk 3/4)

- **Purpose**
  - Indonesian (`id`) gettext catalog entries for libvirt/virsh runtime and CLI text.
  - This chunk is dominated by virtualization lifecycle/error messaging: domain state, migration, snapshot, storage, network, device hotplug, QEMU/guest-agent, and validation/parsing failures.

- **Important symbols/configuration**
  - `msgid` = source English string; `msgstr` = Indonesian translation.
  - `#, c-format` marks format-string entries with positional placeholders like `%1$s`, `%2$d`; these must be preserved exactly.
  - `#, fuzzy` marks uncertain/outdated translations needing review.
  - Many entries have empty `msgstr ""` (untranslated), especially newer/complex messages.

- **Dependencies**
  - Depends on GNU gettext PO workflow (`msgid/msgstr`, flags like `fuzzy`, `c-format`).
  - Depends on libvirt source message keys remaining stable; formatting compatibility is critical with C printf-style runtime substitution.

- **Integration role**
  - User-facing localization layer for errors/help output emitted by libvirt daemons/tools (not business logic).
  - Cross-cuts most subsystems shown in this chunk: domain operations, migration modes, network/pool APIs, monitor/agent events, capability checks, and parser diagnostics.

- **Risks**
  - **Format-string safety risk:** placeholder count/order/type mismatch in translated `msgstr` can break output or crash paths.
  - **Coverage risk:** many empty translations degrade UX to mixed-language output.
  - **Staleness risk:** `fuzzy` entries may reflect obsolete semantics.
  - **Consistency risk:** repeated terms (“domain”, “pool”, “snapshot”, etc.) vary in translation quality and casing.
  - Chunk starts/ends mid-entry (e.g., starts after `managed save image"` and ends at truncated `#, c-forma`), so full-entry validation requires adjacent chunks.

- **Study notes**
  - Prioritize QA on `c-format` messages first (automatable with `msgfmt --check-format`).
  - Review high-frequency operational paths first: migration, snapshot, network/pool errors, and command help text.
  - Normalize terminology glossary for core nouns/verbs to reduce mixed phrasing.
  - Resolve `fuzzy` and empty `msgstr` in batches by subsystem to keep context coherent.

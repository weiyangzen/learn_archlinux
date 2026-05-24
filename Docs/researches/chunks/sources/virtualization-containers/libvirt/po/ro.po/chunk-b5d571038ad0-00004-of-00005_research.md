## Chunk Notes: `sources/virtualization-containers/libvirt/po/ro.po` (bytes `786432-1048576`)

### Purpose
- This chunk is part of libvirt’s Romanian gettext catalog (`.po`) and contains many `msgid` error/help/status strings with mostly empty `msgstr`.
- It covers runtime diagnostics and virsh CLI text for domain lifecycle, snapshots/checkpoints, migration, storage, networking, device hotplug, and QEMU/driver capability checks.

### Important Symbols / Configuration Cues
- Core PO markers: `msgid`, `msgstr`, `#, c-format`.
- Heavy use of positional format placeholders (`%1$s`, `%2$d`, etc.); order-sensitive for translation correctness.
- Capability/flag vocabulary appears directly in strings, e.g. `VIR_MIGRATE_*`, `VIR_DOMAIN_*`, `VIR_MEMORY_*`, `QEMU`, `libxenlight`, `vz`, `vhostuser`, `cgroup`.
- Many strings encode config expectations and constraints (TLS cert dirs, migration URI requirements, cgroup controllers, disk format restrictions, snapshot mode rules).

### Dependencies
- Depends on gettext/libintl tooling and libvirt i18n loading at runtime.
- Message content is produced by many subsystems: QEMU driver, Xen/libxenlight, storage/network drivers, virsh command layer, RPC/remote layer.
- Correct behavior depends on placeholder compatibility with source code format arguments.

### Integration Role
- User-facing boundary for low-level failures and CLI guidance: this file turns internal state/errors into localized operator messages.
- Because many `msgstr` are empty in this chunk, Romanian users will often see English fallback for these paths.

### Risks
- Placeholder mismatch risk in translated entries (`c-format`): wrong index/type can break output or produce misleading diagnostics.
- Inconsistent translation of technical terms (snapshot/checkpoint, transient/persistent, hotplug/live/persistent) can confuse operations.
- High-density error corpus means untranslated strings reduce support quality exactly where clarity is most needed.
- Security/ops-sensitive strings (TLS, auth, migration safety) need precise wording to avoid misconfiguration.

### Study Notes
- Treat this chunk as a taxonomy of libvirt failure domains; useful for mapping operational pain points by subsystem.
- Prioritize translation QA on frequently surfaced paths: migration, storage backend compatibility, snapshot operations, and device attach/detach errors.
- Build a fixed glossary for recurring terms (`domain`, `pool`, `volume`, `checkpoint`, `managed save`, `post-copy`) before bulk translation.

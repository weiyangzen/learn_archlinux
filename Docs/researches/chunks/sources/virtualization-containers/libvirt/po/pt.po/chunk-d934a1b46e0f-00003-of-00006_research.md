## File: `sources/virtualization-containers/libvirt/po/pt.po` (chunk `d934a1b46e0f-00003-of-00006`)

**Purpose**
- Portuguese (`pt`) gettext catalog for libvirt user-facing text.
- Maps English `msgid` strings to Portuguese `msgstr` for CLI output, daemon errors, validation failures, and help text.

**Important symbols/configuration in this chunk**
- `msgid` / `msgstr` pairs are the core translation mapping.
- Format markers like `#, c-format` and `#, sh-format` indicate strict placeholder semantics (`%1$s`, `%1$d`, `%1$llu`, etc.).
- Content clusters in this chunk:
- `Target ... does not match source ...` compatibility/migration validation messages.
- TLS/PKI/certificate diagnostics.
- QEMU capability/unsupported-feature messages.
- Large `Unable to ...` system/runtime failure family.
- CLI help/usage/auth/policy messages.

**Dependencies**
- Depends on gettext tooling/runtime (`xgettext`, `msgfmt`, locale loading in libvirt/virsh/virt-admin).
- Depends on source-code `msgid` stability and exact placeholder ordering.
- Indirectly coupled to many subsystems through shared error strings: migration, storage, networking, security, snapshots, device hotplug, and drivers (QEMU, Xen, VBox, bhyve, vz).

**Integration role**
- This file is a localization layer, not business logic.
- Compiled catalogs are consumed across libvirt daemons and tools so users see translated operational/diagnostic text.
- High operational surface: many strings here appear during failures, capability negotiation, and admin workflows.

**Risks observed in this chunk**
- Placeholder mismatch risk is high in `c-format` strings; any dropped/reordered specifier can break runtime formatting.
- Semantic mistranslation risk is visible in examples from this chunk, which can invert security meaning:
- `msgid`: “must not be accessible to unprivileged users” vs `msgstr` phrased as “must be accessible...”.
- `msgid`: “hasn't got a known issuer” translated as “doesn't have a known problem”.
- Terminology consistency is uneven (`porto`/`porta`, `estatuto`/`estado`, mixed phrasing), which can reduce operator clarity in incidents.

**Study notes**
- Review this chunk with `msgfmt --check-format` first, then human QA for security-sensitive and authorization/TLS strings.
- Prioritize validating translations tied to access control, certificate trust, migration safety, and destructive operations.
- Build a glossary for recurring technical terms (driver, backend, socket, snapshot, checkpoint, throttle, bridge, guest/host) to improve consistency across the full `pt.po`.

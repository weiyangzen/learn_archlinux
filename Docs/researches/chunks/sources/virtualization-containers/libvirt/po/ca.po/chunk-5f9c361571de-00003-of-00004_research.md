## File: `sources/virtualization-containers/libvirt/po/ca.po` (chunk `00003/00004`)

**Purpose**
- Catalan gettext catalog segment for libvirt/virsh user-facing text: CLI help, validation errors, runtime failures, and state/event messages.
- This chunk is lexicographically in the `c`→`q` `msgid` range, with heavy coverage of command handling, domain/network/storage/migration flows, and backend-specific capability errors.

**Important symbols/configuration**
- `msgid` / `msgstr`: source English strings and Catalan translations.
- `#, c-format`: positional format placeholders (for example `%1$s`, `%2$d`) must be preserved exactly.
- `#, fuzzy`: translation flagged as potentially outdated.
- Many `msgstr ""`: untranslated entries (will fall back to source language at runtime).
- Terminology clusters visible in this chunk: `domain`, `network`, `disk`, `snapshot`, `migration`, `qemu`, `libxenlight`, `iothread`, `vhostuser`, `SEV/SGX`, `virsh` command/help text.

**Dependencies**
- GNU gettext toolchain (`po` processing, merge/update workflows).
- libvirt source strings emitted by multiple components (virsh frontend, libvirt daemon/drivers, hypervisor backends like QEMU/Xen).
- Runtime formatting safety depends on C-side printf-style argument ordering matching translated placeholders.

**Integration role**
- Acts as the localization layer between libvirt internals and end users/operators.
- Directly affects UX for diagnostics and operability: command usage guidance, failure triage, and feature support messaging.

**Risks**
- Placeholder mismatch in `c-format` strings can cause malformed output or runtime formatting issues.
- `fuzzy`/empty translations create mixed-language output, reducing operator clarity.
- Inconsistent translation of technical terms (for example migration/disk/network states) can mislead troubleshooting.
- Large surface area of backend-specific errors increases drift risk after upstream string changes.

**Study notes**
- Prioritize QA on high-impact families in this chunk: migration, snapshot/block jobs, network/interface, and command-option validation.
- Audit `fuzzy` + empty `msgstr` first; then verify placeholder fidelity (`%1$s` order/count) before stylistic translation polish.
- Track repeated canonical phrases (for example “not supported”, “missing”, “failed to…”) to enforce consistent Catalan terminology across modules.

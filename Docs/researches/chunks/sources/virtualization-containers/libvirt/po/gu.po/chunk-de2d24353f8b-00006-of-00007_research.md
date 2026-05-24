## `sources/virtualization-containers/libvirt/po/gu.po` (chunk `de2d24353f8b-00006-of-00007`)

**Purpose**
- Gujarati gettext catalog entries for libvirt/virsh messages.
- This slice is dominated by runtime errors, validation failures, capability checks, and virsh option/help text (roughly `r` through `u` msgids).

**Important symbols/configuration**
- `msgid` = canonical English source string; `msgstr` = Gujarati translation.
- Format-critical entries marked `#, c-format` with placeholders like `%1$s`, `%2$d`, `%1$llu`.
- Quality/state markers:
  - `#, fuzzy` = translation needs review.
  - `#~` = obsolete/deprecated strings kept for history.
- Several entries have empty `msgstr` (not yet translated).

**Dependencies**
- GNU gettext toolchain and PO/MO compilation.
- Libvirt source `msgid` stability (code uses exact keys).
- Placeholder semantics must match C formatting expectations in callers.

**Integration role**
- Provides localized text surfaced by libvirt daemons/tools (especially virsh command UX and error reporting).
- Covers many subsystems: remote RPC limits, migration, snapshots/checkpoints, storage pools/volumes, QEMU capability gating, network/interface config, vCPU topology/hotplug, security labels, virtio/vhost features.

**Risks**
- Placeholder mismatch can cause runtime formatting errors or misleading output.
- Fuzzy/empty translations reduce localization quality and may fall back to English.
- Some translations appear semantically drifted in this slice (likely stale/fuzzy carryover), increasing operator confusion during incident/debug flows.
- Obsolete strings (`#~`) can mislead reviewers if treated as active.

**Study notes**
- Treat this file as a high-volume “operator-facing contract”: accuracy and placeholder integrity matter more than literal translation style.
- Prioritize QA on:
  - `c-format` entries (`msgfmt --check-format` style validation).
  - fuzzy + empty `msgstr` backlog.
  - high-impact domains (migration, storage, security, vCPU, remote limits).

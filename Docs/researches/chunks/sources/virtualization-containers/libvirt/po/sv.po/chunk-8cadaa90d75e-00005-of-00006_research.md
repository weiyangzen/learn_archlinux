## `sources/virtualization-containers/libvirt/po/sv.po` (chunk `00005/00006`)

**Purpose**
- Swedish (`sv`) gettext catalog for libvirt/virsh messages.
- This chunk is a mid/late alphabetical slice (`network...` through `wrong...`) containing CLI help text, runtime errors, validation failures, and capability/support messages.

**Important symbols/configuration**
- `msgid` is the canonical English source string; `msgstr` is Swedish translation.
- `#, c-format` marks format-string entries that must preserve placeholders like `%1$s`, `%2$d`.
- `#~` marks obsolete/deprecated translations retained for reference.
- Strings include many feature/driver gates (`not supported`, `requires`, `only ...`) and operational states (`running`, `paused`, `shutoff`, migration/snapshot/storage states).

**Dependencies**
- Depends on gettext/libintl tooling (`po` workflow, msgmerge/msgfmt).
- Coupled to libvirt source message keys across drivers (QEMU, Xen, VZ, storage/network/node device backends) and virsh command help text.
- Placeholder ordering/style implies positional `printf` support in runtime formatting.

**Integration role**
- Loaded at runtime to localize libvirt daemon/client and virsh output in Swedish.
- Provides user-facing diagnostics for core subsystems: networking, storage pools/volumes, snapshots/checkpoints, migration, security labels, CPU/vCPU, device hotplug, protocol/transport parsing.
- Helps maintain parity between English source semantics and localized operational guidance.

**Risks**
- Placeholder drift risk in `c-format` entries (count/order/type mismatch can break or misreport errors).
- Semantic drift risk for high-impact terms (`persistent`, `live`, `post-copy`, `non-shared`, `readonly`) that affect operator decisions.
- Stale `#~` entries indicate upstream churn; missed updates can leave gaps or outdated phrasing.
- Inconsistent terminology/capitalization across similar strings can reduce clarity in troubleshooting.

**Study notes**
- Useful to review by error families: `no ...`, `unsupported ...`, `unable to ...`, `unexpected ...`, `unknown ...`.
- This chunk is rich in capability-negotiation and validation constraints; it maps well to backend compatibility rules.
- For QA focus, prioritize `c-format` lines and migration/storage/security-related messages first due to operational impact.

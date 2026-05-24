### `sources/virtualization-containers/libvirt/po/ro.po` (chunk `00002/00005`)

- **Purpose**
  - Romanian gettext catalog for libvirt/virsh messages.
  - This slice is dominated by operational/error strings (`Failed to…`, `Invalid…`, `Missing…`, `No…`, `Only…`, `Start…`) and command help text.

- **Important symbols/configuration**
  - Core PO fields: `msgid` (source English), `msgstr` (Romanian translation).
  - Format markers are critical here: `#, c-format` and `#, sh-format`.
  - Positional placeholders are heavily used (`%1$s`, `%2$d`, `%1$llu`, etc.), so ordering/typing must stay exact.
  - Message families in this chunk:
    - VM/domain lifecycle, migration, snapshots, save/restore.
    - Storage pools/volumes, block jobs, I/O errors.
    - Network/interfaces/filters/ports.
    - QEMU/Xen/libxenlight/vz/OpenVZ/LXC specific capabilities and limits.
    - AuthN/AuthZ (SASL, TLS, policykit, authorization-required prompts).
    - CPU/NUMA/PCI/IOMMU validation and compatibility checks.

- **Dependencies**
  - GNU gettext toolchain (`msgfmt`, PO runtime lookup).
  - Upstream libvirt source message keys must remain stable enough for translation mapping.
  - Runtime locale environment determines whether these strings appear to users.

- **Integration role**
  - User-facing diagnostics for libvirt daemons and `virsh` CLI.
  - Bridges low-level subsystem failures (QEMU, kernel, network/storage backends) into localized operator messages.
  - Also carries CLI command descriptions/help lines used during interactive administration.

- **Risks in this chunk**
  - **Placeholder integrity risk**: any mismatch in `%` specifiers can cause formatting/runtime issues.
  - **Consistency risk**: same concepts appear across many messages; inconsistent terminology can confuse operators.
  - **Quality drift risk**: this slice shows some apparent typo-like outputs in `msgstr`; translation QA should verify grammar/spelling while preserving format tokens.
  - **Partial-chunk limitation**: cannot verify header metadata/plural rules/context comments from this excerpt alone.

- **Study notes**
  - Prioritize automated checks: `msgfmt --check-format` and placeholder diffing against `msgid`.
  - For review efficiency, audit by message family (migration/network/storage/security) rather than line-by-line only.
  - Track strings tagged `c-format`/`sh-format` first; they are highest-risk for functional regressions in localization.

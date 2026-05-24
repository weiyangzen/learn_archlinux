### [sources/virtualization-containers/libvirt/po/pt.po](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/po/pt.po) — chunk `d934a1b46e0f-00002-of-00006`

**Purpose**
- Portuguese (`pt`) gettext catalog entries for libvirt/virsh messages.
- This chunk is heavily focused on runtime failures, validation errors, capability checks, and CLI help/status strings.

**Important symbols / configuration**
- Core PO structure: `msgid` (source English) → `msgstr` (Portuguese translation).
- Format-sensitive flags are frequent:
  - `#, c-format` with positional placeholders like `%1$s`, `%2$d`, `%1$zu`.
  - `#, sh-format` for shell-substitution strings like `$uri`, `$name`.
- Message families visible in this chunk:
  - `Failed to ...` operational errors (I/O, network, storage, migration, domain lifecycle).
  - `Invalid ...`, `Missing ...`, `Malformed ...` input/config parsing errors.
  - Capability/compatibility constraints (`Only ... supported`, `not supported by this QEMU binary`, auth-required strings).
  - Virsh command descriptions (`Get...`, `List...`, `Start...`, `Save...`, etc.).

**Dependencies**
- Depends on libvirt source using gettext at runtime.
- Depends on stable placeholder semantics from C/shell format strings.
- Indirectly tied to virsh/libvirt subsystems named in strings (QEMU, Xen/libxenlight, bhyve, SR-IOV, NUMA, TLS, SASL, AppArmor/SELinux, storage/network drivers).

**Integration role**
- Provides localized operator-facing diagnostics and CLI UX for Portuguese users.
- Touches many execution paths: domain lifecycle, migration, CPU compatibility, storage/network management, security/auth, and event/reporting flows.

**Risks**
- High regression risk if placeholder order/type is altered in translation (`%1$s` etc.).
- Terminology inconsistency can confuse operators across commands (e.g., lifecycle verbs, storage/network nouns).
- Some translations appear linguistically uneven/possibly typo-prone; functional risk is low unless format tokens are affected.
- Chunk ends mid-message, so completeness/consistency for trailing entries cannot be validated from this fragment alone.

**Study notes**
- For review passes, prioritize:
  1. Format-token integrity (`c-format`/`sh-format`).
  2. Consistent virtualization vocabulary across repeated command families.
  3. Error severity clarity in `Failed/Invalid/Missing` groups.
- This chunk is a strong map of libvirt’s operational surface area; useful for tracing which subsystems expose user-facing errors.

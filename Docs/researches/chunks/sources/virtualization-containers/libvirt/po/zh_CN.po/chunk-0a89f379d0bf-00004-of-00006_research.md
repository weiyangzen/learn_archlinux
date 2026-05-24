## `sources/virtualization-containers/libvirt/po/zh_CN.po` (chunk `00004/00006`)

**Purpose**
- This is a GNU gettext PO localization segment for Simplified Chinese (`zh_CN`) in libvirt.
- The chunk is dominated by runtime/CLI diagnostics and help text (`failed to...`, `invalid...`, `missing...`, `no...`, migration/network/storage/domain operations).

**Important symbols/configuration**
- `msgid` / `msgstr`: source English string mapped to Chinese translation.
- Flags:
  - `#, c-format`: string uses printf-style placeholders and must preserve argument semantics/order.
  - `#, fuzzy`: translation is provisional and needs review.
- Placeholder style is positional (`%1$s`, `%2$d`, `%1$llu`), important for reordered translation grammar.
- Appears lexicographically ordered by English keys in this span (`f` through `s...`), useful for lookup/maintenance.

**Dependencies**
- GNU gettext toolchain (`xgettext/msgfmt`) and runtime i18n loading.
- Strong coupling to libvirt source error/report strings across subsystems (QEMU driver, migration, storage pools/volumes, network, hostdev, guest agent, security labels, cgroups, etc.).
- C format compatibility requirements between source and translation.

**Integration role**
- Provides user-facing localized output for `libvirtd`/`virsh` and related APIs when locale is `zh_CN`.
- Acts as a cross-cutting UX layer over many modules, not business logic itself.

**Risks**
- Format-string mismatch risk (wrong type/count/order of `%...`) can break message rendering or crash paths.
- Terminology drift/inconsistency across near-duplicate strings (`RBD`/`RBF` typo-like inconsistencies appear in this chunk).
- `fuzzy` entries may be outdated/incorrect.
- Translation quality impacts operator decisions in high-risk ops (migration, snapshot, storage deletion).
- Chunk start shows broken boundary bytes (`��...`), so encoding/extraction integrity should be validated in full-file context.

**Study notes**
- Useful to classify failures by prefix families:
  - `failed to...` = operation/runtime failure paths
  - `invalid...` / `malformed...` = validation/parsing boundaries
  - `missing...` / `no...` = required metadata/config discovery failures
- Good index terms for subsystem tracing: `migration`, `RBD/RADOS`, `QEMU capabilities`, `hostdev`, `iothread`, `nwfilter`, `TPM`, `SEV/SGX`, `virtiofs`, `NBD`.

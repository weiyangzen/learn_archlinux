## `sources/virtualization-containers/libvirt/po/sv.po` (CHUNK `chunk-8cadaa90d75e-00004-of-00006`)

**Purpose**
- Swedish (`sv`) gettext catalog for libvirt/virsh-facing text.
- This chunk is dominated by operational/error strings for domains, snapshots, storage, networking, migration, guest agent, and device hotplug flows, plus CLI help text.

**Important symbols / configuration seen**
- `msgid` (source English) ↔ `msgstr` (Swedish translation) pairs.
- Frequent `#, c-format` markers indicate printf-style substitution must be preserved exactly.
- Positional placeholders like `%1$s`, `%2$d`, `%1$llu`, `%1$zu` are heavily used.
- XML-like literals and CLI flags appear in strings and must remain intact (examples: `<portgroup ...>`, `--remove-all-storage`, `VIR_DOMAIN_AFFECT_CONFIG`).

**Dependencies**
- GNU gettext PO workflow (`msgid/msgstr`, format checks).
- libvirt runtime i18n locale loading.
- Upstream libvirt code paths that emit these exact message keys (domain/network/storage/migration subsystems).

**Integration role**
- Provides localized diagnostics and command descriptions surfaced by libvirt daemons and `virsh`.
- Serves as the user-facing layer for many failure paths, capability checks, and command semantics.

**Risks in this chunk**
- Placeholder integrity risk: any mismatch in type/order/count can break formatting or produce wrong output.
- Terminology drift risk: mixed technical wording (e.g., snapshot/checkpoint/migration terms) can reduce operator clarity.
- Syntax-literal risk: XML/flag fragments in translated strings can be accidentally altered.
- High churn zone: many low-level errors suggest upstream key changes are likely; stale translations can accumulate.

**Study notes**
- Validate with gettext format checks (`msgfmt --check-format`) during updates.
- Prioritize review of `c-format` entries and strings containing XML/CLI tokens.
- Cross-check critical operational strings (migration, snapshot deletion, storage backend errors) for precise and consistent Swedish terminology.

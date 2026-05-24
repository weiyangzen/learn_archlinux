### CHUNK: `sources/virtualization-containers/libvirt/po/zh_CN.po` (bytes 524288–786432)

**Purpose**
- This chunk is part of libvirt’s Simplified Chinese gettext catalog (`zh_CN.po`), mapping English `msgid` runtime/CLI strings to Chinese `msgstr`.
- It covers a large error/help/status vocabulary (notably many `Unable to...`, `Unknown...`, `Unsupported...`, `cannot...`, event/log/command texts).

**Important symbols / configuration**
- PO mechanics present:
  - `msgid` / `msgstr` pairs
  - format flags: `#, c-format`, `#, sh-format`, and some `#, fuzzy`
  - positional placeholders like `%1$s`, `%2$d`, `%1$llu` that must be preserved exactly.
- This section includes:
  - daemon/socket/network/storage/VM lifecycle errors
  - virsh/virt-admin usage/help text blocks
  - event output templates (`event '...' for domain ...`)
  - capability/feature compatibility and migration constraints.

**Dependencies**
- Depends on gettext/i18n pipeline and exact source string matching.
- Depends on libvirt source emitting unchanged `msgid`s; if source strings change, translations can go stale/unmatched.
- Correct runtime formatting depends on placeholder count/order/type consistency between `msgid` and `msgstr`.

**Integration role**
- User-facing surface for Chinese localization across:
  - command-line tools (`virsh`, `virt-admin`)
  - daemon/service diagnostics
  - hypervisor/backend-specific validation errors.
- Directly affects operability for Chinese-speaking admins during troubleshooting and automation parsing of human-readable output.

**Risks**
- Translation quality inconsistency is visible (awkward phrasing/terminology drift, occasional likely mistranslations).
- Placeholder integrity risk: any mismatch can cause malformed output or runtime formatting issues.
- `fuzzy` entries indicate potentially outdated/uncertain translations.
- Long help text and multi-line messages are high-risk for subtle formatting regressions.

**Study notes**
- Prioritize QA on:
  - all `c-format`/`sh-format` entries (placeholder type/order parity)
  - `fuzzy` entries
  - critical operational paths (migration, storage, auth/TLS, networking).
- Build a terminology consistency pass for repeated terms (`domain`, `snapshot`, `pool`, `bridge`, `throttle`, `checkpoint`).
- Consider automated checks (`msgfmt --check-format`) plus targeted runtime spot checks for high-frequency errors/events.

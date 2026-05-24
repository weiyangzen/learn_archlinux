## CHUNK Notes — `sources/virtualization-containers/libvirt/po/da.po` (chunk-a50aff606916-00002-of-00004)

**Purpose**
- This is a GNU gettext PO localization file for Danish (`da`) in libvirt.
- The chunk is a mid-file slice dominated by `msgid` error/help/CLI strings and corresponding `msgstr` translations (many still empty), so it is translation data, not executable logic.

**Important symbols/configuration**
- `msgid` / `msgstr`: source English string to translated Danish string mapping.
- Format flags: `#, c-format` and `#, sh-format` mark strings with placeholders/shell substitutions that translators must preserve exactly.
- `#, fuzzy` marks tentative/outdated translations needing human review.
- Placeholders use positional specifiers like `%1$s`, `%2$d`, `%1$llu`; these are critical for runtime formatting correctness.
- The chunk spans many domains: auth/TLS, QEMU/libvirt driver capability errors, device/network/storage operations, snapshot/migration lifecycle, virsh help text.

**Dependencies**
- Depends on gettext tooling and libvirt i18n pipeline (PO -> MO compilation/loading).
- Consumed by libvirt/virsh/libvirtd components that emit these user-facing diagnostics/help lines.
- Strong coupling to source code format arguments (type/order/count must match placeholders).

**Integration role**
- Provides localized operator-facing output for CLI/API failures, authorization prompts, and operational status.
- Helps map low-level virtualization failures (QEMU, PCI/USB, cgroups, TLS, snapshots, migration) into Danish UI/CLI messaging.
- This chunk is lexically in the `N` through `domain ...` range and ends mid-entry, confirming it is a partial view.

**Risks**
- Empty `msgstr` entries cause fallback to English, yielding mixed-language UX.
- `fuzzy` translations may be semantically stale after upstream msgid changes.
- Placeholder mismatch risk (`%` tokens) can cause formatting errors or incorrect diagnostics.
- Security/ops strings (TLS/cert/auth/policy) require high translation precision; ambiguity can mislead incident response.

**Study notes**
- Prioritize QA on: `fuzzy` entries, empty translations, and all `c-format`/`sh-format` lines.
- Run automated checks (`msgfmt --check-format`) before release.
- Compare repeated canonical terms (`domain`, `pool`, `snapshot`, `migration`, `authorization`) for translation consistency across chunks.

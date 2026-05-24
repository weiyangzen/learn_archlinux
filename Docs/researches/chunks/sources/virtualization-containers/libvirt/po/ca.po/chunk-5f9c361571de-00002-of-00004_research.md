### `sources/virtualization-containers/libvirt/po/ca.po` (chunk `chunk-5f9c361571de-00002-of-00004`)

**Purpose**
- Catalan gettext catalog segment for libvirt/virsh/admin tooling messages.
- This chunk is heavily error/validation/CLI-help text, especially for networking, storage, migration, QEMU capability checks, auth/TLS, and device compatibility.

**Important symbols/configuration**
- `msgid` = source English string; `msgstr` = Catalan translation.
- `#, c-format` marks printf-style placeholders (`%1$s`, `%2$d`, etc.) that must be preserved exactly.
- `#, fuzzy` marks uncertain/outdated translations needing review.
- Many `msgstr ""` entries indicate untranslated strings in this range.
- Content includes imperative CLI help text, status lines, and detailed failure diagnostics.

**Dependencies**
- GNU gettext PO workflow (`xgettext/msgmerge/msgfmt`-style handling).
- Runtime consumers are libvirt components (daemon + clients like `virsh`/`virt-admin`) that resolve localized messages by key.
- Correct placeholder ordering depends on C-format positional specifiers.

**Integration role**
- Acts as the localization layer for operational output and errors from core virtualization flows (domain lifecycle, network/pool/volume ops, migration, security policy, driver capability gating).
- Directly affects operator UX, troubleshooting clarity, and script-visible command output in Catalan locale.

**Risks in this chunk**
- Placeholder mismatch risk in translated `c-format` strings can cause runtime formatting errors or misleading output.
- Large untranslated surface (`msgstr ""`) degrades localization completeness.
- `fuzzy` entries may carry stale semantics after upstream msgid changes.
- Similar/duplicated failure strings across subsystems increase inconsistency risk if translated unevenly.
- Ambiguous or mistranslated auth/security/policy errors can mislead incident response.

**Study notes**
- This segment clusters around letters roughly `M` through `c` and is rich in:
  - capability/unsupported-path guards,
  - “cannot/unable to …” low-level failure paths,
  - migration compatibility checks,
  - ACL/authorization phrasing.
- Priority review targets: `c-format` + `fuzzy` + empty `msgstr`.
- Useful follow-up is cross-checking terminology consistency for core nouns (`domain`, `network`, `pool`, `snapshot`, `checkpoint`, `node device`, `secret`) within adjacent chunks.

### `sources/base-system/shadow/man/po/ro.po` (chunk `00001/00002`)

**Purpose**
- Romanian gettext PO catalog for `shadow` man pages (`shadow-man-pages 4.16.0` metadata).
- Localizes manpage content for many commands/files (`chage`, `chfn`, `chpasswd`, `groupadd`, `login`, `passwd`, etc.).
- Stores both UI-like labels (`DESCRIPTION`, `OPTIONS`, `FILES`) and long security/behavior docs.

**Important symbols / configuration**
- Standard PO header fields: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language: ro`, `Plural-Forms`, `X-Generator`.
- Source linkage via `#:` comments points to generated XML outputs like `chage.1.xml.out`.
- Uses XML/itstool placeholders heavily: `<_:command-1/>`, `<_:option-1/>`, `<_:filename-1/>`, `<_:replaceable-1/>`.
- Contains many canonical config/file tokens that must remain exact in docs: `/etc/login.defs`, `/etc/passwd`, `/etc/shadow`, `/etc/group`, `/etc/gshadow`, `/etc/pam.d/*`, `/var/log/*`.

**Dependencies**
- Gettext PO tooling and manpage localization pipeline.
- `itstool`/DocBook-style placeholder system (shown by `(itstool) path:` comments and placeholder tags).
- Upstream shadow manpage XML sources (`*.xml.out`) as msgid origin.

**Integration role**
- Acts as the Romanian localization layer between upstream English manpage strings and generated localized man outputs.
- Cross-cuts many shadow-utils commands, so one PO file affects broad docs coverage and admin guidance consistency.

**Risks**
- Placeholder/tag breakage is high impact: malformed `<_:.../>` tokens can break rendering/build.
- Security-sensitive text (password policy, PAM behavior, account expiry, group auth) can mislead admins if mistranslated.
- Potential terminology drift/inconsistency across commands (`autentificare`, `conectare`, `shell`, `root` handling).
- Version drift signal: file header says project `4.16.0` while some translated content includes `4.15.0` string.
- This chunk ends mid-entry (`passwd` section), so review is incomplete by definition.

**Study notes**
- Validate placeholder parity (`msgid` vs `msgstr`) before style review.
- Run focused QA on option semantics (`-R/--root` vs `-P/--prefix`, `--encrypted`, `--sha-rounds`, etc.).
- In chunk 2, continue from the truncated `passwd` guidance and verify consistency for remaining manpages and exit-code sections.

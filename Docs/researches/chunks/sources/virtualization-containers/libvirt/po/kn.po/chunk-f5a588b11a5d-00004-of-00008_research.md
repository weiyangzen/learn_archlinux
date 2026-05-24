### CHUNK Notes — `sources/virtualization-containers/libvirt/po/kn.po` (bytes 786432–1048576)

**File purpose**
- This chunk is part of libvirt’s Kannada (`kn`) gettext catalog, mapping English `msgid` strings to Kannada `msgstr` translations for daemon, driver, and `virsh`/`virt-*` CLI messages.
- The segment mainly covers error/help text in the `U*` to early `d*` lexical range (`Unable...`, `Unknown...`, `Unsupported...`, `cannot...`, etc.).

**Important symbols / conventions**
- PO structure: `msgid` (source text), `msgstr` (translation), comments/flags like `#, fuzzy`, `#, c-format`, `#, sh-format`.
- Format placeholders are positional (`%1$s`, `%2$d`, `%1$llu`, etc.); these must be preserved exactly in translations.
- `fuzzy` marks uncertain/outdated translations.
- Some entries have empty `msgstr ""` (untranslated in this locale).
- Multi-line usage/help strings are present and must keep escape/newline structure.

**Dependencies**
- Depends on gettext tooling/runtime and libvirt’s i18n build/install flow.
- Runtime consumers are libvirt components (drivers, RPC/monitor paths, network/storage/CPU validation paths, CLI frontends).

**Integration role**
- Provides localized operator-facing diagnostics and command help.
- Improves usability for Kannada users while preserving canonical `msgid` keys used by code paths.

**Risks observed in this chunk**
- `fuzzy` entries can ship stale or semantically weak translations.
- Placeholder mismatch risk in translated `c-format` messages (high impact: malformed output or runtime format issues).
- Several untranslated strings (`msgstr ""`) lead to mixed-language UX.
- Source-text quality issues appear in msgids too (e.g., typo like `Unnkown`), which propagate unless fixed upstream.
- Chunk ends mid-entry (`device t...`), so this view is partial and must not be edited blindly without surrounding context.

**Study notes**
- This chunk is useful for tracing operational failure surfaces: parsing, capability checks, migration/snapshot/storage/network/device operations.
- Prioritize QA on `fuzzy` + `c-format` lines first, then fill empty `msgstr` entries, then consistency/style cleanup across repeated patterns.

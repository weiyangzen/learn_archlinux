# Research: sources/base-system/sudo/plugins/sudoers/po/el.po

Source group: `group-008336-5c0cf5b53279`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/plugins/sudoers/po/el.po`

**Purpose**
- Greek (`el`) gettext catalog for `sudoers` user-facing/admin-facing messages in the sudo plugin stack.
- Localizes prompts, auth failures, policy denials, `visudo`/`sudoreplay` help text, and diagnostics.

**Important symbols/configuration**
- Standard PO header fields are present: `Project-Id-Version: sudoers-1.8.10b3`, `Language: el`, `Content-Type: UTF-8`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
- `msgid`/`msgstr` pairs map English source strings to Greek.
- Contains format-bearing entries (`#, c-format`) with placeholders like `%s`, `%u`, `%d`, `%m`.
- Includes at least one `#, fuzzy` translation marker (potentially unreviewed translation).

**Dependencies**
- GNU gettext/libintl runtime behavior (`LC_MESSAGES`/locale selection).
- Upstream sudoers message keys from many source modules (`auth/*`, `defaults.c`, `logging.c`, `visudo.c`, etc.).
- Build-time `msgfmt`/PO tooling for validation and compilation.

**Integration role**
- Acts as a localization source artifact that is compiled into `.mo` and loaded by sudo/sudoers tools at runtime for Greek UI/errors/help.

**Risks**
- Placeholder mismatch risk in `c-format` strings can cause runtime formatting issues.
- Old header/version metadata (2014, sudoers 1.8 era) suggests potential drift vs newer codepaths/messages.
- Fuzzy entries indicate possible untranslated or partially validated text.

**Study notes**
- Validate with `msgfmt --check-format`.
- Compare against current POT for missing/new msgids.
- Prioritize review of security-critical prompts/denials and all `%`-formatted strings.

---

## FILE: `sources/base-system/sudo/plugins/sudoers/po/eo.mo`

**Purpose**
- Compiled binary gettext catalog (`.mo`) for Esperanto (`eo`) for sudoers-related programs.

**Important symbols/configuration**
- Not source-editable text; binary string tables with gettext metadata and translated payload.
- Embedded metadata indicates newer lineage than `el.po` snippet: `Project-Id-Version: sudoers 1.9.17rc1`, `PO-Revision-Date: 2025-06-11`, `Language: eo`, plural rule `n != 1`.
- Contains many runtime strings across `visudo`, `sudoreplay`, LDAP/TLS/log-server/intercept features, indicating broad coverage of modern sudoers surfaces.

**Dependencies**
- Loaded by gettext/libintl at runtime.
- Produced from a corresponding `.po` via `msgfmt`; depends on correct charset/format handling.

**Integration role**
- Runtime localization artifact used directly by sudo tools when `eo` locale is active.
- Provides translated operational/help/error text without recompiling sudo code.

**Risks**
- Binary artifact is hard to review in diffs; semantic changes are opaque unless decompiled.
- Version skew risk: this `.mo` appears from a newer sudoers message set; mismatch with local source version can leave untranslated/fallback strings.
- Same format-placeholder correctness risks as PO, but harder to inspect directly.

**Study notes**
- Use `msgunfmt` to recover editable PO for audit.
- Check placeholder parity and plural forms after decompilation.
- Track source-of-truth PO file and regenerate `.mo` reproducibly to avoid opaque manual drift.


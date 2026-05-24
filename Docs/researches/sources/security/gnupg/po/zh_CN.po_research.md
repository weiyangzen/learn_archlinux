# Research: sources/security/gnupg/po/zh_CN.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/gnupg/po/zh_CN.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/gnupg/po/zh_CN.po/chunk-cf89bab1e7bf-00001-of-00002_research.md` |
| 2 | 262144-262389 | `Docs/researches/chunks/sources/security/gnupg/po/zh_CN.po/chunk-cf89bab1e7bf-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-cf89bab1e7bf-00001-of-00002`

## `sources/security/gnupg/po/zh_CN.po` (CHUNK 1/2, bytes 0–262144)

### Purpose
This is a GNU gettext PO catalog for Simplified Chinese (`zh_CN`) in GnuPG. It localizes interactive prompts, warnings, errors, help text, and command descriptions across major components (`gpg`, `gpg-agent`, `pinentry`, `scdaemon`, `dirmngr`, `gpgsm`, etc.).

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: GNU gnupg 2.3.8`
  - `PO-Revision-Date: 2022-10-22`
  - `Language: zh_CN`
  - `Plural-Forms: nplurals=1; plural=0;`
- Translation structure:
  - `msgid`/`msgstr` pairs, `#, c-format` for printf placeholders.
  - `msgid_plural` + `msgstr[0]` (Chinese single plural form).
  - `#, fuzzy` marks uncertain/stale translations.
  - `#~` marks obsolete/deprecated entries.
- Special token conventions that must stay intact:
  - Placeholder macros: `%s`, `%d`, `%u`, `%F`, `%c`, `%lu`, etc.
  - Escapes used by pinentry: `%%0A`, `%%25`.
  - Prefix markers: `|pinentry-label|`, `|pinentry-tt|`, `|audit-log-result|`.
  - Product macros: `@GPG@`, `@GNUPG@`, `@DIRMNGR@`, etc.
  - Accelerator underscores (`_`) for UI hotkeys.

### Dependencies
- GNU gettext/libintl loading for runtime localization.
- Pinentry UI parser for special prefixes and line-break encoding.
- GnuPG component code paths that expect exact format placeholders and tokenized strings.
- Translator tooling (`Poedit` metadata present).

### Integration role
This file is a cross-component UX/security boundary:
- Users rely on localized confirmations for destructive/security-sensitive actions (key deletion, trust, revocation, passphrase policies, smartcard PIN/PUK operations).
- It also localizes diagnostics/help, affecting operability and troubleshooting in Chinese locales.

### Risks observed in this chunk
- `fuzzy` entries indicate potential mismatch with current source semantics.
- Some `msgstr` are empty (untranslated in this chunk), causing fallback to English.
- High-impact semantic drift risk in security prompts/warnings (small wording differences can change user decisions).
- Placeholder/token integrity is critical; any breakage can cause malformed output or incorrect runtime behavior.
- Accelerator/hotkey and yes/no token handling can be fragile (`yes/no`, `yY/nN` entries are intentionally special).
- Mixed terminology across modules may reduce clarity (agent/daemon/trust/policy wording consistency).

### Study notes
- Prioritize review of:
  - All `#, fuzzy` items.
  - Empty `msgstr` entries.
  - Strings with `c-format`, `%%0A`, and `|...|` prefixes.
- Validate that translations preserve intent, not just literal wording, for security prompts.
- Keep a shared glossary for key terms (trust, revocation, keygrip, policy, signer, issuer, etc.).
- Since this is chunk 1/2, final quality assessment needs chunk 2 to catch remaining untranslated/fuzzy/obsolete patterns.

### Chunk 2: `chunk-cf89bab1e7bf-00002-of-00002`

## Chunk Analysis: `sources/security/gnupg/po/zh_CN.po` (partial)

### Purpose
This chunk is from a Simplified Chinese gettext catalog (`.po`) for GnuPG, used to localize CLI/help/error strings.

### Important symbols / configuration
- `msgid` / `msgstr`: Standard gettext key-value translation pairs.
- `#~`: Marks **obsolete/deprecated** entries that are kept in the file history but not active in runtime catalogs.
- Visible obsolete entries:
  - `Do not export user id or attribute packets`
  - `Do not import user id or attribute packets`
- The leading garbled fragment (`��应只有 SHA-1 被支持\n"`) appears to be an encoding-truncated or chunk-boundary-corrupted line, so exact original text cannot be confirmed from this slice alone.

### Dependencies
- GNU gettext toolchain (`msgfmt`, `xgettext`, etc.) for compiling/maintaining catalogs.
- GnuPG source strings must match `msgid` values for translations to resolve.

### Integration role
- Provides Chinese UI/CLI text for security-related options.
- Obsolete entries suggest older command/help text was changed or removed in upstream code, and localization history is retained for translator reference.

### Risks
- Potential encoding issues (garbled bytes) may indicate file corruption, wrong charset handling, or just chunk boundary artifacts.
- Obsolete translations can mislead maintainers if mistaken for active strings.
- Security messaging (e.g., SHA-1 references) must stay precise; stale translations can cause user misunderstanding.

### Study notes
- Verify file header charset (typically UTF-8) and run `msgfmt --check` on full file.
- Compare active vs obsolete entries to see whether corresponding GnuPG options were renamed/removed.
- Inspect adjacent lines in the full source to reconstruct the truncated SHA-1-related sentence before making any localization conclusions.

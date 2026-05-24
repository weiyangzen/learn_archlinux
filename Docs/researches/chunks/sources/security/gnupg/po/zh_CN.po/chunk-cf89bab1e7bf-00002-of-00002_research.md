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

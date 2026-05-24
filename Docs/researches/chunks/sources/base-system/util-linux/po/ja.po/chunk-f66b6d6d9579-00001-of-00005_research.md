## `sources/base-system/util-linux/po/ja.po` (CHUNK `f66b6d6d9579-00001-of-00005`)

### Purpose
Japanese gettext catalog for `util-linux` user-facing strings.  
This chunk contains metadata plus a large set of translated `msgid`/`msgstr` pairs for disk/FS tooling (`addpart`, `blockdev`, `cfdisk`, `fdisk`, `sfdisk`, `partx`, `mkfs*`, `mkswap`, `fsck*`, `libfdisk`, shared headers/libs).

### Important symbols and configuration
- PO header fields define localization behavior:
  - `Project-Id-Version: util-linux 2.41.2-rc1`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2025-09-16`
  - `Language: ja`
  - `Plural-Forms: nplurals=1; plural=0;` (Japanese singular form handling)
- Source references (`#:`) map each message to C sources/headers; these are critical for translator context and merge/update tooling.
- `#, c-format` marks format-sensitive strings (`%s`, `%ju`, `%<PRIu64>`, etc.); translation must preserve placeholders exactly.
- `#, fuzzy` marks potentially outdated/approximate translations requiring review.
- A few entries in this chunk appear untranslated (`msgstr ""`) or recently changed.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and runtime locale lookup.
- `util-linux` message domains and source string stability across many subprojects.
- Translator/editor workflow metadata indicates Poedit usage (`X-Generator: Poedit 3.2.2`).

### Integration role
- Central JA localization layer for many binaries/libraries in util-linux.
- During build/package, this `.po` is compiled to `.mo`; at runtime, tools like `fdisk`, `sfdisk`, `mkswap`, `fsck` present Japanese diagnostics/help text.
- Because strings cover destructive operations (partition writes/wipes), translation quality directly affects operator safety.

### Risks and quality concerns
- `fuzzy` entries can ship semantically stale wording after upstream msgid changes.
- Format-token mismatch risk in `c-format` strings can cause runtime formatting issues.
- Terminology drift across tools (`wipe`, `discard`, `label`, `signature`, `partition table`) may confuse users.
- This chunk ends mid-entry (truncated), so full-file validation is not possible from this partial view.

### Study notes
- Prioritize review of:
  - safety prompts and irreversible-action warnings,
  - `fuzzy` and empty `msgstr` items,
  - all `c-format` strings with complex macros (`%<PRI...>`).
- Useful follow-up checks on full file:
  - `msgfmt --check-format ja.po`
  - grep for `#, fuzzy`
  - grep for empty `msgstr` (excluding header).

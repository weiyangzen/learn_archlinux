# Research: sources/arch-packaging/archinstall/archinstall/locales/tr/LC_MESSAGES/base.po

## Purpose
Turkish gettext source catalog for `archinstall` base messages. This is the editable localization source used to produce runtime `.mo` binaries.

## Metadata
- Path: `sources/arch-packaging/archinstall/archinstall/locales/tr/LC_MESSAGES/base.po`
- Type: GNU gettext text catalog, UTF-8
- Size: `62909` bytes
- Permissions: `-rw-r--r--`
- Mtime: `May 22 11:16:33 2026`

## Important Symbols / Config
- Header metadata:
  - `Language: tr`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Poedit 3.8`
  - `PO-Revision-Date: 2025-12-31 16:10+0100`
  - Maintainer fields include `Last-Translator` and `Language-Team`.
- Catalog structure metrics from raw parse:
  - `msgid` lines: `612`
  - `msgstr` lines: `612`
  - Fuzzy-flag lines: `30`
  - Obsolete entries (`#~ msgid`): `2`
- Message patterns heavily use formatting placeholders (`{}`, named braces like `{error}`, and multiline prompts).

## Dependencies
- Upstream source for `base.mo` compilation in localization/build pipeline.
- Consumed by gettext tooling (`msgfmt`/equivalent) and translation editors (Poedit).
- Coupled to `archinstall` Python code message IDs; exact `msgid` string matching is required.

## Integration Role
- Covers installer UI and flow text across:
  - Disk/partition/LVM/encryption options
  - Bootloader and kernel choices
  - Network and mirror/repository configuration
  - User credentials and auth (including U2F)
  - Desktop profile/greeter selections
  - Completion/post-install actions
- Includes newer profile/hardware context strings (e.g., Hyprland/labwc/niri seat access, UKI options, removable bootloader path prompts).

## Risks
- `fuzzy` entries indicate potentially outdated or uncertain translations; these can ship incorrect UX phrasing if not reviewed.
- Placeholder consistency risk: mistranslated or altered tokens (e.g., `{max_downloads}` vs `{}` variants) can break runtime formatting.
- Mixed terminology consistency risk (e.g., mount/mountpoint wording, “disk bölüm” variants) may reduce UX clarity.
- Obsolete entries are benign but add maintenance noise if not periodically cleaned.

## Study Notes
- Source appears broad and actively maintained, with legacy and newer strings coexisting.
- There are visible quality inconsistencies (typos, terminology drift, some fuzzy mappings), so a targeted QA pass should focus on:
  - Placeholder token exactness
  - Fuzzy entries resolution
  - Consistency for technical nouns (bootloader, mountpoint, repository, profile, encryption labels)
- For safe updates: edit `.po`, run gettext validation/compilation, then test interactive screens that exercise formatted prompts.

# Research: sources/arch-packaging/archinstall/archinstall/locales/ta/LC_MESSAGES/base.po

## Purpose
Tamil gettext source catalog (`ta`) for `archinstall` text/UI localization.

## File metadata
- Path: `sources/arch-packaging/archinstall/archinstall/locales/ta/LC_MESSAGES/base.po`
- Size: `96494` bytes (`1987` lines)
- Type: `GNU gettext message catalogue text, UTF-8`
- Hash (sha256): `3d668d44b743e877e81cfa4b5224e127fce23157392da40426198f8267cc8457`

## Important symbols/config
- Header fields:
  - `Language: ta`
  - `Content-Type: text/plain; charset=UTF-8`
  - `X-Generator: Poedit 3.5`
  - `Last-Translator: K.B.Dharun Krishna <kbdharunkrishna@gmail.com>`
- Formatting flags present:
  - `#, python-brace-format` appears on interpolation-sensitive strings (`{}`, `{max_downloads}`, etc.).
  - `#, fuzzy` marks tentative mappings requiring review.
- Coverage stats from `msgfmt --statistics`:
  - `390 translated`, `95 fuzzy`, `86 untranslated`.

## Dependencies
- Upstream msgids originate from `archinstall` codepaths (installer dialogs, partitioning, encryption, networking, profile selection, post-install actions).
- Compiled by gettext (`msgfmt`) into sibling runtime catalog `base.mo`.
- Requires compatible font support for Tamil rendering (explicit installer notice exists in this catalog).

## Integration role
- Canonical editable localization source for Tamil.
- Drives both interactive TUI labels and status/error prompts across installation workflow (disk layout, LVM/LUKS, mirrors, kernel, users, Bluetooth/print/U2F, etc.).
- Serves as source-of-truth for regeneration of runtime `.mo` during packaging.

## Risks
- High fuzzy/untranslated count can produce partially English UI and inconsistent user guidance.
- Some strings include punctuation/spacing/newline variants and duplicated semantic entries, increasing regression risk during msgid churn.
- Interpolation placeholders (`{}`/named fields) are fragile; malformed translation can trigger runtime formatting errors.
- Terminology consistency risk: mixed transliteration/translation across technical terms (e.g., mountpoint, greeter, profiles).

## Study notes
- Catalog includes legacy and newer installer features simultaneously (e.g., Sway/Hyprland/labwc/niri seat access prompts, U2F auth, removable bootloader install path).
- Several related strings exist in multiple phrasing variants; translators should normalize style while preserving placeholder contracts.
- A practical QA loop is: `msgfmt --check-format`, run installer in `ta`, validate dialog overflow and key prompts end-to-end.

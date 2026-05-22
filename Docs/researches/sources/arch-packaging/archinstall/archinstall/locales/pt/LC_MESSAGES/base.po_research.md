# Research: sources/arch-packaging/archinstall/archinstall/locales/pt/LC_MESSAGES/base.po

## Purpose
`base.po` is the Portuguese gettext source catalog for archinstall. It is the editable translation source that maps installer `msgid` strings to Portuguese `msgstr` text before compilation to `base.mo`.

## Important Symbols / Config
- Header configuration:
  - `Language: pt`
  - `Content-Type: text/plain; charset=UTF-8`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `Last-Translator: Luis Antonio <github.com/zaorinu>`
  - `X-Generator: Poedit 3.8`
- Snapshot metrics from local parse:
  - `571` non-header translation entries
  - `23` untranslated entries (`msgstr ""`)
  - `5` `fuzzy` entries
  - `24` `python-brace-format` flagged entries
- Functional coverage includes: installer basics, partitioning, filesystem/LUKS/LVM options, mirror/repository setup, network/Wi-Fi prompts, compositor seat access (Sway/Hyprland/labwc/niri), U2F, bootloader placement options, and post-install actions.

## Dependencies
- Upstream/template dependency: `sources/arch-packaging/archinstall/archinstall/locales/base.pot`.
- Build dependency: compiled to `pt/LC_MESSAGES/base.mo` by gettext toolchain.
- Runtime dependency: loaded indirectly via `.mo` by `translationhandler.py`; code calls are made through `tr(...)` message IDs.

## Integration Role
- Source-of-truth for Portuguese localization updates and translator review.
- Supplies strings used by nearly all interactive TUI flows across archinstall modules.
- Drives perceived translation completeness percentage in the language selector once compiled.

## Risks
- Runtime divergence risk: `28` msgids exist in `.po` but not in current `.mo`, indicating stale compiled output.
- Incomplete UX risk: untranslated strings are concentrated in newer flows (print service, removable bootloader placement, Wi-Fi/status prompts, zram/network-manager variants).
- Quality risk: several `fuzzy` mappings are semantically incorrect (example: "Power management" mapped to a partition-management translation), which can mislead users.
- Placeholder risk: one detected placeholder mismatch (`"Power management"` currently contains `{}` in translation), which can cause formatting issues or display artifacts.

## Study Notes
- Catalog is broad and actively updated, but final-section entries suggest recent feature additions outpaced translation/compile refresh.
- Priority maintenance actions: resolve fuzzy/untranslated tail entries, validate brace-format placeholders, then regenerate `.mo` to restore runtime parity.

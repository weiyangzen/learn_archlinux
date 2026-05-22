# Research: sources/arch-packaging/archinstall/archinstall/locales/hu/LC_MESSAGES/base.po

## Purpose
Primary Hungarian translation source (`.po`) for `archinstall` "base" text domain. It defines human-editable msgid/msgstr mappings that are compiled into `base.mo` for runtime localization.

## Important Symbols / Config
- Gettext header:
  - `Language: hu`
  - `Content-Type: text/plain; charset=UTF-8`
  - `X-Generator: Poedit 3.8`
  - `Last-Translator: summoner <summoner@disroot.org>`
- Catalog scale:
  - 572 `msgid` entries total (includes header entry)
  - `msgfmt --statistics`: 571 translated messages
  - `msgfmt -cv`: validation passes
  - 24 entries flagged `python-brace-format`
  - 0 `fuzzy` entries
- String families covered:
  - Core install wizard: hostname/users/passwords/timezone/bootloader/audio
  - Storage: partitioning, mountpoints, filesystems, BTRFS subvolumes/compression/nodatacow, LUKS/LVM flows
  - Networking: NIC modes, DNS/gateway, NetworkManager variants, Wi-Fi setup
  - Profiles/environments: desktop/server profiles, greeter selection, Sway/Hyprland/labwc/niri seat access prompts
  - Security/accessibility: HSM/FIDO2/U2F, credentials file encryption, sudo/U2F login options
  - Mirror/repository management and parallel download settings

## Dependencies
- Compiled by gettext tooling (`msgfmt`) into sibling `base.mo`.
- Consumed indirectly by `archinstall` i18n subsystem via gettext domain lookup.
- Requires strict placeholder compatibility with upstream Python format usage.

## Integration Role
- Source-of-truth for Hungarian localization in this domain.
- Feeds runtime prompts that gate installer behavior decisions; translation quality directly impacts user correctness during destructive actions (wipe/format/encrypt).

## Risks
- Multiple near-duplicate msgids (often punctuation/newline variants) increase maintenance load and can produce inconsistent wording across screens.
- Placeholder-bearing strings (`{}`, named braces) are high-risk for runtime interpolation errors if translation diverges from source formatting expectations.
- Some upstream strings include typos/legacy names (e.g., `profiles_bck`, `Time syncronization` variant), which can propagate noise unless normalized upstream.
- Mixed terminology for similar concepts (seat/session/workstation wording, drive/device naming) can reduce UX consistency.

## Study Notes
- Translation coverage is effectively complete and compile-valid.
- Practical QA focus should be interactive path testing for:
  - partitioning + encryption prompts,
  - Wi-Fi + mirror/repository setup,
  - profile/greeter and seat-access dialogs,
  - any prompt using braces/number bounds.
- Keep `.po` and `.mo` synchronized in CI or packaging steps to avoid stale runtime catalogs.

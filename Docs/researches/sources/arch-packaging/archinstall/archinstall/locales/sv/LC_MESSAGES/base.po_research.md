# Research: sources/arch-packaging/archinstall/archinstall/locales/sv/LC_MESSAGES/base.po

## Purpose
Primary Swedish translation source catalog for `archinstall` UI and workflow text. It maps canonical `msgid` strings to Swedish `msgstr` values for interactive installation flows.

## Important Symbols / Config
- PO header declares:
  - `Language: sv`
  - `Content-Type: text/plain; charset=UTF-8`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Poedit 3.8`
- Contains installer-critical prompts across domains:
  - Storage/partitioning (`Partitioning`, `LVM`, encryption, mountpoints)
  - Bootloader and EFI behavior
  - Networking/Wi-Fi and NetworkManager modes
  - Profiles, desktop environments, seat access (Sway/Hyprland/labwc/niri)
  - Mirrors/repositories and custom server configuration
  - User/account/authentication (sudo, U2F, credential encryption)
  - Time sync, package selection, post-install actions
- Format-sensitive entries include `python-brace-format` markers and `{}` placeholders that must remain structurally compatible with source strings.

## Dependencies
- Depends on upstream English msgids from archinstall source/POT generation.
- Compiled into `base.mo` by gettext tools.
- Loaded by `archinstall` i18n stack when Swedish locale is selected.

## Integration Role
- Human-editable localization authority for Swedish.
- Directly influences installer UX, guidance clarity, and safety prompts for Swedish-speaking users.
- Serves as the review surface for translation quality prior to binary catalog generation.

## Risks
- Placeholder mismatch risk (`{}`, named fields like `{max_downloads}`, multiline templates) can break rendering or formatting.
- Inconsistency risk from duplicate/near-duplicate strings (legacy and new wording coexist, e.g., multiple NetworkManager/help/prompt variants).
- Terminology drift and minor language quality issues (mixed wording/spelling style) may reduce clarity in critical install decisions.
- Long translated strings can cause TUI truncation/wrapping usability issues.

## Study Notes
- Validate with gettext checks (`msgfmt --check-format`) to catch placeholder/format issues.
- Keep translation updates synchronized with upstream msgid churn to avoid stale or orphaned entries.
- Prioritize QA on high-impact prompts: disk wipe/encryption, bootloader targets, user credential handling, and network setup.
- This file appears comprehensive for current feature surface and aligns with compiled catalog presence in the same locale path.

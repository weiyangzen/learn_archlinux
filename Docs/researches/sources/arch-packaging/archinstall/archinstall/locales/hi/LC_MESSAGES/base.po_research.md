# Research: sources/arch-packaging/archinstall/archinstall/locales/hi/LC_MESSAGES/base.po

## Purpose
Hindi (`Language: hi`) gettext source catalog for Archinstall text. Defines installer prompts, labels, warnings, help text, and post-install actions shown in TUI/interactive flows.

## Important Symbols / Config
- Header fields observed:
  - `Language: hi`
  - `Content-Type: text/plain; charset=UTF-8`
  - `X-Generator: Poedit 3.5`
  - `Last-Translator: Atharv <atharvnegi26@gmail.com>`
- File scale:
  - Lines: `2189`
  - `msgid` entries: `674`
  - `msgstr` entries: `674`
  - `python-brace-format` flags: `28`
  - `fuzzy` flags: `0`
  - Empty `msgstr ""` blocks (includes catalog header and multiline blocks): `26`
- Placeholder-sensitive entries exist (both positional and named style), so brace/format parity is required.

## Dependencies
- Source for `msgfmt` compilation into `base.mo`.
- Bound to Archinstall runtime message IDs; exact `msgid` text must match upstream code.
- Uses gettext toolchain semantics for multiline strings, flags, and extraction lifecycle.

## Integration Role
- Localization layer for installer domains including:
  - Disk and partitioning workflows (filesystem selection, mountpoints, LVM/LUKS, wipe/default layouts)
  - Network setup (interfaces, DNS/gateway, wifi scanning, NetworkManager variants)
  - Boot and kernel configuration (GRUB/systemd-boot/UEFI/removable EFI, kernel choices)
  - Security and auth (sudo users, encryption passwords, credentials file encryption, U2F setup)
  - TUI navigation/help and configuration save/review prompts
- Keyword density snapshot from full file scan:
  - disk/partitioning-related: `72` entries
  - networking-related: `22` entries
  - bootloader/kernel-related: `12` entries
  - security/auth-related: `50` entries
  - UI navigation/help-related: `80` entries

## Risks
- Translation consistency risk: mixed transliteration/English technical terms may reduce clarity for users.
- Runtime formatting risk: any mismatch in placeholders between `msgid` and `msgstr` can crash or misrender prompts.
- Terminology drift risk when upstream adds/changes installer concepts (new features require prompt updates).
- Minor quality issues spotted in source messages (e.g., typo-like terms such as `syncronization` from upstream text) propagate into locale.

## Study Notes
- Full-file read confirms broad coverage of legacy and newer installer features (Bluetooth, print service, snapshot type, removable bootloader path, font packages).
- Several near-duplicate `msgid` strings exist (variant wording for similar prompts), so update reviews should search semantically, not only exact text.
- For maintenance: run gettext validation (`msgfmt --check-format`) and review placeholder-flagged entries first.

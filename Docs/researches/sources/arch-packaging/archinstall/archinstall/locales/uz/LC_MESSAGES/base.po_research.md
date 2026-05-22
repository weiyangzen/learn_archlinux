# Research: sources/arch-packaging/archinstall/archinstall/locales/uz/LC_MESSAGES/base.po

## Purpose
Primary Uzbek translation source (`.po`) for `archinstall` message domain `base`. This file is human-editable and feeds compilation into `base.mo`.

## Important Symbols / Config
- Header metadata:
  - `Language: uz`
  - `PO-Revision-Date: 2025-10-07 12:00+0500`
  - `Last-Translator: Muhammadyoqub <ymuhammadyoqub2007@gmail.com>`
  - `Plural-Forms: nplurals=1; plural=0;`
- Scale:
  - `1794` lines
  - ~`534` translated message units (consistent with `.mo` entry count)
- Formatting markers observed:
  - `#, python-brace-format` entries: `24`
  - `#, fuzzy` entries: `5`
  - Obsolete (`#~`) lines: `2`
- Functional string groups covered:
  - Installer flow and safety prompts (abort/confirm/reset)
  - Disk/partition/LUKS/LVM/Btrfs workflows
  - Network, mirror/repository, locale and package selection
  - Desktop/greeter/driver and seat-access prompts
  - Post-install actions and credential encryption flows

## Dependencies
- Upstream template/POT and source `msgid` stability in archinstall codebase.
- Gettext compile tools (`msgfmt`) to produce runtime `.mo`.
- Installer code paths expecting positional/braced placeholders to remain intact.

## Integration Role
Serves as the canonical translation editing surface for Uzbek localization. Downstream localization quality in TUI dialogs and logs depends on this file’s completeness and placeholder correctness.

## Risks
- Fuzzy entries may indicate unconfirmed or potentially stale translations.
- Brace-format placeholders can cause runtime formatting errors if altered incorrectly.
- Minor terminology inconsistency risk across similar prompts (e.g., “superuser/sudoer”, “device/drive/interface”).
- Obsolete entries indicate churn; periodic cleanup helps reduce maintenance noise.

## Study Notes
- Run placeholder-focused checks when updating (`{}`, named braces, newline preservation).
- Prefer side-by-side review against current POT to resolve fuzzy items.
- Recompile and smoke-test interactive menus after edits to catch truncation/encoding issues.
- SHA-256: `ca33f550400dd579981c87064564b67ea73e989e8bcf436fc3941926b5b82b59`.

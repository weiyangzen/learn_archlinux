# Research: sources/arch-packaging/archinstall/archinstall/locales/fr/LC_MESSAGES/base.po

## Purpose
Primary French translation source for Archinstall’s `base` message domain. Defines localized strings for installer workflows, prompts, errors, menu actions, and help text used throughout interactive installation.

## File Metadata
- Path: `sources/arch-packaging/archinstall/archinstall/locales/fr/LC_MESSAGES/base.po`
- Type: GNU gettext PO (UTF-8 text)
- Size: 69,812 bytes
- Lines: 2,571
- SHA-256: `4682f5ad9e02b31c3f828d86c95c8973c455e4db2feb3e5e0750db7d99e611cc`

## Header / Translation Context
- `PO-Revision-Date`: `2026-04-23 11:28+0200`
- `Last-Translator`: `Roxfr <roxfr-dev@outlook.com>`
- `Language`: `fr`
- `X-Generator`: `Poedit 3.9`
- Contains UI and runtime messaging coverage across disk, boot, network, profiles, encryption, mirrors, package selection, post-install actions, and controls/help bindings.

## Important Symbols / Config
- Domain/location binding: `LC_MESSAGES/base.po` for gettext domain `base`.
- Placeholder-sensitive entries: `python-brace-format` flagged entries (`31` occurrences) that must preserve format tokens like `{}`, `{max_downloads}`, `{DEFAULT_ITER_TIME}`.
- Quantitative markers from file scan:
  - `msgid`: 677
  - `msgstr`: 677
  - `obsolete entries (#~ msgid)`: 1
  - `fuzzy markers`: 0
- Includes strings for newer features: LVM options, U2F login setup, seat access (Sway/Hyprland/labwc/niri), removable bootloader target, additional fonts, custom repositories/servers.

## Dependencies
- Consumed by gettext tooling and compiled into `base.mo` (`msgfmt`).
- Runtime dependency chain: Archinstall i18n lookup + Python formatting/calling sites where placeholders are resolved.
- Linguistic dependency: consistency with upstream English msgids and installer terminology.

## Integration Role
- Central i18n resource for French CLI/TUI experience in Archinstall.
- Cross-cuts nearly all installer modules, so translation correctness directly affects usability and operational clarity of installation steps.

## Risks
- Placeholder integrity risk: any altered/omitted `{}` tokens can trigger runtime formatting errors.
- Terminology consistency risk: mixed translations for similar concepts (e.g., “encrypté/encrypter/chiffré”) can reduce clarity.
- Minor quality issues observed in content likely inherited from upstream or translation drift:
  - Typo-like forms (`respository`, `saccompagnées`, etc.)
  - Some phrasing/grammar inconsistencies and punctuation spacing variants.
- Duplicate/variant strings across legacy and updated prompts increase maintenance burden.

## Study Notes
- Coverage is broad and appears actively maintained (recent revision date, no fuzzy entries).
- Contains both legacy and newer UX strings, indicating ongoing migration of installer flows.
- Recommended validation focus for future updates:
  - strict placeholder/token parity checks,
  - consistency pass for high-frequency terms (bootloader, encryption, mountpoint, profiles),
  - runtime smoke tests in French locale for menu-heavy paths.

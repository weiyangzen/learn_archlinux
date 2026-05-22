# Research: sources/arch-packaging/archinstall/archinstall/locales/base.pot

## Purpose
Primary gettext template (`.pot`) for Archinstall UI and workflow strings. Translators merge this file into per-language `base.po` files, then compile to `base.mo`.

## Important Symbols / Config
- File shape: 2,465 lines, 736 `msgid` entries, 736 `msgstr` placeholders.
- 55 entries tagged `#, python-brace-format`, indicating strict placeholder preservation (`{}`/named format fields).
- Contains installer-wide domains, including:
  - Disk partitioning/LVM/encryption flows.
  - Networking (manual, NetworkManager, Wi-Fi).
  - Bootloader/UKI options.
  - Profiles, package sets, mirrors/repositories.
  - Accessibility/help/navigation key legends.
  - Newer application setup prompts (Bluetooth, print service, firewall, fonts, power/auth).
- Some entries indicate historical duplication/legacy retention (e.g., near-duplicate wording variants and legacy text retained intentionally by generator comments).

## Dependencies
- Generated from Python sources via `xgettext --keyword='tr'` in `locales_generator.sh`.
- Consumed by `msgmerge` into every `locales/*/LC_MESSAGES/base.po`.
- Validated by `msgcmp` freshness checks in `locales_generator.sh check`.

## Integration Role
This file is the canonical translation contract between code and language packs. Any `tr(...)` text change in Python should be reflected here to keep runtime locale coverage consistent.

## Risks
- Placeholder mismatches in translated `msgstr` can break runtime formatting.
- Legacy/stale entries may increase translator workload and ambiguity.
- Inconsistent wording duplicates can produce fragmented translation quality.
- Several typo-like source strings (e.g., `grphics`, `chose`, `syncronization`, `respository`) propagate into translation workloads unless corrected in source code.

## Study Notes
- The template is broad and menu-driven; quality depends on disciplined `tr()` usage (no f-string wrapping inside `tr`).
- Validation scripts are essential because this template is large and manually auditing for drift is impractical.

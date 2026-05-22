# Research: sources/arch-packaging/archinstall/archinstall/lib/global_menu.py

- Purpose: Main guided-install TUI orchestration menu. Builds option set, connects each option to selection handlers, validates readiness, and generates install preview.
- Important symbols/config: `GlobalMenu(AbstractMenu)` with `_get_menu_options()`, `_missing_configs()`, `_validate_bootloader()`, preview methods (`_prev_*`), action methods (`_select_*`, `_mirror_configuration`, `_safe_config`). Mandatory keys include disk and kernels; special keys: save/install/abort.
- Dependencies: Broad integration with locale, mirror, disk, bootloader, auth, profile, pacman, package, network submenus; translation layer; hardware UEFI detection.
- Integration role: Central UI controller that mutates `ArchConfig` from interactive choices and blocks invalid installs early.
- Risks: Validation correctness is critical; menu state inconsistency can produce hidden install-time failures. Bootloader validation relies on disk model accuracy.
- Study notes: Good entry point for understanding feature surface and user-facing workflow sequencing.

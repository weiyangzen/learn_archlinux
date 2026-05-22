# Group Research Trace: group-000021-655d85f7e3dc

## Scope Summary
Group `group-000021-655d85f7e3dc` covers bootloader package internals in `archinstall`, specifically:
- package marker file
- interactive TUI bootloader selection/configuration
- bootloader-vs-layout validation utilities

The reviewed modules collectively show a split between UI-time capability gating (`bootloader_menu.py`) and pre-install correctness checks (`utils.py`).

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/bootloader/__init__.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/bootloader/bootloader_menu.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/bootloader/utils.py_research.md`

## Key Cross-File Findings
- `bootloader_menu.py` handles user interaction and state mutation for `BootloaderConfiguration`.
- `utils.py` enforces bootability constraints tied to bootloader type, FAT requirements, and UEFI availability.
- Empty `__init__.py` contributes namespace/package stability but no behavior.

## Notable Risks Across Group
- Potential environment mismatch when using host firmware detection (`SysInfo.has_uefi()`) for validation.
- Some validation assumptions are single-partition oriented and may depend on external checks for complex disk setups.
- UI handlers treat `ResultType.Reset` as exceptional, which can propagate hard failures if reset becomes a normal path.

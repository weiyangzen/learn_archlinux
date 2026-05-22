# Research: sources/arch-packaging/archinstall/archinstall/lib/linux_path.py

- Purpose: Small `Path` extension focused on Linux filesystem-root-relative operations and executable-bit toggling.
- Important symbols/config: `LPath(Path)` methods `fs_root()`, `relative_to_root()`, `add_exec()`, `remove_exec()`.
- Dependencies: `pathlib.Path`, `stat` mode constants.
- Integration role: Convenience used by installer and path constants to avoid repetitive root-relative path logic and chmod bit manipulation.
- Risks: Subclassing `Path` can be platform-sensitive; behavior assumes POSIX semantics. Permission operations require write privileges.
- Study notes: Lightweight but used in bootloader helper flows (e.g., GRUB UKI script toggles) and path rewriting toward target root.

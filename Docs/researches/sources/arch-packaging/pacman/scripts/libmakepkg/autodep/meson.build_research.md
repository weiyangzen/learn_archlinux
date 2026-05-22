# Research: `meson.build` (autodep module)

## Purpose
Defines Meson build/install logic for the `libmakepkg/autodep` shell modules in this directory.  
It templates and installs `library_depends.sh.in` and `library_provides.sh.in` into makepkg’s data path.

## Important Symbols And Config
- `libmakepkg_module = 'autodep'`: module namespace segment.
- `sources = ['library_depends.sh.in', 'library_provides.sh.in']`: managed script templates.
- `output_dir = join_paths(get_option('datadir'), 'makepkg', libmakepkg_module)`: install destination.
- `custom_target(...)` loop:
  - Target name: `libmakepkg_module + '_' + src.underscorify()`.
  - `command : [ SCRIPT_EDITOR, '@INPUT@', '@OUTPUT@' ]`: applies template substitution/edit step.
  - `output : '@BASENAME@'`: output filename strips `.in`.
  - `install : true`, `install_dir : output_dir`: ensures deployment.

## Dependencies And Build-Time Inputs
- Meson built-ins: `join_paths`, `get_option`, `custom_target`, `foreach`.
- External variable/tool expected in parent build: `SCRIPT_EDITOR`.
- Input templates from same directory.

## Integration Role
Build system bridge between source templates and runtime makepkg module layout.  
Without this file, autodep scripts would not be transformed/installed, so runtime hook registration in those scripts would never execute in installed makepkg environments.

## Risks And Edge Cases
- Assumes `SCRIPT_EDITOR` is correctly defined upstream; missing/incorrect value breaks generation.
- `@BASENAME@` output naming relies on template naming convention; inconsistent source names could produce wrong installed script names.
- No per-source conditional logic; any future module-specific build needs would require extending this loop.

## Study Notes
- The file is intentionally minimal and declarative.
- Centralizes install path composition, keeping autodep module location consistent with other libmakepkg module families.

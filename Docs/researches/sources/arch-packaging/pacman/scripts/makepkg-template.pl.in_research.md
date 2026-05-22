# Research: sources/arch-packaging/pacman/scripts/makepkg-template.pl.in

## Purpose
Perl utility that expands template markers in PKGBUILD-like files by loading versioned template snippets from template directories.

## Important symbols/config
- Defaults:
  - `input => @BUILDSCRIPT@`
  - `template_dir => ['@TEMPLATE_DIR@']`
- Marker model:
  - Marker regex: `# template`
  - Supported commands: `start`, `input`, `end`
  - Key/value syntax: `key=value` pairs separated by semicolons.
- Name validation charset: `[[:alnum:]+_.@-]`.
- Version handling:
  - Loads `<name>-<version>.template` unless `--newest` is set.
  - If symlinked templates are used, resolves with `abs_path` then extracts version from resolved filename.

## Dependencies
- Perl core modules: `Cwd`, `Getopt::Long`, `Module::Load`, `Module::Load::Conditional`.
- Optional runtime i18n via `Locale::gettext` (loaded dynamically to avoid hard dependency).

## Integration role
- Automates template insertion/upgrades in build scripts while preserving non-template content.
- Handles nested blocks by tracking `nesting_level`, replacing block contents with template expansions.

## Risks
- Version detection requires filename suffix `-<version>.template`; unconventional naming breaks loading.
- Invalid marker syntax hard-fails processing.
- Nested marker misuse can unintentionally drop user content inside template blocks (by design).

## Study notes
- Output defaults to in-place rewrite (`--output` defaults to input), so callers must be deliberate in workflows.
- `--newest` is key for bulk template refresh workflows.

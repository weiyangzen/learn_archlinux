# Research: `sources/arch-packaging/pacman/doc/Doxyfile.in`

## Purpose
Template Doxygen configuration used by meson to generate `libalpm` API documentation as man3 pages.

## Important Symbols / Config
- Template placeholders: `@INPUT_DIRECTORY@`, `@OUTPUT_DIRECTORY@`
- Input headers: `lib/libalpm/alpm.h`, `lib/libalpm/alpm_list.h`
- Output mode: `GENERATE_MAN=YES`, `MAN_EXTENSION=.3`, `GENERATE_HTML=NO`, `GENERATE_XML=NO`
- C-oriented parsing: `OPTIMIZE_OUTPUT_FOR_C=YES`
- Preprocessor model: `ENABLE_PREPROCESSING=YES`, `MACRO_EXPANSION=YES`, `EXPAND_ONLY_PREDEF=YES`
- Export macro substitutions in `PREDEFINED` (e.g., `SYMEXPORT=`)

## Dependencies
- Requires `doxygen` binary.
- Consumed by `doc/meson.build` through `configure_file()` and `custom_target('doxygen')`.

## Integration Role
Bridges source headers and installed developer docs (`man3`) in the packaging pipeline.

## Risks
- Hardcoded header list can miss newly added public headers.
- `EXCLUDE_SYMBOLS` for `_alpm_*`/`__alpm_*` may hide symbols if naming conventions change.

## Study Notes
- Config is intentionally minimal-output: manpages only, no web docs.

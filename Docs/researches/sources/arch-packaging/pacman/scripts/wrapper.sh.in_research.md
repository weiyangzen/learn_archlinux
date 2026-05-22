# Research: sources/arch-packaging/pacman/scripts/wrapper.sh.in

## Purpose
Generic in-tree wrapper launcher that executes the real built script from the source/build tree while setting the library search path.

## Important symbols/config
- Template placeholders:
  - `@PROGNAME@` selects target script name.
  - `@PWD@` sets source-tree base directory.
- Runtime exec line:
  - `MAKEPKG_LIBRARY="$DIR"/libmakepkg exec bash -$- "$DIR"/.lib/@PROGNAME@ "$@"`
- Preserves caller shell flags via `bash -$-`.

## Dependencies
- Expects built script at `.lib/@PROGNAME@` relative to configured `DIR`.
- Requires `libmakepkg` directory present in tree.

## Integration role
- Development/test convenience layer so invoking wrapper command uses in-tree scripts and libraries rather than system-installed ones.
- Works with Meson-generated wrappers tracked in `script_wrappers`.

## Risks
- Incorrect `@PWD@` substitution breaks wrapper resolution.
- If `.lib` or `libmakepkg` are out of sync with wrapper generation, behavior diverges from installed binaries.

## Study notes
- Minimal shim by design; almost all runtime behavior is delegated to target script and libmakepkg.

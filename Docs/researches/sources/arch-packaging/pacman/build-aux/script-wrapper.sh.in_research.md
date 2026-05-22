# Research: sources/arch-packaging/pacman/build-aux/script-wrapper.sh.in

- Purpose: Trampoline wrapper to execute scripts against in-tree `libmakepkg` rather than an installed system copy.
- Important symbols/config:
  - `MAKEPKG_LIBRARY=@BUILDDIR@/libmakepkg` environment override.
  - `exec @BASH@ -$- @REAL_PROGPATH@ "$@"` preserves current shell option flags (`-$-`) and forwards args.
  - Template placeholders: `@BUILDDIR@`, `@BASH@`, `@REAL_PROGPATH@`.
- Dependencies: Bash runtime, configured build directory containing `libmakepkg`, build-time variable substitution.
- Integration role: Enables testing/usage of generated scripts inside build tree without installing artifacts system-wide.
- Risks:
  - If placeholder substitution fails, wrapper becomes non-executable or points to wrong runtime path.
  - `MAKEPKG_LIBRARY` override may hide environment-related issues that appear only in installed layout.
- Study notes:
  - Size/type: 218 bytes, Bash template script, ASCII text.
  - Uses `exec` to avoid extra process layer and preserve exit status semantics.

# Research: sources/base-system/bash/builtins/cd.def

Purpose: Implements directory-state builtins `cd` and `pwd`, including logical/physical path semantics and variable updates.

Important symbols/config:
- Core functions: `cd_builtin`, `pwd_builtin`, `change_to_directory`, `bindpwd`, `setpwd`, `resetpwd`.
- Globals/options: `cdspelling`, `cdable_vars`, `eflag`, `xattrflag`, `xattrfd`, `verbatim_pwd`.
- Supports `cd` flags `-L/-P/-e` and optional `-@` (`O_XATTR`), plus `CDPATH`, `OLDPWD`, spelling and variable fallback logic.

Dependencies:
- Relies on shell variable binding/export mechanics (`PWD`, `OLDPWD`).
- Uses path canonicalization helpers (`sh_canonpath`, `sh_physpath`, `make_absolute`) and filesystem APIs (`chdir`, `openat`, `fchdir`).

Integration role:
- Primary owner of shell working-directory state (`the_current_working_directory`).
- Coordinates POSIX behavior, symlink policy, and user-visible path echoing.

Risks:
- Complex path/canonicalization fallbacks; behavior differs in POSIX mode and long-path/error cases.
- Extended-attribute directory mode keeps FD state (`xattrfd`), requiring careful lifecycle cleanup.

Study notes:
- One of the highest-complexity builtins; path normalization and variable propagation code are key maintenance hotspots.

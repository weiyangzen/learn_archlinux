# Research: sources/base-system/acl/include/Makemodule.am

## Purpose
Automake fragment that declares ACL public/internal headers and custom install/uninstall logic for exported headers.

## Important symbols/config
- `noinst_HEADERS`: lists internal header set staged in build (`include/libacl.h`, `include/acl.h`, `include/acl_ea.h`, `include/misc.h`, `include/walk_tree.h`).
- `SUBST_INSTALL_HEADER`: shell macro that rewrites header text before install, replacing `EXPORT` with `extern` via `sed`.
- `install-libacl_h`: installs transformed `include/libacl.h` into `$(pkgincludedir)`.
- `install-acl_h`: installs transformed `include/acl.h` into `$(sysincludedir)`.
- `install-data-local`: extends default install with both install targets.
- `uninstall-local`: removes the two installed headers.

## Dependencies
- Build tools: Automake variables/macros (`$(SED)`, `$(MKDIR_P)`, `$(INSTALL_HEADER)`, `$(RM)`).
- Header API convention: source headers use `EXPORT` macro marker that should not appear in installed headers.

## Integration role
Bridges internal header authoring conventions and installed ABI-facing headers. It controls exactly which headers become user-consumable and in which include roots.

## Risks
- If `EXPORT` usage changes in headers, sed substitution may become incomplete or overbroad.
- Installing only `acl.h` and `libacl.h` implies other headers are internal; accidental external dependency on internal headers may break downstream builds.
- Shell-based transform pipeline can fail silently if tool variables are misconfigured in unusual build environments.

## Study notes
- Distinguishes system-level include (`sysincludedir`) from package include (`pkgincludedir`), signaling two API layers.
- Temporary file pattern (`include/<file>.t`) is cleaned each run; useful for tracing install-time header rewriting behavior.

# Research: sources/base-system/acl/doc/INSTALL

## Purpose
Generic GNU installation instructions (autoconf/automake workflow) included in the ACL package for configure/build/install, staging, portability, and cross-compilation guidance.

## Important Symbols / Config / Interfaces
- Primary workflow: `./configure && make && make install`.
- Validation/cleanup targets: `make check`, `make installcheck`, `make clean`, `make distclean`, `make uninstall`, `make distcheck`.
- Key config controls: `--prefix`, `--exec-prefix`, `DESTDIR`, `--host`, `--build`, `--target`, `--cache-file`, `--enable-*`, `--with-*`.
- Environment-driven overrides: `CC`, `CFLAGS`, `LIBS`, `CONFIG_SITE`, `CONFIG_SHELL`.

## Dependencies
- Assumes autotools-generated `configure`, `Makefile` targets, `config.sub`, and standard GNU build toolchain.
- Mentions platform-specific caveats (HP-UX, Solaris, Tru64, Haiku, macOS universal binaries).

## Integration Role
Serves as portable build/runbook reference for packagers and maintainers; complements project-specific instructions (README).

## Risks / Watchpoints
- This is generic upstream GNU text, not ACL-specific guarantees; certain targets/options may be absent in practice.
- Misuse of relocation (`prefix` overrides vs `DESTDIR`) can cause partial relocations or runtime linker issues.
- Cache reuse (`config.cache`) can preserve stale detection results.

## Study Notes
- For reproducible packaging, prefer explicit `configure` flags and clean build directories.
- Verify ACL-specific targets/options from actual top-level build files before scripting automation.

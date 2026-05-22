# Research: sources/arch-packaging/packages/pacman/0001-libalpm-invalidate-curl-data-in-child.patch

## Purpose
Downstream patch for pacman/libalpm to prevent child-process crashes by invalidating curl multi-handle state after fork/chroot flow.

## Important Symbols / Config
- Commit metadata date: 2026-04-30.
- Targets `lib/libalpm/util.c` inside `_alpm_run_chroot(...)`.
- Adds guarded block under `#ifdef HAVE_LIBCURL` setting `handle->curlm = NULL`.
- Rationale links to curl issue `#21466`.

## Dependencies
- Applied during `prepare()` from `PKGBUILD` patch loop.
- Effective only when pacman is compiled with libcurl support.

## Integration Role
Hardens package manager behavior in child context used for chroot/scriptlet operations by preventing unsafe inherited curl state usage.

## Risks
- If upstream significantly refactors libalpm handle internals, patch may fail or become incorrect.
- Nulling handle in child assumes no child-path operation expects usable curl session.

## Study Notes
- Patch is additive and minimal (5 inserted lines), making it low-complexity but high-impact for crash avoidance.

# Research: `sources/arch-packaging/devtools/src/lib/build/offload.sh`

## Purpose
This library script provides the offload subsystem used by `pkgctl build --offload`: client-side packaging/transfer/download orchestration and server-side helper subcommands (`create-builddir`, `build`, `collect-files`, `collect-logs`, `clean-builddir`).

## Important symbols and configuration
- Include guard: `DEVTOOLS_INCLUDE_BUILD_OFFLOAD_SH`.
- Offload cache root: `PKGCTL_OFFLOAD_CACHE_HOME="${XDG_CACHE_HOME:-$HOME/.cache}/pkgctl/offload"`.
- CLI entry points:
  - `pkgctl_build_offload_usage`
  - `pkgctl_build_offload` dispatcher for internal subcommands.
- Client flow function: `pkgctl_build_offload_client(pkgbase, repo, arch, server, ...)`.
- Server helpers:
  - `pkgctl_build_offload_server_create_builddir`
  - `pkgctl_build_offload_server_build`
  - `pkgctl_build_offload_server_collect_files`
  - `pkgctl_build_offload_server_collect_logs`
  - `pkgctl_build_offload_server_clean_builddir`

## Dependencies
- Sourced modules: `lib/common.sh`, `lib/util/makepkg.sh`, plus makepkg messaging utility.
- External commands/protocols: `ssh`, `rsync`, `mktemp`, `bsdtar`, `makepkg`, `find`, `mv`, `rmdir`, `rm`.
- Relies on shared shell arrays/vars from common tooling context, especially `SSH_OPTS`, `RSYNC_OPTS`, `WORKDIR`, `LOGDEST`, `PKGDEST`, `SRCEXT`.

## Integration role
- Called by `pkgctl_build` when `OFFLOAD=1`.
- Client side does:
  - Create source-only tarball with `makepkg_source_package` into temporary dir.
  - Ask remote server for isolated build dir.
  - Upload source package via `rsync`.
  - Trigger remote build through `ssh ... pkgctl offload build ...`.
  - On success collect package files + logs; on failure collect logs only.
  - Download artifacts, cleanup remote build dir, move logs/packages to local destinations, and restore potentially modified `PKGBUILD`.
- Server side does:
  - Expand source tarball and invoke computed build tool (`${repo}-${arch}-build` or `${repo}-build`).
  - Compute downloadable package list using `makepkg --packagelist` with composed makepkg configs.

## Risks and edge cases
- Transport and command execution depend on remote environment parity (matching `pkgctl` availability and build tooling names).
- `ssh -t` allocates TTY for remote build; automation contexts may need compatible SSH policy.
- On build failure, package files are absent by design and function returns error after log retrieval.
- Config composition in `collect-files` depends on user and repo/arch-specific makepkg config files; missing or divergent configs may alter expected package list.
- Temporary workaround removing empty `src/` directory indicates upstream makepkg behavior dependency.

## Study notes
- Source package transfer as intermediate artifact is a correctness measure: it preserves checksum validation and includes local ancillary files (install scripts/changelogs).
- Multilib fallback logic in server collection maps empty arch to `x86_64` for config selection.
- File download list always includes `PKGBUILD` plus logs, allowing local tree to capture version bumps from remote `update_pkgver`-style mutations.

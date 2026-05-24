## `sources/base-system/sudo/scripts/pp` (chunk `00001/00002`)
Partial view of a large `sh` script implementing **PolyPackage (`pp`)**, a cross-platform packaging driver and DSL interpreter.

### Purpose
- Parses package spec input (`.pp` directives or stdin), normalizes metadata/files/services, and dispatches to platform-specific backends.
- Produces native package artifacts (AIX `bff`, HP-UX depot, Solaris `pkg`, Debian `deb`, RPM, macOS pkg/dmg, BSD pkg, etc.).
- Optionally generates an install helper script via backend-specific `*_install_script`.

### Important symbols and configuration
- Core options/state: `pp_opt_*`, `pp_errors`, `pp_platform`, `pp_wrkdir`, `pp_destdir`.
- Entry flow: `pp_main -> pp_parseopts -> pp_set_platform -> pp_drive -> pp_backend`.
- Frontend DSL parser: `pp_frontend`, section handlers for `%set`, `%files`, `%pre/%post/%preun/%postun`, `%depend`, `%conflict`, `%service`, `%if/%else/%endif`.
- File modeling and validation: `pp_files_expand`, `pp_files_check_duplicates`, `pp_files_check_coverage`, `pp_files_ignore_others`.
- Service model defaults: `pp_service_init_vars`, `pp_load_service_vars`, `pp_service_scan_groups`.
- Backend dispatch wrappers: `pp_backend*` functions resolved through `pp_platform` (dynamic function indirection).
- Shared service helpers: SysV/script generation and systemd helper blocks (`pp_systemd_*` near chunk end).

### External dependencies (high level)
- Core Unix tools: `sed`, `awk`, `grep`, `sort`, `join`, `find`, `cpio`, `tar`, `gzip`, `file`, `strip`, `readlink`, `ls`, `uname`, etc.
- Platform toolchains:
  - Debian: `dpkg`, `dpkg-deb`, `fakeroot`, `md5sum`, `lsb_release`.
  - RPM: `rpmbuild|rpm`.
  - Solaris: `pkgmk`, `pkgtrans`, `pkgadd`, `pkgrm`, `svcadm`, `svccfg`.
  - AIX: `installp`, `backup`, `mkssys`, `lssrc`.
  - HP-UX: `swpackage`, `swinstall`, `swremove`.
  - macOS: `mkbom`, `xar`, `hdiutil`, `installer`, `launchctl`.
  - BSD: `pkg`.

### Integration role
- Acts as a packaging abstraction layer: one `.pp` definition feeds many OS packaging formats.
- Maintains intermediate artifacts under `$pp_wrkdir` (`%files.*`, `%post.*`, temp manifests/scripts), then backend converts these into native package metadata/layouts.
- Supports service lifecycle integration across init systems (SysV, SMF, launchd, systemd).

### Risks and notable issues in this chunk
- Security surface:
  - Heavy use of `eval` (`--eval`, `%set` sourced scripts, command-line `var=value` injection path).
  - Sources generated shell fragments from parsed input.
- Robustness:
  - Many unquoted expansions and command substitutions; whitespace/special-char paths can break behavior.
  - Aggressive cleanup (`rm -rf`) and transient-file mutation in shared destdir.
- Portability/aging:
  - Legacy commands/syntax (`typeset`, old `sort` flags, platform-specific assumptions).
- Apparent defects visible in chunk:
  - `pp_deb_conflict` uses `$vers` instead of `$_vers` when formatting versioned conflicts.
  - `pp_backend_kit_kits` writes `chmod ... "$INSTTRL/$CODE.image"` (likely typo vs `INSTCTRL`).
  - Chunk ends mid-function (`pp_systemd_service_remove_common`), so service-removal logic is incomplete in this view.

### Study notes
- First pass to understand behavior: trace `pp_main`, `pp_drive`, `pp_frontend`, then one backend (`deb` or `rpm`) end-to-end.
- For DSL semantics, focus on `%files` parsing (`pp_files_expand`) and section finalization logic in `pp_frontend`.
- For service behavior, compare backend-specific service generators plus shared `pp_systemd_*` helpers.
- Validate assumptions against chunk 2 before concluding on full systemd/remove flow and remaining backend implementations.

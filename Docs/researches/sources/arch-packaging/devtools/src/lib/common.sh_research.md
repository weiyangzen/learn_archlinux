# Research: sources/arch-packaging/devtools/src/lib/common.sh

## Purpose
Core shared runtime for devtools: environment defaults, colorized logging, traps, locks, package parsing, and general utilities.

## Important symbols/config
- Include guard stores/restores nounset mode: `DEVTOOLS_INCLUDE_COMMON_SH="$(set +o|grep nounset)"`.
- Sources `/usr/share/makepkg/util.sh` and enforces `LANG=C.UTF-8`.
- Exports ecosystem constants: GitLab/repo namespaces, `GIT_REPO_SPEC_VERSION`, SSH/rsync options, keyring path.
- Output helpers: `stat_busy/progress/done/failed`, `msg_success/error/warn`.
- Lifecycle helpers: `setup_workdir`, `cleanup`, `abort`, `trap_abort`, `trap_exit`, `die`.
- Locking API: `lock`, `slock`, `lock_close` using `flock` with FD management.
- Package/version utilities: `pkgver_equal`, `find_cached_package`, `check_package_validity`, `grep_pkginfo`, `getpkgname`, `getpkgbase`, `getpkgdesc`, `is_debug_package`.
- String/date utilities: `join_by`, `trim_string`, `relative_date_unit`, `regex_escape`, `is_globfile`.

## Dependencies
- makepkg utility library and its message/color functions.
- External commands: `tput`, `flock`, `mktemp`, `bsdtar`, `awk`, `sha256sum`, `date`, `sed`, etc.

## Integration role
Foundational library consumed by most command modules; defines shared behavior and operational contracts.

## Risks
- Linux/GNU assumptions (`date -d`, `stat -c`, `find` behavior) reduce portability.
- `check_package_validity` assumes current dir has authoritative `PKGBUILD` for hash comparison.
- `lock`/`slock` use `eval` FD opening; safe in context but sensitive if parameters are not trusted.

## Study notes
`find_cached_package` performs strict filename decomposition and inode de-duplication, then fails on ambiguous multi-match results.

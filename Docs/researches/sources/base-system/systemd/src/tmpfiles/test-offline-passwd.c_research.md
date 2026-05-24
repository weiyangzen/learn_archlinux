# Research: sources/base-system/systemd/src/tmpfiles/test-offline-passwd.c

Source group: `group-008863-97bc28fe7916`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/tmpfiles/meson.build`
- **Purpose:** Build wiring for tmpfiles components.
- **Important symbols/config:** `ENABLE_TMPFILES` gate; defines `offline_passwd_c`; creates `systemd-tmpfiles`, `systemd-tmpfiles.standalone`, and `test-offline-passwd`.
- **Dependencies:** `libacl_cflags`; standalone links `libc_wrapper_static`, `libbasic_static`, `libshared_static`, `libsystemd_static`.
- **Integration role:** Ensures offline passwd logic is compiled into both runtime binary and test target.
- **Risks:** Feature disabled at configure time silently skips this subtree; standalone and main target can drift if link/object assumptions change.
- **Study notes:** Start here to see what code paths are test-covered and which binary variant pulls which libs.

## `sources/base-system/systemd/src/tmpfiles/offline-passwd.c`
- **Purpose:** Resolve user/group names to IDs without NSS, for `--root`/offline operation.
- **Important symbols/config:** `open_passwd_file()`, `populate_uid_cache()`, `populate_gid_cache()`, `name_to_uid_offline()`, `name_to_gid_offline()`, `uid_gid_hash_ops`.
- **Dependencies:** `chase_and_open` path safety, `fgetpwent_sane`/`fgetgrent_sane` parsing, `Hashmap` APIs, pointer/int UID/GID conversion macros.
- **Integration role:** Called by tmpfiles ownership resolution fallback when online lookup is unavailable/inappropriate.
- **Risks:** Hardcoded file sources (`/etc/*` and `/usr/lib/*`), first-seen entry wins on duplicates, cache lifetime/ownership is caller-managed.
- **Study notes:** Important behavior: lazy cache init and `-ESRCH` on miss; “root” special-casing happens in caller (`tmpfiles.c`), not here.

## `sources/base-system/systemd/src/tmpfiles/offline-passwd.h`
- **Purpose:** Public interface for offline identity lookup helpers.
- **Important symbols/config:** `name_to_uid_offline(...)`, `name_to_gid_offline(...)`.
- **Dependencies:** `shared-forward.h` for `Hashmap`/type forward declarations.
- **Integration role:** Thin boundary consumed by tmpfiles core logic.
- **Risks:** Interface exposes mutable cache pointer contract; misuse can cause repeated reparsing or leaks.
- **Study notes:** Keep this API in sync with cache semantics in `.c` and call sites in `find_uid/find_gid`.

## `sources/base-system/systemd/src/tmpfiles/test-offline-passwd.c`
- **Purpose:** Basic functional test for offline UID/GID resolution and cache reuse behavior.
- **Important symbols/config:** `test_resolve_one()`, `parse_argv()` with `--root`, repeated calls to validate cached lookup path.
- **Dependencies:** test infra (`tests.h`, logging setup), option parser, `Hashmap` cleanup macros.
- **Integration role:** Confirms offline resolver works for default and explicit names across uid+gid lookups.
- **Risks:** Assertions are relaxed when custom name/root used (`relaxed = name || arg_root`), so strict success coverage is limited in those modes.
- **Study notes:** Useful minimal repro harness for debugging passwd/group content under alternate roots.

## `sources/base-system/systemd/src/tmpfiles/tmpfiles.c`
- **Purpose:** Main `systemd-tmpfiles` engine: parse tmpfiles rules, then create/remove/clean/purge filesystem objects safely.
- **Important symbols/config:**
- `OperationMask` and phased execution (`PURGE` → `REMOVE/CLEAN` → `CREATE`).
- `ItemType` rule alphabet (`f/d/L/C/w/a/k/h/...`) and modifiers (`+ - = ~ ^ $ ? !`).
- `Context` caches (`items`, `globs`, `unix_sockets`, `uid_cache`, `gid_cache`).
- Core pipelines: `parse_line()` → `process_item_array()` → per-type handlers (`create_*`, `remove_*`, `clean_*`, `purge_*`).
- **Dependencies:** heavy use of systemd utility layers (`chase`, `path/util`, `conf-files`, ACL/xattr/capability/SELinux helpers, btrfs helpers, globbing, option parser, image dissection/mount).
- **Integration role:** Central implementation behind CLI (`--create/--clean/--remove/--purge`, `--root`, `--image`, `--user`, `--graceful`, `--inline`, etc.); integrates offline passwd resolution via `find_uid/find_gid` and `offline-passwd.*`.
- **Risks:**
- Very large surface area with many syscall/error paths; regression risk is high in path-safety and recursive deletion logic.
- Security-sensitive behavior depends on correct `chase`/`O_NOFOLLOW`/mountpoint checks and hardlink protections.
- Behavior nuances (duplicate rule handling, `/var/run` rewrite, graceful unknown users/groups, glob vs non-glob ordering) can surprise operators.
- **Study notes:**
- Best entry points: `run()`, `parse_argv()`, `parse_line()`, `process_item()`.
- For safety analysis, trace `path_open_parent_safe()`, `path_open_safe()`, `rm_if_wrong_type_safe()`, and `dir_cleanup()`.
- For ownership resolution behavior under chroots/images, trace `find_uid()/find_gid()` fallback chain into offline cache.


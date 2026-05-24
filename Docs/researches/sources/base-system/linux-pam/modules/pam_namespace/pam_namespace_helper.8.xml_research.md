# Research: sources/base-system/linux-pam/modules/pam_namespace/pam_namespace_helper.8.xml

Source group: `group-003740-f0426cecd2c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/linux-pam/modules/pam_namespace/README.xml`
- **Purpose**: Aggregates module documentation into one article by XIncluding sections from `pam_namespace.8.xml` and `namespace.conf.5.xml`.
- **Important symbols/config**: Uses DocBook `xi:include` with `xpointer(id(...))` to pull named sections (`name`, `description`, `options`, config description/examples).
- **Dependencies**: Build-time DocBook/XSLT toolchain and source XML IDs staying stable.
- **Integration role**: Source for generated `README.html` and installed module text doc via `meson.build`.
- **Risks**: ID drift in referenced XML breaks include resolution; content coupling across files is strict.
- **Study notes**: Treat as a composition layer, not authoritative semantics; semantics live in manpage XML files.

## `sources/base-system/linux-pam/modules/pam_namespace/argv_parse.c`
- **Purpose**: Generic string-to-argv parser used for config-line tokenization with quote/backslash handling.
- **Important symbols/config**: `argv_parse()`, `argv_free()`, parser states `STATE_WHITESPACE|TOKEN|QUOTED`; escapes `\n \t \b`.
- **Dependencies**: `argv_parse.h`, libc (`malloc/realloc`, `isspace`, `strlen`), `INT_MAX` guard.
- **Integration role**: `pam_namespace.c` uses this in `process_line()` to parse `namespace.conf` entries robustly.
- **Risks**: Only double-quote model; no single-quote syntax; malformed escape-at-end behavior falls back to literal `\`; caller must use `argv_free`.
- **Study notes**: Memory layout is contiguous token buffer + pointer array (`argv_free` frees `*argv` then `argv`).

## `sources/base-system/linux-pam/modules/pam_namespace/argv_parse.h`
- **Purpose**: Public interface for argument parser utility.
- **Important symbols/config**: `int argv_parse(const char*, int*, char***)`, `void argv_free(char**)`.
- **Dependencies**: Consumed by `pam_namespace.c` and implemented in `argv_parse.c`.
- **Integration role**: Enables shell-like field parsing in config processing.
- **Risks**: Contract assumes parser-allocated argv ownership; misuse can leak/free invalid memory.
- **Study notes**: Header comments document escaping/quoting expectations mirrored in `namespace.conf.5.xml`.

## `sources/base-system/linux-pam/modules/pam_namespace/md5.c`
- **Purpose**: In-tree MD5 implementation used for instance-name hashing.
- **Important symbols/config**: `MD5Init/Update/Final/Transform/MD5`; `byteReverse` for big-endian; `MD5STEP` round macros.
- **Dependencies**: `md5.h`, `pam_inline.h` (`pam_overwrite_object`), endian macro `WORDS_BIGENDIAN`.
- **Integration role**: `pam_namespace.c:md5hash()` uses it when names exceed `NAMESPACE_MAX_DIR_LEN` or `gen_hash` is set.
- **Risks**: MD5 is collision-weak cryptographically, but here used as deterministic shortening/obfuscation token, not integrity.
- **Study notes**: Context is wiped at finalization; algorithm is legacy but portable and self-contained.

## `sources/base-system/linux-pam/modules/pam_namespace/md5.h`
- **Purpose**: Type and API declarations for local MD5 implementation.
- **Important symbols/config**: `struct MD5Context`, `MD5_DIGEST_LENGTH`, `MD5_CTX` alias.
- **Dependencies**: `pam_cc_compat.h` for alignment attributes/compat macros.
- **Integration role**: Shared contract for `md5.c` and callers (`pam_namespace.c`).
- **Risks**: `uint32` assumes `unsigned int` width; portability depends on platform assumptions.
- **Study notes**: `MD5Transform` prototype uses `in[MD5_DIGEST_LENGTH]` even though transform consumes 16 words (matches constant value 16).

## `sources/base-system/linux-pam/modules/pam_namespace/meson.build`
- **Purpose**: Unified per-module build/install recipe; this directory’s behavior is selected when `module == 'pam_namespace'`.
- **Important symbols/config**: For `pam_namespace`: requires `HAVE_UNSHARE`, adds sources `md5.c`/`argv_parse.c`, links `libselinux`; exports via `module.map`.
- **Dependencies**: Meson toolchain, DocBook tools (`xmllint`, `xsltproc`), PAM core deps, SELinux dep, helper/service templates.
- **Integration role**: Builds shared PAM module, docs/manpages, installs `namespace.conf`, `namespace.init`, `pam_namespace_helper`, `pam_namespace.service`, and creates `namespace.d` dir.
- **Risks**: Feature gating can silently skip module on missing kernel/lib capabilities; doc build fails if XML include/schema validation breaks.
- **Study notes**: `README.xml` is transformed to txt docs; helper/service are configured from `.in` templates with install-time paths.

## `sources/base-system/linux-pam/modules/pam_namespace/module.map`
- **Purpose**: Linker version-script controlling exported symbols.
- **Important symbols/config**: Exports only `pam_sm_open_session` and `pam_sm_close_session`; hides all others (`local: *`).
- **Dependencies**: Consumed by linker args in `meson.build`.
- **Integration role**: Enforces proper PAM module ABI surface and symbol hygiene.
- **Risks**: Missing exported entrypoints would make module unloadable by PAM.
- **Study notes**: Confirms this module implements only session hooks.

## `sources/base-system/linux-pam/modules/pam_namespace/namespace.conf`
- **Purpose**: Sample/default admin config for polyinstantiation rules.
- **Important symbols/config**: Four-column format (`polydir`, `instance_prefix`, `method`, `uid-list`); example lines commented out.
- **Dependencies**: Parsed by `pam_namespace.c` and documented in `namespace.conf.5.xml`.
- **Integration role**: Operational policy input; controls which dirs are namespaced and for whom.
- **Risks**: Misconfigured parent dirs/modes weaken isolation; comments highlight requirement for mode `000` and root/adm exceptions.
- **Study notes**: Demonstrates level-based `/tmp` and `$HOME` expansion patterns.

## `sources/base-system/linux-pam/modules/pam_namespace/namespace.conf.5.xml`
- **Purpose**: Authoritative manpage for `namespace.conf` format and semantics.
- **Important symbols/config**: Methods (`user`, `level`, `context`, `tmpfs`, `tmpdir`), flags (`create`, `iscript`, `noinit`, `shared`, `mntopts`), `~` exclusive user-list behavior.
- **Dependencies**: SELinux behavior references, pam module option interactions (`ignore_instance_parent_mode`, `gen_hash`).
- **Integration role**: Defines admin contract that `process_line()/parse_method()` implements.
- **Risks**: Powerful script hooks (`namespace.init`) run as root; unsafe path handling called out explicitly.
- **Study notes**: Documents merge behavior for `/etc/security/namespace.d` and vendor dir with same-basename override.

## `sources/base-system/linux-pam/modules/pam_namespace/namespace.init`
- **Purpose**: Default root-privileged init script run after instance setup; initializes new polyinstantiated home dirs.
- **Important symbols/config**: Args `$1..$6` include safe-path flags; only acts when `$5` safe and directory newly created.
- **Dependencies**: `getent`, `cut`, `cp`, `chown`, `chmod`, optional `/sbin/restorecon`, `/etc/login.defs` UMASK.
- **Integration role**: Post-mount customization hook invoked by `inst_init()` unless disabled.
- **Risks**: Root execution on user-influenced paths; script mitigates with provided safety flags but still requires careful edits.
- **Study notes**: Copies `/etc/skel` to homedir and reapplies ownership/mode/SELinux labeling.

## `sources/base-system/linux-pam/modules/pam_namespace/pam_namespace.8.xml`
- **Purpose**: Main module manpage (PAM session module behavior/options/files).
- **Important symbols/config**: Options include `unmnt_remnt`, `unmnt_only`, `require_selinux`, `gen_hash`, `mount_private`, `unmount_on_close`, context-selection flags.
- **Dependencies**: References `namespace.conf`, mount shared-subtree semantics, optional vendor fallback paths.
- **Integration role**: User-facing specification for `pam_namespace.c` argument parsing and return behavior.
- **Risks**: Explicitly warns module must not be called from multithreaded processes; mount namespace side effects are substantial.
- **Study notes**: Clarifies lifecycle: setup in `open_session`, optional explicit unmount behavior in `close_session`.

## `sources/base-system/linux-pam/modules/pam_namespace/pam_namespace.c`
- **Purpose**: Core implementation of session namespace setup/teardown with secure path handling and polyinstantiation.
- **Important symbols/config**:
  - Entry points: `pam_sm_open_session`, `pam_sm_close_session`.
  - Config pipeline: `read_namespace_dir` → `parse_config_file` → `process_line`/`parse_method`.
  - Security-critical FS ops: `secure_opendir`, `secure_umount`, `check_safe_path`, protect-bind stack (`protect_mount`/`unprotect_dirs`).
  - Setup flow: `setup_namespace` + `ns_setup` + `create_instance` + `inst_init`.
  - Naming/SELinux: `poly_name`, `form_context`, `md5hash`.
- **Dependencies**: PAM APIs/data store, Linux mount namespace syscalls (`unshare`, `mount`, `umount2`), SELinux APIs (conditional), `argv_parse`, `md5`.
- **Integration role**: Executes policy from `namespace.conf*`, manages lifecycle data via `pam_set_data`, and coordinates helper script invocation.
- **Risks**:
  - High privilege + mount/fs mutation surface; correctness depends on fd-based race defenses.
  - `ignore_instance_parent_mode` can reduce isolation guarantees.
  - External script execution (`namespace.init`) is a major trust boundary.
  - `tmpdir` cleanup shells out to `/bin/rm -rf` (with fchdir mitigation).
- **Study notes**:
  - Strong hardening pattern: operate via secure dir fds and `/proc/self/fd/*` magic links.
  - Vendor override semantics for `namespace.conf` and `namespace.d` are implemented directly.
  - Auto-enables `mount_private` when root mount appears shared (`/proc/self/mountinfo` parsing).

## `sources/base-system/linux-pam/modules/pam_namespace/pam_namespace.h`
- **Purpose**: Shared definitions for module implementation.
- **Important symbols/config**:
  - Paths: `PAM_NAMESPACE_CONFIG`, `NAMESPACE_INIT_SCRIPT`, `NAMESPACE_D_GLOB`, vendor fallbacks.
  - Flags: module (`PAMNS_*`) and polydir (`POLYDIR_*`).
  - Core structs: `polydir_s`, `protect_dir_s`, `instance_data`.
  - Enums: `polymethod`, `unmnt_op`.
- **Dependencies**: Linux/PAM headers, SELinux headers behind `WITH_SELINUX`, local `md5.h`.
- **Integration role**: Contract between parser/setup/cleanup routines in `pam_namespace.c`.
- **Risks**: Linux-only compile guard; many fixed-size path buffers (`PATH_MAX`) require careful formatting checks (implemented via `pam_sprintf`).
- **Study notes**: Encodes operational assumptions (e.g., namespace data keys for PAM handle state transfer).

## `sources/base-system/linux-pam/modules/pam_namespace/pam_namespace.service.in`
- **Purpose**: systemd unit template to run helper at boot.
- **Important symbols/config**: `ExecStart=@sbindir@/pam_namespace_helper`, ordered before `multi-user.target`, no default dependencies.
- **Dependencies**: systemd, configured install path substitution.
- **Integration role**: Ensures instance parent dirs exist before login services rely on polyinstantiation.
- **Risks**: Startup ordering issues could delay/skip directory preparation if unit not enabled.
- **Study notes**: Description directly ties helper behavior to `namespace.conf`.

## `sources/base-system/linux-pam/modules/pam_namespace/pam_namespace_helper.8.xml`
- **Purpose**: Manpage for helper utility.
- **Important symbols/config**: States helper creates needed namespace mount points except `$HOME` entries.
- **Dependencies**: References `pam_namespace(8)` and startup usage with systemd.
- **Integration role**: Documents operational prerequisite step outside PAM session runtime.
- **Risks**: Overstates/underspecifies if parser behavior diverges from helper script parser simplification.
- **Study notes**: Intended both for boot-time automation and manual admin runs after config changes.

## `sources/base-system/linux-pam/modules/pam_namespace/pam_namespace_helper.in`
- **Purpose**: Shell helper that pre-creates `instance_prefix` directories from config.
- **Important symbols/config**: `CONF=@SCONFIGDIR@/namespace.conf`; `sed` strips whitespace/comments/`$HOME` lines; loop creates missing dirs with `mkdir --mode=0 -Z`.
- **Dependencies**: POSIX shell + `sed` + GNU `mkdir` SELinux `-Z` behavior.
- **Integration role**: Bootstraps required parent directories so runtime module can enforce secure expectations.
- **Risks**: Parsing is intentionally simplified and may not match full `process_line()` quoting/escaping behavior in edge cases.
- **Study notes**: Emits `mkdir ...` to stdout before creation, useful for audit/debug.

## `sources/base-system/linux-pam/modules/pam_namespace/tst-pam_namespace`
- **Purpose**: Minimal test wrapper to verify module can be `dlopen`’d.
- **Important symbols/config**: Calls shared test harness `../../tests/tst-dlopen .libs/pam_namespace.so`.
- **Dependencies**: Built module in `.libs`, common test script.
- **Integration role**: Smoke test guarding loadability/ABI export correctness.
- **Risks**: Does not validate runtime namespace behavior, only binary load.
- **Study notes**: Complements `module.map` export restrictions by checking actual dynamic loading path.


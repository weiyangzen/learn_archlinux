# Research: sources/base-system/systemd/src/nss-systemd/nss-systemd.sym

Source group: `group-008758-5b4b2f352fb8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/nss-systemd/meson.build`
- **Purpose**: Registers the `nss_systemd` NSS module in systemd’s Meson module list.
- **Important symbols/configuration**:  
  `name='nss_systemd'`, `conditions=['ENABLE_NSS_SYSTEMD']`, sources `nss-systemd.c` + `userdb-glue.c`, symbol version script `nss-systemd.sym`.
- **Dependencies**: Uses shared `nss_template` build metadata and Meson `files()`/`current_source_dir()`.
- **Integration role**: Build-time gate for whether this NSS backend is produced/exported.
- **Risks**: Feature silently absent if `ENABLE_NSS_SYSTEMD` is off; export surface controlled by `.sym`, so mismatch can break runtime symbol resolution.
- **Study notes**: Check where `ENABLE_NSS_SYSTEMD` is set and how `nss_template` configures install path/SONAME for glibc NSS loading.

### FILE: `sources/base-system/systemd/src/nss-systemd/nss-systemd.c`
- **Purpose**: Implements glibc NSS entrypoints for passwd/group/shadow/initgroups via systemd userdb/groupdb/membershipdb, plus synthetic fallback identities (`root`, `nobody`).
- **Important symbols/configuration**:  
  Static synthesized records (`root_*`, `nobody_*`), per-database iterator state in `GetentData` with mutex, exported entrypoints `_nss_systemd_get*`, `_set*ent`, `_end*ent`, `_initgroups_dyn`, recursion guard `_nss_systemd_block()`/`_is_blocked()`.  
  Env toggles: `SYSTEMD_NSS_BYPASS_SYNTHETIC` and checks for dynamic behavior delegated through glue layer.
- **Dependencies**: glibc NSS ABI (`<nss.h>`), POSIX passwd/group/shadow structs, pthread mutexes, systemd helpers (`valid_user_group_name`, `synthesize_nobody`, `default_root_shell`, userdb/groupdb APIs, packing helpers from `userdb-glue.c`).
- **Integration role**: Main NSS plugin logic called by libc during user/group lookups and enumeration; mediates between libc ABI and systemd’s record model.
- **Risks**:  
  Buffer packing is manual and error-prone (alignment/pointer-array layout assumptions).  
  Recursive NSS lookups require correct block/unblock balance; leaks could suppress legitimate lookups on thread.  
  Iteration intentionally incomplete/duplicative in some paths (documented behavior), which callers must tolerate.  
  Shadow handling drops `incomplete` records, potentially surprising in partial-permission environments.
- **Study notes**: Focus on the two-phase `getgrent_r` logic (native groups then membership-only synthetic extension), and how `NSS_STATUS_*` + `errnop` are mapped for glibc expectations.

### FILE: `sources/base-system/systemd/src/nss-systemd/nss-systemd.h`
- **Purpose**: Declares thread-local recursion guard API for the NSS module.
- **Important symbols/configuration**: `_nss_systemd_block(bool)`, `_nss_systemd_is_blocked()`, cleanup helper `_nss_systemd_unblockp`.
- **Dependencies**: `shared-forward.h` and systemd assert macros (`assert_se` used in inline helper).
- **Integration role**: Shared contract used by both main NSS entrypoint code and glue code to prevent recursive self-resolution loops.
- **Risks**: Misuse of block/unblock pairing can cause underflow/overflow errors or persistent blocked state in thread.
- **Study notes**: Track all `_cleanup_(_nss_systemd_unblockp)` scopes; they are critical to exception-safe unblocking.

### FILE: `sources/base-system/systemd/src/nss-systemd/nss-systemd.sym`
- **Purpose**: ELF version script defining exported NSS symbols.
- **Important symbols/configuration**: Exports glibc-required `_nss_systemd_*` entrypoints and additionally `_nss_systemd_block`/`_is_blocked`; `local: *;` hides everything else.
- **Dependencies**: Linker version-script support and symbol naming conventions expected by NSS loader.
- **Integration role**: Ensures correct public ABI and minimizes accidental symbol exposure.
- **Risks**: Missing/renamed exports break NSS runtime lookup; extra exports can create ABI drift.
- **Study notes**: Keep `.sym` synchronized with implemented entrypoints and any future ABI additions.

### FILE: `sources/base-system/systemd/src/nss-systemd/userdb-glue.c`
- **Purpose**: Converts systemd `UserRecord`/`GroupRecord` objects to NSS ABI structs and implements lower-level lookup helpers used by `nss-systemd.c`.
- **Important symbols/configuration**:  
  `nss_glue_userdb_flags()` sets `USERDB_EXCLUDE_NSS` and optionally `USERDB_EXCLUDE_DYNAMIC_USER` via `SYSTEMD_NSS_DYNAMIC_BYPASS`.  
  Packers: `nss_pack_user_record`, `nss_pack_user_record_shadow`, `nss_pack_group_record`, `nss_pack_group_record_shadow`.  
  Lookup helpers: `userdb_getpw*`, `userdb_getspnam`, `userdb_getgr*`, `userdb_getsgnam`.
- **Dependencies**: userdb/groupdb/membershipdb APIs, `strv` utilities, time conversion constants (`USEC_PER_DAY`), recursion guard API for controlled recursive NSS fallback.
- **Integration role**: ABI translation layer between systemd account database model and libc NSS struct layout/status semantics.
- **Risks**:  
  Manual buffer layout (pointer arrays + strings) depends on alignment assumptions and precise size accounting.  
  Recursive fallback into NSS when extending traditional groups is subtle; wrong guard use could recurse indefinitely.  
  Shadow field mapping semantics (e.g., `0` mapped to `1`, `UINT64_MAX` to `-1`) are policy-sensitive.
- **Study notes**: Compare non-shadow vs shadow packing strategies; shadow packers deep-copy admin/member vectors and include pointer-table sizing helpers (`nss_count_strv`, `nss_deep_copy_strv`).

### FILE: `sources/base-system/systemd/src/nss-systemd/userdb-glue.h`
- **Purpose**: Public internal header for glue-layer APIs shared with `nss-systemd.c`.
- **Important symbols/configuration**: Declarations for flag helper, packing helpers, and lookup wrappers returning `enum nss_status`.
- **Dependencies**: NSS/passwd/group types (`<nss.h>`, `<pwd.h>`, `<grp.h>`), `userdb.h`, forward declarations from `shared-forward.h`.
- **Integration role**: Defines the interface boundary between NSS entrypoint layer and userdb translation/lookup layer.
- **Risks**: Signature drift between header and implementation can break module builds or subtle ABI behavior.
- **Study notes**: Useful as map of supported lookup paths; cross-check each declaration against `.sym` to distinguish internal helpers vs exported NSS entrypoints.


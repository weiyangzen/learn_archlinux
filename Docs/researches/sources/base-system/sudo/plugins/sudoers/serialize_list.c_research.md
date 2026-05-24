# Research: sources/base-system/sudo/plugins/sudoers/serialize_list.c

Source group: `group-008325-18c8389f7058`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/plugins/sudoers/match.c`
- **Purpose:** Core policy match engine for sudoers entities: user, host, runas user/group, command, netgroup, and alias expansion; returns `ALLOW`, `DENY`, or `UNSPEC`.
- **Important symbols/config:** `user_matches`, `runaslist_matches`, `host_matches`, `cmnd_matches`, `cmnd_matches_all`, `usergr_matches`, `netgr_matches`; uses `SPECIFIED()` semantics from `parse.h`; honors defaults like `def_netgroup_tuple`, `def_case_insensitive_user/group`, `def_group_plugin`, `def_use_netgroups`, `def_preserve_groups`.
- **Dependencies:** Alias subsystem (`alias_get/put`), NSS hooks (`nss->innetgr`), pw/gr helpers (`user_in_group`, `sudo_get_gidlist`), command matcher (`command_matches`), network matcher (`addr_matches`), libc `fnmatch`, `strcasecmp`, `innetgr`.
- **Integration role:** Central decision glue used during sudoers lookup; combines parse-tree members and runtime context (`ctx`) into allow/deny outcomes and runas group fallback checks.
- **Risks:** Recursive alias resolution depth/cycle handling depends on alias layer; mutable policy defaults heavily alter behavior; netgroup/domain handling is platform-dependent; subtle precedence from reverse list traversal (`TAILQ_FOREACH_REVERSE`) can surprise maintainers.
- **Study notes:** Track reverse-order rule resolution, negation inversion logic, and the `MYSELF` special runas case; verify how `UNSPEC` propagates into higher-level policy resolution.

### `sources/base-system/sudo/plugins/sudoers/match_addr.c`
- **Purpose:** Matches sudoers host network entries against local interfaces (IPv4/IPv6), including CIDR or explicit netmask forms.
- **Important symbols/config:** `addr_matches`, `addr_matches_if`, `addr_matches_if_netmask`; parses with `inet_pton`; supports prefix lengths (`1..32`, `1..128`) and dotted IPv4 masks.
- **Dependencies:** `get_interfaces()` from `interfaces.h`, `sudo_strtonum`, interface cache data structures, socket address families.
- **Integration role:** Called from host matching path (`NTWKADDR` in `match.c`) to evaluate network-based host specs.
- **Risks:** `addr_matches(char *n)` mutates the input temporarily at `'/'`; callers must pass writable memory. Netmask parsing/bit logic is security-sensitive. Behavior depends on interface snapshot quality.
- **Study notes:** Confirm all callers pass mutable strings; review IPv6 prefix-byte mask math and ensure interface list lifecycle is understood.

### `sources/base-system/sudo/plugins/sudoers/match_command.c`
- **Purpose:** Command path/args matching engine for sudoers command specs, including exact path, directory specs, glob/fnmatch/regex, pseudo-commands, digests, and optional `fexecve` fd handling.
- **Important symbols/config:** `command_matches` dispatcher; helpers `command_matches_normal/glob/fnmatch/regex/dir/all`; `command_args_match`; `open_cmnd`; `set_cmnd_fd`; compile-time `SUDOERS_NAME_MATCH`; defaults `def_fast_glob`, `def_fdexec`, `def_runchroot`.
- **Dependencies:** `digest_matches`, `canon_path`, `set_cmnd_path`, `has_meta`, `sudo_contains_dot_dot`, libc `glob/fnmatch/regex`, filesystem metadata (`stat/fstat`).
- **Integration role:** Core authorization check for command execution; also prepares execution metadata (`ctx->runas.cmnd`, `ctx->runas.execfd`) consumed later by policy output.
- **Risks:** Complex branching across chroot + canonicalization + inode checks; TOCTOU windows reduced but not eliminated; script/fexecve special-case `/dev/fd` dependency; many fail-closed paths require careful regression testing.
- **Study notes:** Read `command_matches` top-level flow first, then per-mode matcher; pay attention to restoration of temporary `ctx->user.cmnd` state when rule-specific `runchroot` is used.

### `sources/base-system/sudo/plugins/sudoers/match_digest.c`
- **Purpose:** Verifies file digest(s) attached to command specs.
- **Important symbols/config:** `digest_matches`; supports multiple digest entries, hex and base64 decoding, and digest type switching optimization.
- **Dependencies:** `sudo_filedigest`, `digest_type_to_name`, `sudo_hexchar`, `sudo_base64_decode`, file I/O (`open`, `lseek`).
- **Integration role:** Used by command matchers to enforce integrity constraints before allowing command execution.
- **Risks:** Path rewriting for chroot has TODO around symlink/`..`; digest length/format errors are fatal to match; relies on fd rewind succeeding between digest attempts.
- **Study notes:** Follow memory ownership (`file_digest`, `sudoers_digest`, optional opened `fd2`) and check mismatch logging paths.

### `sources/base-system/sudo/plugins/sudoers/mkdefaults`
- **Purpose:** AWK-based code generator for defaults metadata tables and macros (`def_data.[ch]`) from declarative input.
- **Important symbols/config:** Maps types (`T_INT`, `T_TUPLE`, etc.) to union fields; emits `I_*` index macros and `def_*` accessors; builds tuple enums.
- **Dependencies:** POSIX shell + awk; input format (`def_data.in` style multi-line records).
- **Integration role:** Build-time generation step backing runtime defaults handling.
- **Risks:** Input format is strict and stateful; malformed records can silently produce wrong generated C if not validated in CI; tuple value handling depends on token splitting rules.
- **Study notes:** Keep generated files out of manual edits; when adding defaults, verify both emitted header macros and C table fields.

### `sources/base-system/sudo/plugins/sudoers/parse.h`
- **Purpose:** Central parser/match data model and public internal API for sudoers plugin.
- **Important symbols/config:** Security-critical constants `ALLOW`, `DENY`, `UNSPEC`, `SPECIFIED`; tag macros (`TAGS_*`); core structs (`member`, `cmndspec`, `userspec`, `alias`, `sudoers_parse_tree`, `cmnd_info`); function prototypes for parse/match/display subsystems.
- **Dependencies:** `sudo_queue.h`, system stat types, grammar token types (`gram.h`), many cross-module APIs.
- **Integration role:** Contract layer shared across parser, matcher, policy, formatter, LDAP conversion, and cache helpers.
- **Risks:** Macro semantics are subtle (`SPECIFIED` must be exact compare); many structs are shared mutably across modules, so lifetime/refcount mistakes can cascade.
- **Study notes:** Treat as authoritative map of subsystem boundaries; understand queue topology and ownership conventions before modifying related code.

### `sources/base-system/sudo/plugins/sudoers/parse_ldif.c`
- **Purpose:** Parses LDAP LDIF sudoRole entries and converts them into native sudoers parse-tree structures.
- **Important symbols/config:** `sudoers_parse_ldif`; helper model `struct sudo_role`; `ldif_parse_attribute` (incl. base64 decoding); conversion pipeline `ldif_to_sudoers`/`role_to_sudoers`; list caching via RB trees for reuse detection.
- **Dependencies:** LDAP helpers (`sudo_ldap_*`), red-black tree cache, string list utilities, parser allocation/free APIs.
- **Integration role:** Alternate policy source ingestion path (LDAP/LDIF) feeding the same in-memory structures as file parsing.
- **Risks:** Large allocation surface with fatal-on-OOM behavior; folded-line and DN/base filtering logic is easy to break; role merge/reuse optimization depends on pointer-identity caching correctness.
- **Study notes:** Trace lifecycle: read LDIF entry -> `sudo_role` -> cache/reuse decisions -> `userspec/privilege/cmndspec` insertion.

### `sources/base-system/sudo/plugins/sudoers/parser_warnx.c`
- **Purpose:** Unified parser warning emitter with optional strict hook callback and localized user-visible output.
- **Important symbols/config:** `parser_vwarnx`, `parser_warnx`; strict mode invokes `sudoers_error_hook`; `quiet` suppresses printing.
- **Dependencies:** localization helpers (`sudoers_setlocale`, `_()`), frontend output callback `sudo_printf`, varargs handling.
- **Integration role:** Shared warning path for parser-related diagnostics and policy strictness control.
- **Risks:** Hook return value can alter caller behavior; formatting allocation via `vasprintf` can fail.
- **Study notes:** Distinguish control-path effect (`ret`) vs display-path effect (`quiet`).

### `sources/base-system/sudo/plugins/sudoers/policy.c`
- **Purpose:** Main sudoers policy plugin entrypoint implementation for sudo front-end API: open/close/check/list/validate/invalidate/session/version plus serialization of execution result metadata.
- **Important symbols/config:** `sudoers_policy_deserialize_info`, `sudoers_policy_store_result`, plugin callbacks (`sudoers_policy_open/check/...`), mode flag validation macros, global `command_info`.
- **Dependencies:** Core sudoers init/check/list/validate flows, auth/session APIs, timestamp, interface parsing, defaults system, UUID/time helpers, hook registration APIs.
- **Integration role:** Bridge between front-end protocol (`settings`, `user_info`, plugin args) and internal sudoers context/policy decisions; emits final `command_info` contract for command execution plugin.
- **Risks:** Very high complexity and broad state mutation; incorrect parsing of front-end key/value fields can cause policy bypass/denial; fixed allocation count (`calloc(74, ...)`) for `command_info` relies on assumptions; error-path cleanup must stay consistent.
- **Study notes:** Read in phases: deserialize input, mode checks, policy evaluation callouts, result serialization. Map which defaults become `command_info` keys.

### `sources/base-system/sudo/plugins/sudoers/prompt.c`
- **Purpose:** Expands `%` escapes in authentication prompt templates.
- **Important symbols/config:** `expand_prompt`; supports `%h`, `%H`, `%p`, `%u`, `%U`, `%%`.
- **Dependencies:** `sudoers_context` host/user/runas fields; libc string copy helpers.
- **Integration role:** Authentication UX helper used before password prompts.
- **Risks:** Relies on accurate precomputed length; overflow path should be unreachable but treated as internal error.
- **Study notes:** Straightforward two-pass design: size computation then substitution.

### `sources/base-system/sudo/plugins/sudoers/pwutil.c`
- **Purpose:** Caching and lookup orchestration for passwd/group/group-list/gid-list data with refcounting and optional backend overrides.
- **Important symbols/config:** cache trees (`pwcache_*`, `grcache_*`, `gidlist_cache`, `grlist_cache`), `sudo_getpwnam/getpwuid/getgrnam/getgrgid`, `sudo_get_gidlist`, `user_in_group`, `sudo_pwutil_set_backend`, max groups controls.
- **Dependencies:** red-black tree implementation, backend constructors from `pwutil_impl.c`, AIX auth registry hooks, defaults (`def_match_group_by_gid`, case sensitivity flags).
- **Integration role:** Shared identity/group resolution substrate for matching, runas resolution, and policy decisions.
- **Risks:** Global mutable caches and refcounts are correctness-critical; negative caching behavior can mask transient directory changes; source-type distinction (`ENTRY_TYPE_FRONTEND` vs queried) affects security posture.
- **Study notes:** Track ownership via addref/delref; understand why queried group DB results are preferred in sensitive paths.

### `sources/base-system/sudo/plugins/sudoers/pwutil.h`
- **Purpose:** Internal types/macros/prototypes for pwutil cache item layout and backend constructor interfaces.
- **Important symbols/config:** `struct cache_item` unions for key/data; container structs for alignment (`cache_item_pw/gr/...`); `ptr_to_item` offset macro.
- **Dependencies:** passwd/group/gid/group list types; `offsetof`.
- **Integration role:** ABI contract between `pwutil.c` cache manager and `pwutil_impl.c` constructors.
- **Risks:** `ptr_to_item` depends on exact struct embedding conventions; misuse causes invalid pointer arithmetic.
- **Study notes:** Useful as reference when auditing refcount/free correctness.

### `sources/base-system/sudo/plugins/sudoers/pwutil_impl.c`
- **Purpose:** Default backend implementations that build cached passwd/group/gidlist/grlist items and shell validation.
- **Important symbols/config:** `make_pwitem`, `make_gritem`, `make_gidlist_item`, `make_grlist_item`, `valid_shell`; prefix/wrap macros support alternate symbol prefixes for tools/tests.
- **Dependencies:** libc NSS lookups (`getpwnam`, `getgrgid`, etc.), `getgrouplist2`, `/etc/shells` iterators, pwutil max-groups setting.
- **Integration role:** Data-construction engine used by `pwutil.c` (and replaceable via backend override).
- **Risks:** Manual packed-allocation logic is error-prone; group list sizing/retry loop complexity; frontend-provided gid strings conversion path must remain strict.
- **Study notes:** Audit memory layout macros (`FIELD_SIZE/COPY`) and the queried-vs-frontend gid source switch.

### `sources/base-system/sudo/plugins/sudoers/rationalize.c`
- **Purpose:** In-place path normalization removing repeated `/` and `/.` segments.
- **Important symbols/config:** `rationalize_path`.
- **Dependencies:** basic string ops (`strlen`, `memmove`).
- **Integration role:** Utility used by path-handling code to simplify comparable paths.
- **Risks:** Does not resolve `..`, symlinks, or absolute-vs-relative semantics; callers must not treat it as full canonicalization.
- **Study notes:** Safe for syntactic cleanup only.

### `sources/base-system/sudo/plugins/sudoers/redblack.c`
- **Purpose:** Generic red-black tree implementation used for alias tables and multiple caches.
- **Important symbols/config:** `rbcreate`, `rbinsert`, `rbfind`, `rbdelete`, `rbapply_node`, `rbdestroy`; sentinel `nil` and fake root approach.
- **Dependencies:** comparator callback supplied by caller; manual node allocation/free.
- **Integration role:** Foundational container used across parser and NSS cache layers.
- **Risks:** Core data-structure correctness is security-relevant indirectly (cache integrity, alias resolution); no locking for concurrent access; pointer-heavy code sensitive to misuse.
- **Study notes:** Understand sentinel-root design; helpful when debugging alias/cache anomalies.

### `sources/base-system/sudo/plugins/sudoers/redblack.h`
- **Purpose:** Public interface/types for local red-black tree utility.
- **Important symbols/config:** `struct rbnode`, `struct rbtree`, traversal enums, helper macros (`rbfirst`, `rbnil`, `rbapply`).
- **Dependencies:** none beyond consumers providing compare/destroy callbacks.
- **Integration role:** Shared header for all modules using RB trees.
- **Risks:** Macro use can obscure root/sentinel behavior if misunderstood.
- **Study notes:** Pair with `redblack.c` to understand invariants and traversal semantics.

### `sources/base-system/sudo/plugins/sudoers/resolve_cmnd.c`
- **Purpose:** Resolve command path with permission-context fallback: try runas context first, then invoking user.
- **Important symbols/config:** `resolve_cmnd`; return codes `FOUND/NOT_FOUND/NOT_FOUND_DOT/NOT_FOUND_ERROR`.
- **Dependencies:** `set_perms`, `restore_perms`, `find_path`, context fields (`ctx->user.cmnd_stat`), `def_ignore_dot`.
- **Integration role:** Utility in command preparation path before final command match/authorization.
- **Risks:** Permission switching must always restore correctly; fallback behavior can be subtle in chroot/path edge cases.
- **Study notes:** Small but security-sensitive wrapper around privilege context transitions.

### `sources/base-system/sudo/plugins/sudoers/serialize_list.c`
- **Purpose:** Serializes list-members to `key=value1,value2...` format with escaping for `\` and `,`.
- **Important symbols/config:** `serialize_list`.
- **Dependencies:** `struct list_members`/`list_member`, memory allocation, `strlcpy`.
- **Integration role:** Used by policy result construction (e.g., prompt regex/log server lists) when passing structured data to front-end via `command_info`.
- **Risks:** Buffer sizing must stay exact; malformed escaping would corrupt downstream parsing.
- **Study notes:** Two-pass size-then-write implementation is clean; check consumers’ unescape logic when changing format.


# Research: sources/base-system/glibc/nis/nis_print_group_entry.c

Source group: `group-002475-076794c8c880`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/nis/Depend`
- **Purpose:** Declares build-time dependency on `nss`.
- **Important symbols/config:** Single token `nss`.
- **Integration role:** Ensures NIS/libnsl pieces are built with NSS prerequisites present.
- **Risks/study notes:** Very minimal file; dependency drift must be tracked in parent build logic.

### `sources/base-system/glibc/nis/Makefile`
- **Purpose:** Build/install rules for glibc `nis` subdir and `libnsl`.
- **Important symbols/config:** `have-GLIBC_2.28` gate, `extra-libs=libnsl`, `libnsl-routines` list, `install-lib-ldscripts=libnsl.so`, `libnsl-inhibit-o` (shared-only build), `libnsl-libc` link against special `libc.so`.
- **Dependencies:** Includes `../Makeconfig` and `../Rules`; relies on glibc multi-pass build (`others` pass).
- **Integration role:** Defines ABI-producing objects and ensures deprecated RPC interfaces link against compatible libc.
- **Risks/study notes:** Conditional build means behavior differs by symbol-version configuration; linker-script handling avoids installing real `libnsl.so` symlink unexpectedly.

### `sources/base-system/glibc/nis/Versions`
- **Purpose:** Symbol version map for `libnsl`.
- **Important symbols/config:** Public sets `GLIBC_2.0`, `GLIBC_2.1`, `GLIBC_2.2`; internal `GLIBC_PRIVATE`.
- **Dependencies:** Tied to functions implemented across NIS/NIS+/YP sources.
- **Integration role:** Maintains ABI compatibility and controls symbol visibility/versioning.
- **Risks/study notes:** Moving symbols between versions is ABI-breaking; private symbols (`__do_niscall3`, etc.) are internal contracts only.

### `sources/base-system/glibc/nis/libnsl.h`
- **Purpose:** Internal header for key hidden NIS call-path helpers.
- **Important symbols/config:** `__prepare_niscall`, `__create_ib_request`, `__follow_path`; all marked `libnsl_hidden_proto`.
- **Dependencies:** `rpcsvc/nis.h` types (`directory_obj`, `dir_binding`, `ib_request`).
- **Integration role:** Connects lookup/list logic with transport/binding internals.
- **Risks/study notes:** These are not stable public APIs; misuse outside internal call flow can corrupt RPC state assumptions.

### `sources/base-system/glibc/nis/nis_add.c`
- **Purpose:** Implements `nis_add`.
- **Important symbols/config:** Fills default object fields (`zo_name`, `zo_owner`, `zo_group`, `zo_domain`), clones object, sends `NIS_ADD` via `__do_niscall(..., MASTER_ONLY)`.
- **Dependencies:** `nis_xdr.h`, `nis_intern.h`, `nis_clone_object`, `nis_destroy_object`.
- **Integration role:** Core create-object operation in NIS+ namespace.
- **Risks/study notes:** Uses VLAs sized from input name; caller must free returned `nis_result`.

### `sources/base-system/glibc/nis/nis_addmember.c`
- **Purpose:** Adds a member string to a NIS group object.
- **Important symbols/config:** Resolves `<leaf>.groups_dir.<domain>`, validates object type, `realloc`/`strdup` member list, updates with `nis_modify`.
- **Dependencies:** `nis_lookup`, `nis_modify`, group object layout in `rpcsvc/nis.h`.
- **Integration role:** High-level group membership mutation helper.
- **Risks/study notes:** Recursive/group semantics not validated here; VLA and string assembly rely on size assumptions guarded partly by `assert`.

### `sources/base-system/glibc/nis/nis_call.c`
- **Purpose:** Transport/binding core for NIS+ RPC calls, server selection, retries, and directory discovery cache.
- **Important symbols/config:** `__nisbind_create/connect/next/destroy`, `__do_niscall{,2,3}`, `__prepare_niscall`, `__nisfind_server`; timeouts; `HARD_LOOKUP`, `MASTER_ONLY`, `USE_DGRAM`, `NO_CACHE`.
- **Dependencies:** SunRPC client/auth, portmapper lookup (`__pmap_getnisport`), XDR decode of `fd_result`, cold-start file readers.
- **Integration role:** Central execution path used by almost all NIS/NIS+ operations.
- **Risks/study notes:** Complex retry/failover logic; static caches with locks and TTL/mtime invalidation; auth key cache reset by PID/EUID; subtle control-flow (`goto again/next_server`).

### `sources/base-system/glibc/nis/nis_callback.c`
- **Purpose:** Implements NIS callback server/client machinery for streamed list results.
- **Important symbols/config:** RPC dispatcher `cb_prog_1`, global `static nis_cb *data`, `__nis_create_callback`, `__nis_do_callback`, `__nis_destroy_callback`.
- **Dependencies:** SunRPC svc APIs, polling, callback protocol (`rpcsvc/nis_callback.h`), syslog.
- **Integration role:** Enables `nis_list` callback mode (`NIS_CBRESULTS`).
- **Risks/study notes:** Explicitly not thread-safe globally (single `data`); protected by one lock but only serializes, not per-thread state isolation.

### `sources/base-system/glibc/nis/nis_checkpoint.c`
- **Purpose:** Implements `nis_checkpoint` over directory servers.
- **Important symbols/config:** Looks up directory object, iterates servers, sends `NIS_CHECKPOINT` via `__do_niscall2`, aggregates ticks.
- **Dependencies:** `nis_lookup`, `_xdr_cp_result`.
- **Integration role:** Administrative consistency/checkpoint operation.
- **Risks/study notes:** Partial failures collapse into status updates; typo comment indicates legacy code path maturity concerns.

### `sources/base-system/glibc/nis/nis_clone_dir.c`
- **Purpose:** Deep-copy `directory_obj` via XDR encode/decode.
- **Important symbols/config:** `xdr_sizeof`, `_xdr_directory_obj`, optional destination reuse.
- **Dependencies:** RPC XDR runtime.
- **Integration role:** Safe duplication of nested dynamic structs.
- **Risks/study notes:** Double-pass XDR clone is robust but alloc-heavy.

### `sources/base-system/glibc/nis/nis_clone_obj.c`
- **Purpose:** Deep-copy `nis_object` via XDR.
- **Important symbols/config:** `_xdr_nis_object`, dest-or-new allocation.
- **Dependencies:** RPC XDR.
- **Integration role:** Used before mutation/transport to avoid aliasing caller memory.
- **Risks/study notes:** Error cleanup path is dense; correctness depends on matching XDR free semantics.

### `sources/base-system/glibc/nis/nis_clone_res.c`
- **Purpose:** Deep-copy `nis_result` via XDR.
- **Important symbols/config:** `_xdr_nis_result` encode/decode.
- **Dependencies:** RPC XDR.
- **Integration role:** Useful when callers need independent result ownership.
- **Risks/study notes:** Potentially expensive for large object lists.

### `sources/base-system/glibc/nis/nis_creategroup.c`
- **Purpose:** Create NIS group object under `.groups_dir`.
- **Important symbols/config:** Defaults from `__nis_default_owner/group/access`, TTL 1h, object type `NIS_GROUP_OBJ`, created via `nis_add`.
- **Dependencies:** local name parsing helpers, defaults module.
- **Integration role:** Group lifecycle helper API.
- **Risks/study notes:** Name/domain synthesis must succeed; returns `NIS_BADNAME`/`NIS_NOMEMORY` quickly on parsing/allocation issues.

### `sources/base-system/glibc/nis/nis_defaults.c`
- **Purpose:** Parses `NIS_DEFAULTS`/override strings for owner/group/ttl/access defaults.
- **Important symbols/config:** `__nis_default_owner`, `__nis_default_group`, `__nis_default_ttl`, `__nis_default_access`; grammar like `owner=...:group=...:ttl=...:access=...`.
- **Dependencies:** env vars, NIS access bit macros.
- **Integration role:** Central policy defaults for object creation/modification APIs.
- **Risks/study notes:** Parser is permissive/legacy; malformed access strings return `~0U`, which callers must interpret carefully.

### `sources/base-system/glibc/nis/nis_destroygroup.c`
- **Purpose:** Removes group object from `.groups_dir`.
- **Important symbols/config:** Builds group FQN and calls `nis_remove`.
- **Dependencies:** name/domain helpers, remove API.
- **Integration role:** Group deletion helper.
- **Risks/study notes:** No pre-validation of object type before remove request.

### `sources/base-system/glibc/nis/nis_domain_of.c`
- **Purpose:** Domain extraction helpers.
- **Important symbols/config:** `nis_domain_of` (static buffer wrapper), `__nis_domain_of` (pointer into input string).
- **Dependencies:** `strchr`.
- **Integration role:** Widely used in name-routing and object defaults.
- **Risks/study notes:** `nis_domain_of` static buffer is not thread-safe/reentrant.

### `sources/base-system/glibc/nis/nis_domain_of_r.c`
- **Purpose:** Reentrant domain extraction into caller buffer.
- **Important symbols/config:** `nis_domain_of_r`, ERANGE setting behavior, special handling for trailing dot root `"."`.
- **Dependencies:** errno/string.
- **Integration role:** Preferred safe helper used throughout mutation/group code.
- **Risks/study notes:** Caller must provide buffer and size discipline.

### `sources/base-system/glibc/nis/nis_error.c`
- **Purpose:** Maps `nis_error` values to localized strings and reporting utilities.
- **Important symbols/config:** `nis_sperrno`, `nis_perror`, `nis_lerror`, `nis_sperror{,_r}`; message table generated from `nis_error.h`.
- **Dependencies:** gettext, syslog, stdio.
- **Integration role:** Uniform diagnostics surface for libnsl NIS APIs.
- **Risks/study notes:** `nis_sperror` uses static buffer (non-thread-safe); `_r` variant is safer.

### `sources/base-system/glibc/nis/nis_error.h`
- **Purpose:** String catalog entries for NIS error statuses.
- **Important symbols/config:** `S(N_("..."))` macro rows in ordinal order.
- **Dependencies:** Included multiple times with different `S` definitions.
- **Integration role:** Single source for status text and index generation.
- **Risks/study notes:** Entry order must match `nis_error` enum numeric ordering.

### `sources/base-system/glibc/nis/nis_file.c`
- **Purpose:** Read/write NIS objects and cold-start directory via XDR files.
- **Important symbols/config:** Generic helpers `read_nis_obj`/`write_nis_obj`; public `readColdStartFile`, `writeColdStartFile`, `nis_read_obj`, `nis_write_obj`.
- **Dependencies:** stdio, `_xdr_*` serializers.
- **Integration role:** Bridges persistent file state (`/var/nis/NIS_COLD_START`) with runtime directory discovery.
- **Risks/study notes:** I/O errors return NULL/FALSE silently; path is fixed for cold-start file.

### `sources/base-system/glibc/nis/nis_findserv.c`
- **Purpose:** Finds fastest reachable NIS server endpoint.
- **Important symbols/config:** `__pmap_getnisport`, `__nis_findfastest_with_timeout`, retry policy from `__NIS_PING_*`.
- **Dependencies:** UDP RPC internals (`cu_data`), nonblocking socket/ioctl, NULLPROC ping fanout.
- **Integration role:** Initial server selection in `__nisbind_create`.
- **Risks/study notes:** Relies on internal `clnt_udp` layout (`cu_data`) and XID tricks; sensitive to RPC implementation changes.

### `sources/base-system/glibc/nis/nis_free.c`
- **Purpose:** Central free/destroy helpers for XDR-managed NIS structs.
- **Important symbols/config:** `__free_fdresult`, `nis_free_request`, `nis_free_directory`, `nis_free_object`, `nis_freeresult`.
- **Dependencies:** `_xdr_*` free paths via `xdr_free`.
- **Integration role:** Required memory hygiene boundary across all NIS APIs.
- **Risks/study notes:** Must match allocation/XDR ownership model; safe on NULL.

### `sources/base-system/glibc/nis/nis_getservlist.c`
- **Purpose:** Returns deep-copied server list from directory object; frees it.
- **Important symbols/config:** `nis_getservlist`, `nis_freeservlist`.
- **Dependencies:** `nis_lookup`, object type fields, xdr_free for `nis_server`.
- **Integration role:** Exposes server endpoints for callers/tools.
- **Risks/study notes:** Manual deep-copy cleanup is complex; multiple allocation-failure branches.

### `sources/base-system/glibc/nis/nis_hash.c`
- **Purpose:** ABI compatibility shim for `__nis_hash`.
- **Important symbols/config:** Under `SHLIB_COMPAT(libnsl, GLIBC_2_1, GLIBC_2_27)`, forwards to `__nss_hash`.
- **Dependencies:** NSS hash API.
- **Integration role:** Preserves old symbol while implementation moved.
- **Risks/study notes:** Only built for specific compatibility window.

### `sources/base-system/glibc/nis/nis_intern.h`
- **Purpose:** Internal declarations and tunables for NIS subsystem.
- **Important symbols/config:** Ping retry macros, `nis_cb` struct, prototypes for call/bind/callback helpers.
- **Dependencies:** RPC/NIS types, visibility macros.
- **Integration role:** Shared private contract across NIS source files.
- **Risks/study notes:** Macro overrides can alter retry behavior globally at compile time.

### `sources/base-system/glibc/nis/nis_ismember.c`
- **Purpose:** Checks membership of principal in NIS group with include/exclude and recursive rules.
- **Important symbols/config:** `internal_ismember` returns tri-state (-1/0/1), handles explicit (`name`), recursive (`@group`), wildcard (`*domain`) and negative variants (`-...`).
- **Dependencies:** `nis_lookup`, `nis_domain_of_r`.
- **Integration role:** Authorization/group logic helper used by clients/tools.
- **Risks/study notes:** Recursive group references can recurse deeply; repeated lookups may be expensive.

### `sources/base-system/glibc/nis/nis_local_names.c`
- **Purpose:** Derives local NIS identity strings (group/domain/principal/host).
- **Important symbols/config:** `nis_local_group`, `nis_local_directory`, `nis_local_principal`, `nis_local_host`; env `NIS_GROUP`; lookup in `cred.org_dir`.
- **Dependencies:** hostname/domainname syscalls, `nis_list`.
- **Integration role:** Default identity source for object owner/group and auth requests.
- **Risks/study notes:** Uses static buffers (non-thread-safe mutation); fallback to `"nobody"` on lookup issues.

### `sources/base-system/glibc/nis/nis_lookup.c`
- **Purpose:** Implements `nis_lookup` with name expansion, link following, parent-domain fallback, and retry/failover.
- **Important symbols/config:** Flags `EXPAND_NAME`, `FOLLOW_LINKS`, `HARD_LOOKUP`, `MASTER_ONLY`; link-depth limit `NIS_MAXLINKS`.
- **Dependencies:** `__prepare_niscall`, `__nisbind_next/connect`, `nis_getnames`.
- **Integration role:** Fundamental read/query primitive for many higher-level operations.
- **Risks/study notes:** Complex control flow with in-place result reuse and `xdr_free`; careful ownership rules for `req.ns_name` when links are followed.

### `sources/base-system/glibc/nis/nis_mkdir.c`
- **Purpose:** Creates NIS directory on server(s).
- **Important symbols/config:** `nis_mkdir`; chooses `__do_niscall` (by dir name) or `__do_niscall2` (explicit server).
- **Dependencies:** XDR name/error serializers.
- **Integration role:** Admin directory lifecycle function.
- **Risks/study notes:** Behavior differs when `server==NULL` vs explicit server path.

### `sources/base-system/glibc/nis/nis_modify.c`
- **Purpose:** Implements object modification (`NIS_MODIFY`).
- **Important symbols/config:** Same default-field fill pattern as `nis_add`; sends `MASTER_ONLY`.
- **Dependencies:** clone/destroy object helpers, core call path.
- **Integration role:** Core write/update API for named objects.
- **Risks/study notes:** VLAs and object copy semantics mirror `nis_add`; caller must free returned result.

### `sources/base-system/glibc/nis/nis_ping.c`
- **Purpose:** Sends replication ping notifications to directory replicas.
- **Important symbols/config:** `nis_ping(dirname, utime, dirobj)`; pings servers from index 1 onward (skip master).
- **Dependencies:** `nis_lookup`, `__do_niscall2`, `_xdr_ping_args`.
- **Integration role:** Replication propagation support after updates.
- **Risks/study notes:** `abort()` if both `dirname` and `dirobj` NULL; ignores per-replica call failures.

### `sources/base-system/glibc/nis/nis_print.c`
- **Purpose:** Human-readable printers for NIS objects/results/ACLs.
- **Important symbols/config:** `nis_print_*` family, `nis_print_rights`, type/flag formatting and i18n text.
- **Dependencies:** libc stdio/time, gettext, NIS object model.
- **Integration role:** Diagnostics/debug/admin tooling surface.
- **Risks/study notes:** Output-oriented code, not machine-stable format; includes legacy wording and minor typo paths.

### `sources/base-system/glibc/nis/nis_print_group_entry.c`
- **Purpose:** Pretty-prints categorized group membership entries.
- **Important symbols/config:** Splits into explicit/implicit/recursive members and nonmembers; uses `nis_lookup` on group object.
- **Dependencies:** group object parsing and i18n.
- **Integration role:** Operator-facing inspection helper.
- **Risks/study notes:** Array sizing uses `NIS_RES_NUMOBJ(res)` (typically 1), which looks suspicious relative to member count; likely latent bounds bug. Also output typo `"%s=n"`.

### `sources/base-system/glibc/nis/nis_remove.c`
- **Purpose:** Removes object by name (optional object match) via `NIS_REMOVE`.
- **Important symbols/config:** Builds `ns_request`, optional cloned object, uses `MASTER_ONLY`.
- **Dependencies:** `__do_niscall`, `_xdr_ns_request`.
- **Integration role:** Core delete primitive.
- **Risks/study notes:** Optional object pointer controls strictness semantics server-side; returns result object with status.

### `sources/base-system/glibc/nis/nis_removemember.c`
- **Purpose:** Removes member string from NIS group and writes back object.
- **Important symbols/config:** Filters member array in place, frees removed strings, updates via `nis_modify`.
- **Dependencies:** `nis_lookup`, group object internals.
- **Integration role:** Group membership maintenance counterpart to `nis_addmember`.
- **Risks/study notes:** In-place compaction assumes XDR free path tolerates old allocation size (comment explains); only exact string match removal.

### `sources/base-system/glibc/nis/nis_rmdir.c`
- **Purpose:** Removes directory from explicit server.
- **Important symbols/config:** `nis_rmdir`; refuses `server==NULL` with `NIS_SYSTEMERROR`.
- **Dependencies:** `__do_niscall2`.
- **Integration role:** Admin operation for directory teardown.
- **Risks/study notes:** No auto-discovery path unlike `nis_mkdir`.

### `sources/base-system/glibc/nis/nis_server.c`
- **Purpose:** Server state/stats RPC tag query helpers.
- **Important symbols/config:** `nis_servstate`, `nis_stats`, `nis_freetags`.
- **Dependencies:** `_xdr_nis_taglist`, `__do_niscall2`.
- **Integration role:** Operational introspection APIs for NIS servers.
- **Risks/study notes:** Caller owns returned tags and must free via `nis_freetags`.

### `sources/base-system/glibc/nis/nis_subr.c`
- **Purpose:** Misc name helpers and utilities (`leaf`, `name_of`, search-path expansion, directory compare).
- **Important symbols/config:** `nis_leaf_of{,_r}`, `nis_name_of{,_r}`, `nis_getnames`, `nis_freenames`, `nis_dir_cmp`, `nis_destroy_object`.
- **Dependencies:** env `NIS_PATH`, local directory helper.
- **Integration role:** Shared normalization/routing layer used by lookup/list/group ops.
- **Risks/study notes:** `nis_getnames` has complex allocation and path expansion semantics; several static-buffer wrappers are non-reentrant.

### `sources/base-system/glibc/nis/nis_table.c`
- **Purpose:** Implements table/entry operations (`nis_list`, `nis_add_entry`, `nis_modify_entry`, etc.) and search-request construction.
- **Important symbols/config:** `__create_ib_request`, `__follow_path`, handling of `FOLLOW_PATH`, `FOLLOW_LINKS`, `ALL_RESULTS`, callbacks, cookies.
- **Dependencies:** core bind/call helpers, callback subsystem, XDR request/result.
- **Integration role:** Major high-level API for querying/updating NIS tables and entries.
- **Risks/study notes:** Most complex state machine in module (links + path walking + callback + accumulation); ownership of `ibreq` members and result merging is subtle.

### `sources/base-system/glibc/nis/nis_util.c`
- **Purpose:** Implements `__nis_finddirectory` RPC helper and includes hash compatibility code.
- **Important symbols/config:** `__nis_finddirectory` sends `NIS_FINDDIRECTORY` with `NO_AUTHINFO|USE_DGRAM`.
- **Dependencies:** `nis_local_host`, `__do_niscall2`, XDR fd args/result; includes `nis_hash.c`.
- **Integration role:** Directory discovery primitive used by recursive search logic.
- **Risks/study notes:** UDP/no-auth tradeoff favors speed but can be less reliable/secure depending on environment.

### `sources/base-system/glibc/nis/nis_verifygroup.c`
- **Purpose:** Verifies group object existence/status.
- **Important symbols/config:** Builds `.groups_dir` path and calls `nis_lookup`.
- **Dependencies:** name helpers + lookup.
- **Integration role:** Lightweight precheck helper for group APIs.
- **Risks/study notes:** Only returns lookup status; does not enforce object type beyond server behavior.

### `sources/base-system/glibc/nis/nis_xdr.c`
- **Purpose:** XDR serializers/deserializers for NIS/NIS+ wire and storage structures.
- **Important symbols/config:** `_xdr_nis_object`, `_xdr_nis_result`, `_xdr_ib_request`, `_xdr_fd_result`, many static component encoders; public callback-related `xdr_obj_p`, `xdr_cback_data`.
- **Dependencies:** SunRPC XDR, `rpcsvc/nis*.h`.
- **Integration role:** Serialization backbone for all RPC calls and clone/free flows.
- **Risks/study notes:** Any mismatch with protocol structs breaks interoperability; many nested allocations amplify malformed-input risk if not bounded (some fields use `~0` max).

### `sources/base-system/glibc/nis/nis_xdr.h`
- **Purpose:** Internal declarations for `_xdr_*` routines.
- **Important symbols/config:** Attribute-hidden prototypes; hidden-proto for `_xdr_ib_request` and `_xdr_nis_result`.
- **Dependencies:** `features.h`, RPC type declarations.
- **Integration role:** Compile-time contract for serializers used across files.
- **Risks/study notes:** Visibility annotations are part of ABI hygiene.

### `sources/base-system/glibc/nis/yp_xdr.c`
- **Purpose:** XDR routines for classic NIS/YP protocol types.
- **Important symbols/config:** `XDRMAXNAME`, `XDRMAXRECORD` safety bounds; many `xdr_yp*` functions including streaming `xdr_ypall`.
- **Dependencies:** `rpcsvc/yp.h`, `rpcsvc/ypclnt.h`.
- **Integration role:** Required by `ypclnt.c` RPC marshalling and ABI exports (GLIBC_2.0/2.2).
- **Risks/study notes:** Explicit size caps mitigate DoS from oversized records while staying Linux-compatible.

### `sources/base-system/glibc/nis/ypclnt.c`
- **Purpose:** Full YP client implementation (bind/unbind, map ops, iteration, update, error strings).
- **Important symbols/config:** Binding cache `ypbindlist` with lock, `do_ypcall`, `yp_match/first/next/all/maplist`, `yp_update`, protocol-to-error translation.
- **Dependencies:** ypbind RPC, YP protocol XDR, auth (DES/unix), optional binding dir cache.
- **Integration role:** Public legacy NIS/YP API surface in `libnsl`.
- **Risks/study notes:** Large legacy code with multiple fallback paths; static globals and cached domain state; RPC/auth downgrade fallback can affect security posture.

### `sources/base-system/glibc/nis/ypupdate_xdr.c`
- **Purpose:** XDR serializers for YP update protocol payloads.
- **Important symbols/config:** `xdr_yp_buf`, `xdr_ypupdate_args`, `xdr_ypdelete_args`.
- **Dependencies:** `rpcsvc/ypupd.h`.
- **Integration role:** Supports `yp_update` request encoding/decoding.
- **Risks/study notes:** Uses unbounded max (`~0`) for `yp_buf`, so safety depends on surrounding transport/resource limits.


# Research: sources/base-system/glibc/nss/getaliasname_r.c

Source group: `group-002487-785b3de4aea6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/nss/Depend`
- **Purpose:** Declares subdir-level build dependencies.
- **Important symbols/config:** `dlfcn`, `resolv`.
- **Dependencies:** glibc build system uses this to order/link NSS pieces that need dynamic loading and resolver internals.
- **Integration role:** Ensures NSS code is built/linked with libdl/resolver facilities available.
- **Risks:** If stale/missing, NSS modules may build but fail at runtime due to unresolved lookup/loading paths.
- **Study notes:** Cross-check with `nss_module`, `nsswitch`, and host lookup paths.

### `sources/base-system/glibc/nss/Makefile`
- **Purpose:** Central build/test/install orchestration for NSS.
- **Important symbols/config:** `routines`, `databases`, `services` (`files`, `db`, `compat`), `tests*`, `build-static-nss`, generated DB wrappers, special LDFLAGS for NSS tests.
- **Dependencies:** `../Makeconfig`, `../Rules`, locale generation, optional `selinux`, optional `sunrpc`, thread library, shared/static build mode.
- **Integration role:** Wires template-based NSS frontends, module DSOs (`libnss_*`), test DSOs, and CLI tools (`getent`, `makedb`).
- **Risks:** Macro/config drift can silently drop databases/tests; shared vs static behavior differs; module-version symlink logic is easy to break.
- **Study notes:** Read with `databases.def`, `function.def`, and `Versions` to track API/build/export coherence.

### `sources/base-system/glibc/nss/Versions`
- **Purpose:** Symbol version script for libc and NSS DSOs.
- **Important symbols/config:** Public nodes (`GLIBC_2.0`…`GLIBC_2.27`), `GLIBC_PRIVATE` internals, private nodes for `libnss_files/db/compat`.
- **Dependencies:** Linker symbol versioning, compat wrappers in C sources.
- **Integration role:** Preserves ABI across decades while hiding internal NSS service entry points.
- **Risks:** Wrong version node assignment is ABI breakage; private symbol exposure can couple external code to unstable internals.
- **Study notes:** Map each exported/compat symbol back to `compat-lookup.c`, `getXX*_r` version blocks.

### `sources/base-system/glibc/nss/XXX-lookup.c`
- **Purpose:** Template implementing `__nss_<db>_lookup2`.
- **Important symbols/config:** `DATABASE_NAME`, `DB_LOOKUP_FCT`, `__nss_database_get`, `__nss_lookup`.
- **Dependencies:** `nsswitch.h`, generated DB enum IDs.
- **Integration role:** Common entry to resolve configured action list and function pointer for a DB.
- **Risks:** Action list null-state guarded by `assert`; runtime failures if DB table/config init fails.
- **Study notes:** Included by per-DB thin wrappers (`alias-lookup.c`, `ethers-lookup.c`, etc.).

### `sources/base-system/glibc/nss/alias-lookup.c`
- **Purpose:** Instantiates lookup template for aliases DB.
- **Important symbols/config:** `#define DATABASE_NAME aliases`.
- **Dependencies:** `XXX-lookup.c`.
- **Integration role:** Provides `__nss_aliases_lookup2`.
- **Risks:** Name mismatch with `databases.def`/`nss_database_*` would break lookup dispatch.
- **Study notes:** Simple generated-style shim.

### `sources/base-system/glibc/nss/aliases.h`
- **Purpose:** Public API/structs for mail aliases DB.
- **Important symbols/config:** `struct aliasent`; `setaliasent`, `endaliasent`, `getaliasent(_r)`, `getaliasbyname(_r)`.
- **Dependencies:** libc features/types.
- **Integration role:** Frontdoor ABI used by `getent aliases` and NSS backends.
- **Risks:** Buffer ownership/lifetime in non-`_r` API is static and not thread-safe by design.
- **Study notes:** Compare with implementation via `getXXent*`/`getXXbyYY*` templates.

### `sources/base-system/glibc/nss/bug-erange.c`
- **Purpose:** Regression test for `gethostbyname_r` buffer growth behavior.
- **Important symbols/config:** Retry loop on `ERANGE`, doubling buffer.
- **Dependencies:** DNS availability, `gethostbyname_r`.
- **Integration role:** Verifies documented dynamic-buffer usage pattern remains safe.
- **Risks:** Environment-dependent (may skip/fail when DNS unavailable).
- **Study notes:** Useful minimal reproducer for ERANGE semantics.

### `sources/base-system/glibc/nss/bug17079.c`
- **Purpose:** Regression test for small-buffer NSS heap overflow bug.
- **Important symbols/config:** exhaustive buffer/padding fuzzing around `getpwnam_r/getpwuid_r`; `__nss_configure_lookup("passwd","files")`.
- **Dependencies:** passwd DB consistency; support test framework.
- **Integration role:** Hardens parser/copy paths against overwrite beyond user buffer.
- **Risks:** Assumes at least one resolvable local account.
- **Study notes:** Good reference for negative-space memory safety testing.

### `sources/base-system/glibc/nss/compat-lookup.c`
- **Purpose:** Compatibility stubs for accidentally exported old `__nss_*` symbols.
- **Important symbols/config:** `SHLIB_COMPAT`, `compat_symbol`, stubs return `-1`/`ENOSYS`.
- **Dependencies:** `shlib-compat.h`, ABI version logic.
- **Integration role:** Maintains link compatibility without exposing usable internals.
- **Risks:** Must keep calling-convention quirks (notably historical i386 note).
- **Study notes:** ABI policy file, not functional NSS lookup logic.

### `sources/base-system/glibc/nss/databases.def`
- **Purpose:** Canonical sorted list of NSS database identifiers.
- **Important symbols/config:** `DEFINE_DATABASE(...)` entries (`aliases`, `hosts`, `passwd_compat`, etc.).
- **Dependencies:** code-generation/macros consuming this list.
- **Integration role:** Source of truth for DB enum/name tables.
- **Risks:** Sorting and name consistency are required; mismatch with Makefile `databases` breaks dispatch.
- **Study notes:** Update in lockstep with lookup wrappers and build lists.

### `sources/base-system/glibc/nss/db-Makefile`
- **Purpose:** Generates `/var/db/*.db` hash DBs from `/etc/*` flat files.
- **Important symbols/config:** AWK transforms + `makedb`; per-database key schemes (`.`/`=`/`:` prefixes), shadow perms handling.
- **Dependencies:** `/etc` inputs, `awk`, `makedb`, filesystem ownership/group tools.
- **Integration role:** Feeds `libnss_db` backend.
- **Risks:** Permission handling for shadow/gshadow is security-sensitive; malformed source lines impact DB correctness.
- **Study notes:** Key-encoding conventions matter for `_nss_db_*` lookup behavior.

### `sources/base-system/glibc/nss/digits_dots.c`
- **Purpose:** Fast-path literal IPv4/IPv6 host strings in host lookup flow.
- **Important symbols/config:** `__nss_hostname_digits_dots(_context)`, AF selection, v4-mapped-v6 handling.
- **Dependencies:** resolver context, inet parsers, hostent layout.
- **Integration role:** Avoids NSS backend queries for numeric addresses unless trailing dot forces hostname handling.
- **Risks:** Complex buffer-size dual mode (`buffer_size==NULL` vs realloc path); subtle numeric-string corner cases.
- **Study notes:** Called by host `getXXbyYY*` templates via `HANDLE_DIGITS_DOTS`.

### `sources/base-system/glibc/nss/ether_hton.c`
- **Purpose:** `ether_hostton` implementation via NSS ethers DB dispatch.
- **Important symbols/config:** `__nss_ethers_lookup2`, `__nss_next2`, backend `gethostton_r`.
- **Dependencies:** `netinet/ether.h`, NSS dispatch.
- **Integration role:** Name→MAC resolution through configured NSS services.
- **Risks:** Fixed internal temp buffer size 1024; backend contract must follow expected prototype.
- **Study notes:** Pattern mirrors other single-key lookup loops.

### `sources/base-system/glibc/nss/ether_ntoh.c`
- **Purpose:** `ether_ntohost` implementation via NSS ethers DB dispatch.
- **Important symbols/config:** backend `getntohost_r`; final `strcpy` into caller buffer.
- **Dependencies:** NSS dispatch.
- **Integration role:** MAC→name resolution.
- **Risks:** Explicitly acknowledged overflow hazard: API lacks output buffer length.
- **Study notes:** Legacy API safety limitation; not fixable without ABI change.

### `sources/base-system/glibc/nss/ethers-lookup.c`
- **Purpose:** Instantiates lookup template for ethers DB.
- **Important symbols/config:** `DATABASE_NAME ethers`.
- **Dependencies:** `XXX-lookup.c`.
- **Integration role:** Provides `__nss_ethers_lookup2`.
- **Risks:** Same naming consistency constraints as other wrappers.
- **Study notes:** Minimal glue.

### `sources/base-system/glibc/nss/fgetgrent.c`
- **Purpose:** Non-reentrant group entry parser from a `FILE*`.
- **Important symbols/config:** static buffer + lock; retry on `ERANGE` with `realloc`; `fgetpos/fsetpos` reset.
- **Dependencies:** `__fgetgrent_r`, libc locks.
- **Integration role:** Traditional stdio-based parser API.
- **Risks:** Global static state; cancellation/exception behavior handled via Makefile flags.
- **Study notes:** Same pattern reused for passwd/shadow/gshadow equivalents.

### `sources/base-system/glibc/nss/fgetgrent_r.c`
- **Purpose:** Reentrant parser for one `group` line.
- **Important symbols/config:** includes shared `nss_files/files-parse.c`; special handling of `+/-` compat entries.
- **Dependencies:** `__nss_fgetent_r` generic reader.
- **Integration role:** Core parsing primitive used by non-`_r` wrapper and possibly NSS files backend internals.
- **Risks:** Compat entry parsing semantics are subtle and historically constrained.
- **Study notes:** Template parser macros are central for several DB types.

### `sources/base-system/glibc/nss/fgetpwent.c`
- **Purpose:** Non-reentrant passwd entry parser from stream.
- **Important symbols/config:** same lock+grow+rewind strategy as group variant.
- **Dependencies:** `__fgetpwent_r`.
- **Integration role:** Legacy libc API for passwd file iteration.
- **Risks:** Shared static buffer; global state.
- **Study notes:** Compare with `fgetgrent.c` for common abstraction candidates.

### `sources/base-system/glibc/nss/fgetpwent_r.c`
- **Purpose:** Reentrant parser for passwd lines.
- **Important symbols/config:** special `+/-` nss_compat line support; optional UID/GID null handling.
- **Dependencies:** shared files parser framework.
- **Integration role:** Supplies robust line->`struct passwd` decode.
- **Risks:** parser correctness critical to security-sensitive account metadata.
- **Study notes:** Good place to study compat semantics at text format level.

### `sources/base-system/glibc/nss/fgetsgent.c`
- **Purpose:** Non-reentrant gshadow entry parser from stream.
- **Important symbols/config:** static buffer/lock, `BUFLEN_SPWD`.
- **Dependencies:** `__fgetsgent_r`.
- **Integration role:** Implements `fgetsgent`.
- **Risks:** Handles sensitive credential metadata; static state thread-safety relies on internal lock only.
- **Study notes:** Mirrors `fgetspent.c`.

### `sources/base-system/glibc/nss/fgetsgent_r.c`
- **Purpose:** Reentrant gshadow parser.
- **Important symbols/config:** shared parser include with `EXTERN_PARSER`.
- **Dependencies:** `__nss_fgetent_r`.
- **Integration role:** One-line parse backend for gshadow entry retrieval.
- **Risks:** Parser depends on shared macro code; subtle format tolerance changes can regress tools.
- **Study notes:** Check corresponding parser in `nss_files` module for exact field logic.

### `sources/base-system/glibc/nss/fgetspent.c`
- **Purpose:** Non-reentrant shadow entry parser from stream.
- **Important symbols/config:** lock + grow buffer + rewind.
- **Dependencies:** `__fgetspent_r`.
- **Integration role:** Implements `fgetspent`.
- **Risks:** Sensitive data handling and static shared buffer semantics.
- **Study notes:** Same control-flow skeleton as other `fget*ent`.

### `sources/base-system/glibc/nss/fgetspent_r.c`
- **Purpose:** Reentrant shadow parser.
- **Important symbols/config:** shared parser include with `EXTERN_PARSER`.
- **Dependencies:** `__nss_fgetent_r`.
- **Integration role:** Used by shadow retrieval routines and wrappers.
- **Risks:** Incorrect parsing can affect auth/account policy behavior.
- **Study notes:** Validate field parsing against shadow format expectations.

### `sources/base-system/glibc/nss/function.def`
- **Purpose:** Canonical list of NSS backend function names.
- **Important symbols/config:** `DEFINE_NSS_FUNCTION(...)` for set/get/end and key lookups.
- **Dependencies:** code-generation macros in NSS internals.
- **Integration role:** Drives dispatch tables/symbol probing expectations across modules.
- **Risks:** Missing entry breaks function discovery; ordering constraints documented.
- **Study notes:** Pair with backend DSO exports and `__nss_lookup_function` usage.

### `sources/base-system/glibc/nss/getXXbyYY.c`
- **Purpose:** Template for non-reentrant single-record lookup APIs.
- **Important symbols/config:** macro-defined function/db/params; internal static buffer+lock; optional `HANDLE_DIGITS_DOTS`, `NEED_H_ERRNO`.
- **Dependencies:** corresponding reentrant internal function, resolver context when needed.
- **Integration role:** Generates many legacy APIs (`getpwnam`, `gethostbyname`, etc.).
- **Risks:** static storage lifetime/thread contention; ERANGE growth loop must stay correct.
- **Study notes:** Core non-`_r` behavior is almost entirely defined here.

### `sources/base-system/glibc/nss/getXXbyYY_r.c`
- **Purpose:** Template for reentrant NSS-dispatched single-record lookup.
- **Important symbols/config:** backend iteration (`DB_LOOKUP_FCT`, `__nss_next2`), NSCD fast path, merge/deepcopy hooks, compat symbol versioning.
- **Dependencies:** nsswitch framework, optional resolver context, optional digits/dots shortcut.
- **Integration role:** Primary engine for `_r` calls across DBs.
- **Risks:** Very high complexity around merge actions, status/errno/h_errno mapping, and compatibility variants.
- **Study notes:** This is one of the most important NSS core files; trace one concrete instantiation (e.g., `getgrgid_r`) end-to-end.

### `sources/base-system/glibc/nss/getXXent.c`
- **Purpose:** Template for non-reentrant enumeration (`get*ent`) wrappers.
- **Important symbols/config:** `__nss_getent` helper, static buffer+lock, optional h_errno path.
- **Dependencies:** generated/internal reentrant `__get*ent_r`.
- **Integration role:** Exposes classic non-`_r` iterators.
- **Risks:** static state semantics; lock scope and errno preservation are subtle.
- **Study notes:** Thin wrapper; most logic in `getnssent.c` and reentrant template.

### `sources/base-system/glibc/nss/getXXent_r.c`
- **Purpose:** Template for reentrant enumeration plus `set*ent`/`end*ent`.
- **Important symbols/config:** shared `nip/startp/last_nip`, optional `stayopen`, compat symbol versioning.
- **Dependencies:** `__nss_setent`, `__nss_getent_r`, `__nss_endent`.
- **Integration role:** Stateful iterator orchestration across NSS services.
- **Risks:** Global static iterator state per function family can surprise concurrent callers.
- **Study notes:** Understand interaction of `startp/last_nip` for service traversal.

### `sources/base-system/glibc/nss/getaddrinfo.c`
- **Purpose:** Full `getaddrinfo`/`freeaddrinfo` implementation with NSS, NSCD, IDN, RFC3484 sorting, and `/etc/gai.conf`.
- **Important symbols/config:** `gaih_inet*` pipeline, `get_nscd_addresses`, `get_nss_addresses`, address text parsing, service tuple resolution, sorting tables (`labels/precedence/scopes`), `gaiconf_*`.
- **Dependencies:** resolver context, NSS hosts DB functions (`gethostbyname4_r`/`3_r`/`2_r`), NSCD client, IDNA helpers, network interface probing (`__check_pf`).
- **Integration role:** Core modern name/service resolution API; bridges old NSS host functions to addrinfo model.
- **Risks:** high algorithmic complexity; many environment-dependent branches; sorting policy reload and source-address probing can affect latency/ordering.
- **Study notes:** Study in phases: input validation → name/service resolution → canonicalization → addrinfo materialization → RFC3484 sort.

### `sources/base-system/glibc/nss/getaliasent.c`
- **Purpose:** Instantiates non-reentrant aliases enumeration.
- **Important symbols/config:** `LOOKUP_TYPE aliasent`, `GETFUNC_NAME getaliasent`, `BUFLEN 1024`, `#undef USE_NSCD`.
- **Dependencies:** `getXXent.c`.
- **Integration role:** Public aliases iterator.
- **Risks:** no NSCD path; performance depends on backend.
- **Study notes:** Pure template instantiation.

### `sources/base-system/glibc/nss/getaliasent_r.c`
- **Purpose:** Instantiates reentrant aliases enumeration.
- **Important symbols/config:** set/get/end function names, DB `aliases`, NSCD disabled.
- **Dependencies:** `getXXent_r.c`.
- **Integration role:** `_r` aliases iterator.
- **Risks:** shares template static iteration state model.
- **Study notes:** Good minimal example of `getXXent_r` usage.

### `sources/base-system/glibc/nss/getaliasname.c`
- **Purpose:** Instantiates non-reentrant `getaliasbyname`.
- **Important symbols/config:** DB `aliases`, `BUFLEN 1024`, NSCD disabled.
- **Dependencies:** `getXXbyYY.c`.
- **Integration role:** Keyed alias lookup API.
- **Risks:** static buffer semantics.
- **Study notes:** Thin template wrapper.

### `sources/base-system/glibc/nss/getaliasname_r.c`
- **Purpose:** Instantiates reentrant `getaliasbyname_r`.
- **Important symbols/config:** DB `aliases`, NSCD disabled.
- **Dependencies:** `getXXbyYY_r.c`.
- **Integration role:** `_r` lookup through NSS dispatch.
- **Risks:** none beyond template engine complexity.
- **Study notes:** Pair with `aliases.h` ABI.

### `sources/base-system/glibc/nss/getent.c`
- **Purpose:** `getent` CLI utility over NSS databases.
- **Important symbols/config:** argp options (`-s`, `-i`, `-v`, `-A`), per-database handlers, optional SUNRPC section, IDN/ADDRCONFIG flags.
- **Dependencies:** many libc NSS APIs, locale/gettext, `__nss_configure_lookup`.
- **Integration role:** user-facing debugging/admin tool and test surface for NSS behavior.
- **Risks:** output and lookup semantics vary by environment/backends; some DBs intentionally non-enumerable.
- **Study notes:** Valuable reference for expected public API behaviors per DB.

### `sources/base-system/glibc/nss/getgrent.c`
- **Purpose:** Instantiates non-reentrant group enumeration.
- **Important symbols/config:** DB `group`, `BUFLEN NSS_BUFLEN_GROUP`.
- **Dependencies:** `getXXent.c`.
- **Integration role:** `getgrent`.
- **Risks:** static buffer/thread caveats inherited.
- **Study notes:** Standard template case.

### `sources/base-system/glibc/nss/getgrent_r.c`
- **Purpose:** Instantiates reentrant group enumeration.
- **Important symbols/config:** set/get/end names, DB `group`.
- **Dependencies:** `getXXent_r.c`.
- **Integration role:** `getgrent_r`.
- **Risks:** shared iterator state model.
- **Study notes:** Compare with hosts/networks variants that require resolver context.

### `sources/base-system/glibc/nss/getgrgid.c`
- **Purpose:** Instantiates non-reentrant `getgrgid`.
- **Important symbols/config:** keyed by `gid_t`.
- **Dependencies:** `getXXbyYY.c`.
- **Integration role:** group lookup by GID through NSS.
- **Risks:** static buffer semantics.
- **Study notes:** Simple wrapper.

### `sources/base-system/glibc/nss/getgrgid_r.c`
- **Purpose:** Instantiates reentrant `getgrgid_r` with merge support.
- **Important symbols/config:** `DEEPCOPY_FN __copy_grp`, `MERGE_FN __merge_grp`.
- **Dependencies:** `grp-merge.h`, `getXXbyYY_r.c`.
- **Integration role:** supports NSS `[SUCCESS=merge]` semantics for group records.
- **Risks:** merge logic correctness critical for multi-source group composition.
- **Study notes:** Key concrete consumer of merge hooks in template engine.

### `sources/base-system/glibc/nss/getgrnam.c`
- **Purpose:** Instantiates non-reentrant `getgrnam`.
- **Important symbols/config:** lookup by group name.
- **Dependencies:** `getXXbyYY.c`.
- **Integration role:** name-based group lookup.
- **Risks:** static buffer semantics.
- **Study notes:** symmetric with `getgrgid.c`.

### `sources/base-system/glibc/nss/getgrnam_r.c`
- **Purpose:** Instantiates reentrant `getgrnam_r` with merge hooks.
- **Important symbols/config:** group deep-copy/merge macros.
- **Dependencies:** `grp-merge.h`, template engine.
- **Integration role:** merged group result retrieval by name.
- **Risks:** same merge complexity as `getgrgid_r`.
- **Study notes:** useful to inspect for merge+name lookup path.

### `sources/base-system/glibc/nss/gethstbyad.c`
- **Purpose:** Instantiates non-reentrant `gethostbyaddr`.
- **Important symbols/config:** `NEED_H_ERRNO`.
- **Dependencies:** `getXXbyYY.c`.
- **Integration role:** legacy reverse-lookup API.
- **Risks:** legacy hostent API limitations and static state.
- **Study notes:** error reporting includes h_errno behavior.

### `sources/base-system/glibc/nss/gethstbyad_r.c`
- **Purpose:** Instantiates reentrant `gethostbyaddr_r` with resolver post-processing.
- **Important symbols/config:** `PREPROCESS` skip unspecified IPv6, `POSTPROCESS` reorder/trim via `_res_hconf_*`, special `DB_LOOKUP_FCT __nss_hosts_lookup2`.
- **Dependencies:** resolver context and hconf helpers.
- **Integration role:** robust reverse host lookup over NSS hosts stack.
- **Risks:** macro-injected control flow is dense; resolver side effects are subtle.
- **Study notes:** good example of template extensibility with pre/post hooks.

### `sources/base-system/glibc/nss/gethstbynm.c`
- **Purpose:** Instantiates non-reentrant `gethostbyname`.
- **Important symbols/config:** `HANDLE_DIGITS_DOTS`, `NEED_H_ERRNO`.
- **Dependencies:** `getXXbyYY.c`.
- **Integration role:** legacy forward lookup API.
- **Risks:** legacy semantics; numeric fast-path interactions.
- **Study notes:** see `digits_dots.c` for special handling.

### `sources/base-system/glibc/nss/gethstbynm2.c`
- **Purpose:** Instantiates non-reentrant `gethostbyname2` with AF argument.
- **Important symbols/config:** `HAVE_AF`, `HANDLE_DIGITS_DOTS`.
- **Dependencies:** template engine.
- **Integration role:** AF-specific host lookup.
- **Risks:** AF mismatch behavior can surprise callers.
- **Study notes:** numeric/IPv6 branches differ from plain `gethostbyname`.

### `sources/base-system/glibc/nss/gethstbynm2_r.c`
- **Purpose:** Instantiates reentrant `gethostbyname2_r`.
- **Important symbols/config:** resolver context, postprocess reorder, hosts-specific lookup function.
- **Dependencies:** template + resolver hconf.
- **Integration role:** `_r` AF-specific host lookup.
- **Risks:** interplay of ERANGE/h_errno/status path.
- **Study notes:** inspect with `gethosts` usage in `getaddrinfo.c`.

### `sources/base-system/glibc/nss/gethstbynm_r.c`
- **Purpose:** Instantiates reentrant `gethostbyname_r`.
- **Important symbols/config:** similar to `gethostbyname2_r` but no AF param.
- **Dependencies:** template + resolver hconf.
- **Integration role:** `_r` forward lookup.
- **Risks:** same as other host legacy APIs.
- **Study notes:** key target for `bug-erange.c`.

### `sources/base-system/glibc/nss/gethstent.c`
- **Purpose:** Instantiates non-reentrant host enumeration.
- **Important symbols/config:** `NEED_H_ERRNO`, buffer 1024.
- **Dependencies:** `getXXent.c`.
- **Integration role:** `gethostent`.
- **Risks:** hostent enumeration is backend-dependent and often incomplete.
- **Study notes:** mostly legacy/testing use.

### `sources/base-system/glibc/nss/gethstent_r.c`
- **Purpose:** Instantiates reentrant host enumeration with `stayopen`.
- **Important symbols/config:** `STAYOPEN`, `NEED__RES`, hosts-specific lookup function.
- **Dependencies:** template + resolver context.
- **Integration role:** `_r` host iterator over NSS backends.
- **Risks:** global iterator state + resolver lifecycle.
- **Study notes:** useful for understanding set/get/end host iteration behavior.

### `sources/base-system/glibc/nss/getnameinfo.c`
- **Purpose:** `getnameinfo` implementation (reverse formatting of socket addresses).
- **Important symbols/config:** host/service converters for AF_INET/AF_INET6/AF_LOCAL, IDN decode flag, domain derivation cache for `NI_NOFQDN`.
- **Dependencies:** host/service NSS lookups, interfaces, scratch buffers.
- **Integration role:** companion API to `getaddrinfo`.
- **Risks:** multiple fallback stages and buffer-size edge cases; domain cache global state.
- **Study notes:** cleaner than `getaddrinfo`; good entry point for understanding reverse lookups.

### `sources/base-system/glibc/nss/getnetbyad.c`
- **Purpose:** Instantiates non-reentrant `getnetbyaddr`.
- **Important symbols/config:** DB `networks`, NSCD disabled.
- **Dependencies:** `getXXbyYY.c`.
- **Integration role:** network DB lookup by numeric network.
- **Risks:** legacy API semantics, static storage.
- **Study notes:** one of several DBs that intentionally bypass NSCD.

### `sources/base-system/glibc/nss/getnetbyad_r.c`
- **Purpose:** Instantiates reentrant `getnetbyaddr_r`.
- **Important symbols/config:** `NEED__RES`, `NEED_H_ERRNO`, NSCD disabled.
- **Dependencies:** template engine.
- **Integration role:** `_r` networks lookup.
- **Risks:** resolver-context path despite non-host DB can be non-obvious.
- **Study notes:** inspect status/errno mapping in template.

### `sources/base-system/glibc/nss/getnetbynm.c`
- **Purpose:** Instantiates non-reentrant `getnetbyname`.
- **Important symbols/config:** DB `networks`, NSCD disabled.
- **Dependencies:** template.
- **Integration role:** network name lookup.
- **Risks:** legacy API and static state.
- **Study notes:** simple instantiation.

### `sources/base-system/glibc/nss/getnetbynm_r.c`
- **Purpose:** Instantiates reentrant `getnetbyname_r`.
- **Important symbols/config:** resolver+h_errno flags, NSCD disabled.
- **Dependencies:** template.
- **Integration role:** `_r` network name lookup.
- **Risks:** standard template complexity.
- **Study notes:** symmetric with address variant.

### `sources/base-system/glibc/nss/getnetent.c`
- **Purpose:** Instantiates non-reentrant network enumeration.
- **Important symbols/config:** `NEED_H_ERRNO`, NSCD disabled.
- **Dependencies:** `getXXent.c`.
- **Integration role:** `getnetent`.
- **Risks:** backend/environment dependent enumeration results.
- **Study notes:** legacy API surface.

### `sources/base-system/glibc/nss/getnetent_r.c`
- **Purpose:** Instantiates reentrant network enumeration with `stayopen`.
- **Important symbols/config:** `NEED__RES`, `STAYOPEN`, NSCD disabled.
- **Dependencies:** `getXXent_r.c`.
- **Integration role:** `_r` network iterator.
- **Risks:** shared static iteration state.
- **Study notes:** resembles host/proto/service iterator patterns.

### `sources/base-system/glibc/nss/getnetgrent.c`
- **Purpose:** Non-reentrant netgroup entry retrieval wrapper.
- **Important symbols/config:** one-time `malloc` 1KB buffer, delegates to `__getnetgrent_r`.
- **Dependencies:** `__getnetgrent_r`.
- **Integration role:** public legacy netgroup iteration API.
- **Risks:** fixed-size static buffer may be insufficient for large triples.
- **Study notes:** tiny front-end; core logic in `getnetgrent_r.c`.

### `sources/base-system/glibc/nss/getnetgrent_r.c`
- **Purpose:** Full netgroup engine (`setnetgrent`, `getnetgrent_r`, `innetgr`) with recursion handling and optional NSCD.
- **Important symbols/config:** global `dataset`, known/needed group lists, setup/next iteration, cycle prevention, `__internal_*` helpers.
- **Dependencies:** nsswitch, netgroup parser/backends, nscd protocol.
- **Integration role:** manages recursive/group-valued netgroup semantics unlike simpler DBs.
- **Risks:** recursion/cycle handling complexity, global mutable dataset, fixed temporary buffers in some paths.
- **Study notes:** one of the most specialized NSS subsystems.

### `sources/base-system/glibc/nss/getnssent.c`
- **Purpose:** Shared helper for non-reentrant `get*ent` wrappers.
- **Important symbols/config:** alloc/double buffer on `ERANGE`, optional `h_errnop` constraint.
- **Dependencies:** callback `getent_r_function`.
- **Integration role:** common memory-management behavior across enumeration APIs.
- **Risks:** global static caller-owned state can leak across calls until freeres.
- **Study notes:** small but central utility.

### `sources/base-system/glibc/nss/getnssent_r.c`
- **Purpose:** Shared engines for `__nss_setent`, `__nss_endent`, `__nss_getent_r`.
- **Important symbols/config:** service setup/reuse, action handling incl. `[SUCCESS=merge]` special case, resolver context optionality.
- **Dependencies:** nsswitch lookup/next/action helpers.
- **Integration role:** core state machine for DB enumeration across modules.
- **Risks:** subtle service progression semantics; incorrect status handling can skip/loop/terminate early.
- **Study notes:** foundational for all `getXXent_r` instantiations.

### `sources/base-system/glibc/nss/getproto.c`
- **Purpose:** Instantiates non-reentrant `getprotobynumber`.
- **Important symbols/config:** DB `protocols`, NSCD disabled.
- **Dependencies:** template.
- **Integration role:** protocol number lookup.
- **Risks:** legacy static-buffer semantics.
- **Study notes:** straightforward wrapper.

### `sources/base-system/glibc/nss/getproto_r.c`
- **Purpose:** Instantiates reentrant `getprotobynumber_r`.
- **Important symbols/config:** DB `protocols`, NSCD disabled.
- **Dependencies:** template.
- **Integration role:** `_r` protocol lookup.
- **Risks:** template status/errno mapping.
- **Study notes:** symmetric with `getprtname` family.

### `sources/base-system/glibc/nss/getprtent.c`
- **Purpose:** Instantiates non-reentrant `getprotoent`.
- **Important symbols/config:** enumeration buffer 1024, NSCD disabled.
- **Dependencies:** `getXXent.c`.
- **Integration role:** iterate protocols DB.
- **Risks:** static state and backend dependency.
- **Study notes:** legacy interface.

### `sources/base-system/glibc/nss/getprtent_r.c`
- **Purpose:** Instantiates reentrant `getprotoent_r` with stayopen.
- **Important symbols/config:** DB `protocols`, `STAYOPEN`, NSCD disabled.
- **Dependencies:** `getXXent_r.c`.
- **Integration role:** `_r` protocol iteration.
- **Risks:** shared iterator state caveats.
- **Study notes:** compare with services/networks host iterator variants.

### `sources/base-system/glibc/nss/getprtname.c`
- **Purpose:** Instantiates non-reentrant `getprotobyname`.
- **Important symbols/config:** DB `protocols`, key `name`, NSCD disabled.
- **Dependencies:** `getXXbyYY.c`.
- **Integration role:** protocol name lookup.
- **Risks:** static storage semantics; no nscd acceleration.
- **Study notes:** final thin wrapper in this manifest slice.


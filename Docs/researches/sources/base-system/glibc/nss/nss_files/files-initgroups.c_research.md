# Research: sources/base-system/glibc/nss/nss_files/files-initgroups.c

Source group: `group-002492-0256142979bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/nss/nss_files/files-XXX.c`
- **Purpose:** Generic backend for file-based NSS databases (`/etc/<DATABASE>`): open/rewind, iterate entries, parse lines, and build per-database lookup functions.
- **Important symbols/config:** `ENTNAME`, `STRUCTURE`, `DATABASE`, `NEED_H_ERRNO`, `EXTRA_ARGS*`; core helpers `internal_setent`, `internal_getent`; exported `_nss_files_set*`, `_nss_files_end*`, `_nss_files_get*`; `DB_LOOKUP` macro generator.
- **Dependencies:** `__nss_files_fopen`, `__nss_files_data_*`, `__nss_readline`, `__nss_parse_line_result`, `parse_line` from `files-parse.c`.
- **Integration role:** Central template included by specific DB modules (hosts/passwd/group/etc.) to avoid duplicate iterator/lookup code.
- **Risks:** Heavy macro indirection obscures control flow; buffer sizing/alignment errors propagate to all DBs; subtle status/`errno`/`h_errno` mapping mistakes affect callers globally.
- **Study notes:** Read this together with `files-parse.c`; then inspect one concrete consumer (e.g., `files-hosts.c`) to resolve macro expansions.

## FILE: `sources/base-system/glibc/nss/nss_files/files-alias.c`
- **Purpose:** Implements `/etc/aliases` parsing and lookup (`getaliasent`, `getaliasbyname`), including continuation lines and `:include:` expansion.
- **Important symbols/config:** `get_next_alias`; `_nss_files_setaliasent`, `_nss_files_endaliasent`, `_nss_files_getaliasent_r`, `_nss_files_getaliasbyname_r`.
- **Dependencies:** `__nss_files_fopen`, `__fgets_unlocked`, `__getc_unlocked`, `__strcasecmp`, per-file NSS data API.
- **Integration role:** Standalone parser (not using `files-parse.c`) because alias syntax and include semantics are specialized.
- **Risks:** Complex in-buffer packing and pointer alignment; include-file recursion is not explicit (only direct include read); large/odd lines can trigger `ERANGE`; comment/continuation handling is easy to regress.
- **Study notes:** Trace one path for normal alias, one for `:include:`, and one continuation-line path.

## FILE: `sources/base-system/glibc/nss/nss_files/files-ethers.c`
- **Purpose:** Parses `/etc/ethers` into `struct etherent` and provides name<->MAC lookups.
- **Important symbols/config:** `ENTNAME=etherent`, `DATABASE=ethers`, parser via `LINE_PARSER`, lookups `hostton` and `ntohost`.
- **Dependencies:** `files-parse.c`, generic `files-XXX.c` (`#include GENERIC`), `<netinet/ether.h>`.
- **Integration role:** Thin specialization using shared parser/lookup framework.
- **Risks:** Strict parser rejects malformed hex/colon formats; no advanced normalization beyond case-insensitive name compare.
- **Study notes:** Good minimal example of the template pattern (`files-parse.c` + `files-XXX.c` + `DB_LOOKUP`).

## FILE: `sources/base-system/glibc/nss/nss_files/files-grp.c`
- **Purpose:** NSS `group` backend over `/etc/group` (`getgrent`, `getgrnam`, `getgrgid` paths).
- **Important symbols/config:** `STRUCTURE=group`, `ENTNAME=grent`, `EXTERN_PARSER` (uses parser from `fgetgrent.c`), lookups `grnam`, `grgid`.
- **Dependencies:** Shared generic engine (`files-XXX.c`) and external group parser symbol.
- **Integration role:** Connects existing parser implementation to NSS-files iterator/lookup scaffolding.
- **Risks:** Explicit filtering of `+`/`-` entries (NIS-style tokens) can be overlooked during refactors.
- **Study notes:** Compare with `files-pwd.c`/`files-spwd.c` to see repeated NIS token filtering pattern.

## FILE: `sources/base-system/glibc/nss/nss_files/files-hosts.c`
- **Purpose:** Full `/etc/hosts` backend: parse IPv4/IPv6, `gethostbyaddr`, `gethostbyname*`, and multi-address handling.
- **Important symbols/config:** `NEED_H_ERRNO`, parser `LINE_PARSER` with AF/flags extra args; `gethostbyname3_multi`; `_res_hconf.flags & HCONF_FLAG_MULTI`; `map_v4v6_address`; `gaih_addrtuple` path for `gethostbyname4_r`.
- **Dependencies:** `files-parse.c`, `files-XXX.c`, resolver internals (`res_hconf`, v4/v6 mapping), `scratch_buffer`, `alloc_buffer`, dynarray skeleton.
- **Integration role:** Most complex nss_files DB module; bridges classic hostent APIs and modern multi-address behaviors.
- **Risks:** High complexity around buffer reuse/alignment, status propagation, AF conversion edge-cases; multi-mode path can partially accumulate data then require `TRYAGAIN`.
- **Study notes:** Study in two passes: parser/address-family normalization first, then multi-result aggregation logic.

## FILE: `sources/base-system/glibc/nss/nss_files/files-init.c`
- **Purpose:** Optional NSCD integration entrypoint to register traced files for cache invalidation/monitoring.
- **Important symbols/config:** Compiled only under `USE_NSCD`; `_nss_files_init`; helper `register_file`.
- **Dependencies:** `nscd` interfaces (`traced_file`, `init_traced_file`, DB ids like `pwddb`, `hstdb`).
- **Integration role:** Hooks nss_files data sources into nscd file-tracking.
- **Risks:** Silent non-registration on allocation failure; behavior is build-flag dependent (`USE_NSCD`).
- **Study notes:** Map each registered file to its NSS DB to understand invalidation coverage (`/etc/resolv.conf` included with `hstdb`).

## FILE: `sources/base-system/glibc/nss/nss_files/files-initgroups.c`
- **Purpose:** Implements `_nss_files_initgroups_dyn` by scanning `/etc/group` for supplemental groups of a user.
- **Important symbols/config:** Dynamic group list growth via `realloc`; respects `limit`; uses `_nss_files_parse_grent`.
- **Dependencies:** `__getline`, scratch buffer API, external group parser, NSS status conventions.
- **Integration role:** Backend for `initgroups` path when NSS source is `files`.
- **Risks:** Full-file scan cost; repeated parse retries on buffer growth; caller-provided `size/start/groupsp` contract must be correct.
- **Study notes:** Key control flow: parse result `-1` means grow/re-read same line via `fgetpos`/`fsetpos`.

## FILE: `sources/base-system/glibc/nss/nss_files/files-netgrp.c`
- **Purpose:** Parses `/etc/netgroup` entries and serves `setnetgrent/getnetgrent/endnetgrent`.
- **Important symbols/config:** `DATAFILE`, dynamic `result->data` growth via `EXPAND`; parser `_nss_netgroup_parseline` emitting `group_val` or `triple_val`.
- **Dependencies:** `__getline`, `__nss_files_fopen`, `struct __netgrent`/`netgroup.h`.
- **Integration role:** Maintains in-memory flattened content for one netgroup, then iteratively parses tokens/triples.
- **Risks:** Manual reallocation/cursor arithmetic; continuation-line joining can be fragile; malformed tuples return `RETURN/NOTFOUND` based on `first` state.
- **Study notes:** Understand two-phase model: find+store group line first, parse tokens later from `cursor`.

## FILE: `sources/base-system/glibc/nss/nss_files/files-network.c`
- **Purpose:** Parses `/etc/networks` and supports lookup by name and by network number.
- **Important symbols/config:** `NEED_H_ERRNO`; parser computes octet count and left-shifts `__inet_network` result when abbreviated forms are used.
- **Dependencies:** `files-parse.c`, `files-XXX.c`, inet helpers.
- **Integration role:** Standard template-based nss_files DB module.
- **Risks:** Legacy `__inet_network` semantics and shift logic may surprise; invalid parse returns line-ignore behavior.
- **Study notes:** Compare `netbyaddr` type filter (`AF_UNSPEC` or exact match) with host/service lookup style.

## FILE: `sources/base-system/glibc/nss/nss_files/files-parse.c`
- **Purpose:** Core parser macro framework used by nss_files modules; defines line parser generation and shared token/int/list helpers.
- **Important symbols/config:** `LINE_PARSER`, `STRING_FIELD`, `INT_FIELD`, `STRING_LIST`, trailing-list machinery (`TRAILING_LIST_MEMBER`), `LOOKUP_NAME*`, `EXTERN_PARSER`, `ENTDATA`.
- **Dependencies:** `nss_files.h`; consumed by many `files-*.c` modules.
- **Integration role:** Foundation for consistent parsing behavior and buffer layout across NSS file databases.
- **Risks:** Macro-heavy design is hard to audit; pointer/list packing depends on strict alignment math; parser return conventions (`1`, `0`, `-1`) are easy to misuse.
- **Study notes:** This is the key abstraction layer; understanding return code semantics unlocks behavior in most sibling files.

## FILE: `sources/base-system/glibc/nss/nss_files/files-proto.c`
- **Purpose:** Parses `/etc/protocols` and provides protocol lookup by name/number.
- **Important symbols/config:** `ENTNAME=protoent`, `TRAILING_LIST_MEMBER=p_aliases`, lookups `protobyname`, `protobynumber`.
- **Dependencies:** `files-parse.c` + generic backend.
- **Integration role:** Standard small parser module over shared infrastructure.
- **Risks:** Minimal; correctness depends mostly on shared parser framework.
- **Study notes:** Straightforward reference for `STRING_FIELD + INT_FIELD + aliases`.

## FILE: `sources/base-system/glibc/nss/nss_files/files-pwd.c`
- **Purpose:** NSS passwd backend over `/etc/passwd` with lookups by name/uid and sequential iteration.
- **Important symbols/config:** `STRUCTURE=passwd`, `ENTNAME=pwent`, `EXTERN_PARSER` from `fgetpwent_r.c`; lookups `pwnam`, `pwuid`.
- **Dependencies:** Generic `files-XXX.c`, external parser.
- **Integration role:** Ties existing passwd parser into NSS files backend.
- **Risks:** Special handling excludes `+`/`-` entries; behavior coupled to external parser implementation details.
- **Study notes:** Mirror pattern with `files-grp.c`, `files-spwd.c`, `files-sgrp.c`.

## FILE: `sources/base-system/glibc/nss/nss_files/files-rpc.c`
- **Purpose:** Parses `/etc/rpc` and supports RPC program lookup by name/number.
- **Important symbols/config:** `ENTNAME=rpcent`, aliases via `r_aliases`, lookups `rpcbyname`, `rpcbynumber`.
- **Dependencies:** `files-parse.c`, generic backend, `<rpc/netdb.h>`.
- **Integration role:** Template-based module for SunRPC registry data.
- **Risks:** Low file-local complexity; shared framework risks apply.
- **Study notes:** Similar structure to `files-proto.c`; useful for cross-checking lookup macro usage.

## FILE: `sources/base-system/glibc/nss/nss_files/files-service.c`
- **Purpose:** Parses `/etc/services` and provides lookup by service name/protocol or port/protocol.
- **Important symbols/config:** `INT_FIELD` with slash terminator (`ISSLASH`) for `port/proto`; lookups `servbyname`, `servbyport`; notable comment about avoiding `continue` in `DB_LOOKUP` body for nss_db compatibility.
- **Dependencies:** `files-parse.c`, generic backend, network byte-order conversion (`htons`/`ntohs`).
- **Integration role:** Shared parser+lookup backend with protocol-aware match semantics.
- **Risks:** Name lookup has subtle control-flow caveat (no `continue`); protocol filter logic must match both APIs’ expectations.
- **Study notes:** Important example where lookup macro constraints affect implementation style.

## FILE: `sources/base-system/glibc/nss/nss_files/files-sgrp.c`
- **Purpose:** Parses `/etc/gshadow` (shadow group) and lookup by group name.
- **Important symbols/config:** `STRUCTURE=sgrp`, `ENTNAME=sgent`, `EXTERN_PARSER` from `sgetspent_r.c`; lookup `sgnam`.
- **Dependencies:** Generic backend plus external parser.
- **Integration role:** Specialized security-related group metadata path within nss_files.
- **Risks:** Same NIS-style `+`/`-` exclusion semantics as passwd/group lookups.
- **Study notes:** Very thin adapter; behavior mostly inherited from shared machinery.

## FILE: `sources/base-system/glibc/nss/nss_files/files-spwd.c`
- **Purpose:** Parses `/etc/shadow` and supports lookup by username.
- **Important symbols/config:** `STRUCTURE=spwd`, `ENTNAME=spent`, `EXTERN_PARSER` from `sgetspent_r.c`; lookup `spnam`.
- **Dependencies:** Generic backend plus external shadow parser.
- **Integration role:** Shadow password NSS-files backend.
- **Risks:** Same `+`/`-` filtering semantics; correctness depends on external parser and shared status handling.
- **Study notes:** Another thin wrapper; useful to verify consistency of secure account DB handling across modules.


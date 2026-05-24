# Research: sources/base-system/glibc/hesiod/README.hesiod

Source group: `group-002291-f9e52b201253`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/hesiod/Depend`
- **Purpose**: Declares subdir-level build dependencies for Hesiod components.
- **Important symbols/config**: Two dependency entries: `nss`, `resolv`.
- **Dependencies**: Requires NSS framework and resolver stack to be built/available first.
- **Integration role**: Ensures Hesiod NSS module links against core name-service and DNS resolver pieces.
- **Risks**: Minimal file, but dependency drift could break link/order assumptions in `hesiod/Makefile`.
- **Study notes**: Cross-check with final link rule in `Makefile` (`libresolv.so`, `libnss_files.so`) for consistency.

### FILE: `sources/base-system/glibc/hesiod/Makefile`
- **Purpose**: Builds `libnss_hesiod` as the Hesiod NSS backend in glibc.
- **Important symbols/config**:
  - `extra-libs := libnss_hesiod`
  - `libnss_hesiod-routines := hesiod hesiod-grp hesiod-proto hesiod-pwd hesiod-service`
  - `libnss_hesiod-inhibit-o = $(filter-out .os,$(object-suffixes))` (shared-only build)
  - Explicit `.so` deps: `resolv/libresolv.so`, `nss/libnss_files.so`
- **Dependencies**: glibc build system (`Makeconfig`, `Rules`), resolver, NSS files backend.
- **Integration role**: Wires Hesiod sources into glibc NSS plugin pipeline and guarantees required runtime link targets.
- **Risks**: Tight coupling to internal shared objects; changing NSS/resolver SONAME/layout can break build.
- **Study notes**: Investigate why `libnss_files.so` is needed (“help from file service”) in function-level call paths.

### FILE: `sources/base-system/glibc/hesiod/README.hesiod`
- **Purpose**: Operational doc for enabling Hesiod in NSS and DNS/BIND.
- **Important symbols/config**:
  - `/etc/nsswitch.conf` entries for `passwd`, `group`, `services`
  - `/etc/hesiod.conf`: `lhs`, `rhs`, optional `classes=in,hs`
  - Env override: `HES_DOMAIN`
  - BIND zone setup examples and TXT/CNAME record patterns
- **Dependencies**: NSS, Hesiod DNS naming conventions, BIND (`named`).
- **Integration role**: Defines expected external system configuration that makes module behavior meaningful.
- **Risks**:
  - Explicit security warning: Hesiod data is generally public; unsuitable for sensitive password material.
  - Functional limitation: no full DB iteration via `get*ent`, and service lookup is name-based.
- **Study notes**: Compare stated limitations against exported symbols in `Versions` (e.g., `getservbyport`, proto hooks exist but may be stubs/compat).

### FILE: `sources/base-system/glibc/hesiod/Versions`
- **Purpose**: Symbol version script for `libnss_hesiod`.
- **Important symbols/config**:
  - Namespace: `libnss_hesiod { GLIBC_PRIVATE { ... } }`
  - Exposes NSS entrypoints like `_nss_hesiod_getpwnam_r`, `_nss_hesiod_getgrgid_r`, `_nss_hesiod_getservbyname_r`, initgroups, proto/service variants.
- **Dependencies**: glibc internal symbol versioning and NSS loader conventions.
- **Integration role**: Controls ABI visibility for module-private NSS hooks used by glibc internals.
- **Risks**:
  - `GLIBC_PRIVATE` implies no stable external ABI guarantees.
  - Export list includes functions not emphasized in README (proto/byport), requiring source-level verification for behavior.
- **Study notes**: Map each exported symbol to implementation file (`hesiod-*.c`) and confirm supported vs stubbed operations.

### FILE: `sources/base-system/glibc/hesiod/hesiod.c`
- **Purpose**: Core Hesiod resolver logic (context init, config parsing, Hesiod->DNS name conversion, TXT query resolution).
- **Important symbols/config**:
  - `_PATH_HESIOD_CONF` default `/etc/hesiod.conf`
  - Public APIs: `hesiod_init`, `hesiod_end`, `hesiod_to_bind`, `hesiod_resolve`, `hesiod_free_list`
  - Internal helpers: `parse_config_file`, `get_txt_records`
  - Env vars: `HESIOD_CONFIG`, `HES_DOMAIN` (via `__libc_secure_getenv`)
  - Class defaults/fallback: `C_IN` then `C_HS`
- **Dependencies**:
  - Resolver APIs: `res_mkquery`, `res_send`, `dn_skipname`, `ns_get16`
  - DNS structs/constants: `<arpa/nameser.h>`, `<resolv.h>`
  - glibc internals: `__set_errno`, `__mempcpy`, `__stpcpy`, secure getenv
- **Integration role**: Shared utility layer used by NSS-specific adapters (`hesiod-grp/pwd/service/proto`) to fetch and parse DNS TXT-backed identity/service data.
- **Risks**:
  - Manual DNS packet parsing is error-prone; code guards bounds heavily, but malformed packets remain a high-risk area.
  - Error mapping is coarse (`ECONNREFUSED`, `EMSGSIZE`, `ENOENT`) and may obscure root cause.
  - `hesiod_to_bind` performs recursive RHS extension lookup (`rhs-extension`) that can fail unexpectedly if DNS namespace is incomplete.
  - Config parser overwrites `LHS/RHS` on repeated keys without freeing prior value (possible small leak if duplicated directives in one file).
- **Study notes**:
  - Confirm thread-safety expectations: context object is per-caller, but resolver global state behavior matters.
  - Validate TXT parsing behavior for multi-string TXT RDATA and zero-termination assumptions.
  - Check callsites for ownership rules (`hesiod_resolve` allocates vector + strings, freed via `hesiod_free_list`).

### FILE: `sources/base-system/glibc/hesiod/hesiod.h`
- **Purpose**: Private-facing API declarations for Hesiod core functions.
- **Important symbols/config**:
  - Declarations for init/end/bind/resolve/free-list
  - `attribute_hidden` on all functions (internal linkage visibility policy)
- **Dependencies**: glibc visibility macros and internal consumers in `hesiod-*.c`.
- **Integration role**: Contract between core resolver logic and NSS backend adapters.
- **Risks**: Internal-only header; accidental external use is discouraged and unstable.
- **Study notes**: Pair with `Versions` to understand which NSS symbols are exported vs which helper APIs stay hidden.

### FILE: `sources/base-system/glibc/hesiod/hesiod_p.h`
- **Purpose**: Private data model and constants for Hesiod implementation internals.
- **Important symbols/config**:
  - `struct hesiod_p { char *LHS; char *RHS; int classes[2]; }`
  - `MAX_HESRESP 1024` resolver buffer size
  - `DEF_LHS ".ns"` macro
- **Dependencies**: Included by core and likely NSS adapter files.
- **Integration role**: Shared internal state carrier across Hesiod operations.
- **Risks**:
  - Fixed `MAX_HESRESP` could truncate unusually large DNS responses.
  - `DEF_LHS` appears documented but not directly applied in `hesiod.c`; behavior depends on config/env and may differ from comment expectations.
- **Study notes**: Verify whether `DEF_LHS` is used elsewhere in subdir and whether current default LHS semantics match README examples.


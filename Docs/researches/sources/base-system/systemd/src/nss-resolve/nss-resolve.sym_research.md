# Research: sources/base-system/systemd/src/nss-resolve/nss-resolve.sym

Source group: `group-008757-079018493dc7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/nss-resolve/meson.build`

**Purpose**
- Registers `nss_resolve` as a systemd NSS module build target.

**Important symbols/configuration**
- Uses `nss_template` merge with:
  - `name: 'nss_resolve'`
  - `conditions: ['ENABLE_NSS_RESOLVE']` (feature-gated build)
  - `sources: files('nss-resolve.c')`
  - `version-script: nss-resolve.sym` (export control)
  - `include_directories: ../resolve and common includes`

**Dependencies**
- Meson module templating (`nss_template`) from surrounding build system.
- Conditional feature flag `ENABLE_NSS_RESOLVE`.

**Integration role**
- Connects resolver NSS implementation into systemd’s modular NSS build pipeline.
- Ensures symbol visibility is constrained via linker version script.

**Risks**
- Mis-set `ENABLE_NSS_RESOLVE` silently excludes module.
- Version-script mismatch can break runtime NSS symbol lookup.

**Study notes**
- Track where `nss_template` is defined to understand shared linker/compiler flags.
- Verify resulting artifact name/soname expected by glibc NSS loader (`libnss_resolve.so.*`).

---

## FILE: `sources/base-system/systemd/src/nss-resolve/nss-resolve.c`

**Purpose**
- Implements glibc NSS hostname/address resolution backend using `systemd-resolved` over Varlink IPC.

**Important symbols/configuration**
- NSS entrypoints:
  - `_nss_resolve_gethostbyname4_r`
  - `_nss_resolve_gethostbyname3_r`
  - `_nss_resolve_gethostbyaddr2_r`
  - Plus generated fallbacks/prototypes via `NSS_GETHOSTBY*` macros.
- IPC helpers:
  - `connect_to_resolved()` connects to `/run/systemd/resolve/io.systemd.Resolve` and sets timeout `SD_RESOLVED_QUERY_TIMEOUT_USEC`.
- Error policy:
  - `error_shall_fallback()` maps Varlink transport/protocol failures to `NSS_STATUS_UNAVAIL` (allow nsswitch fallback).
  - `error_shall_try_again()` maps transient network/config failures to `NSS_STATUS_TRYAGAIN`.
- Query behavior toggles via env:
  - `SYSTEMD_NSS_RESOLVE_VALIDATE`, `..._SYNTHESIZE`, `..._CACHE`, `..._ZONE`, `..._TRUST_ANCHOR`, `..._NETWORK`
  - `SYSTEMD_NSS_RESOLVE_INTERFACE` resolved to ifindex.
- JSON parsing tables:
  - `resolve_hostname_reply_dispatch_table`
  - `address_parameters_dispatch_table`
  - `resolve_address_reply_dispatch_table`
  - `name_parameters_dispatch_table`

**Dependencies**
- systemd libs/utilities: Varlink (`sd-varlink`), JSON dispatch, netlink ifindex helpers, address helpers, NSS helper macros.
- glibc NSS/netdb ABI (`struct hostent`, `struct gaih_addrtuple`, NSS status codes).
- AF_INET/AF_INET6 address sizing and alignment macros.

**Integration role**
- Acts as an NSS module in `nsswitch.conf` resolution chain.
- Delegates authoritative lookup logic to `systemd-resolved`, then adapts replies into glibc NSS buffer layouts.
- Preserves fallback semantics so other NSS modules (e.g., files/dns) can run when resolved IPC is unavailable.

**Risks**
- Manual packed-buffer construction is error-prone; wrong `ALIGN`/size math could corrupt memory.
- Alias handling in `_gethostbyaddr2_r` assumes at least one returned name (`n_names - 1` indexing); blank arrays are guarded earlier, but correctness depends on that contract.
- Error-to-NSS-status mapping is policy-sensitive; changes can alter nsswitch behavior subtly.
- Environment variables can disable validation/caching/network usage, affecting security/performance unexpectedly.
- IPv6 scope handling intentionally strips non-link-local scope IDs; apps relying on broader scope semantics may differ.

**Study notes**
- Compare with sibling NSS modules (`nss-myhostname`, `nss-mymachines`) for shared ABI patterns.
- Trace Varlink methods:
  - `io.systemd.Resolve.ResolveHostname`
  - `io.systemd.Resolve.ResolveAddress`
- Verify how `nss_json_dispatch_flags` is configured elsewhere, since parse strictness/error logging behavior depends on it.
- Check how `NSS_ENTRYPOINT_BEGIN`/`PROTECT_ERRNO` macros interact with glibc threading and errno guarantees.

---

## FILE: `sources/base-system/systemd/src/nss-resolve/nss-resolve.sym`

**Purpose**
- Linker version script that defines exported NSS ABI symbols for the `nss_resolve` shared object.

**Important symbols/configuration**
- Exports only required glibc NSS entrypoints:
  - `_nss_resolve_gethostbyname_r`
  - `_nss_resolve_gethostbyname2_r`
  - `_nss_resolve_gethostbyname3_r`
  - `_nss_resolve_gethostbyname4_r`
  - `_nss_resolve_gethostbyaddr_r`
  - `_nss_resolve_gethostbyaddr2_r`
- `local: *;` hides all other symbols.

**Dependencies**
- Must stay synchronized with generated/implemented NSS functions in `nss-resolve.c` and macro-generated wrappers.

**Integration role**
- Enforces tight ABI surface required by glibc NSS dynamic loading.
- Reduces accidental symbol exposure and collision risk.

**Risks**
- Missing/renamed exported symbol causes runtime NSS lookup failure.
- Exporting extra symbols could create ABI drift or symbol conflicts.

**Study notes**
- When adding new NSS entrypoints, update this file with exact symbol names.
- Confirm linker script is actually applied via Meson `version-script` field (it is in this work item).


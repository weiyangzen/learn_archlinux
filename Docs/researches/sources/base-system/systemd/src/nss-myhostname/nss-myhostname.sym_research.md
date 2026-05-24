# Research: sources/base-system/systemd/src/nss-myhostname/nss-myhostname.sym

Source group: `group-008755-c6b16b6ea775`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/nss-myhostname/meson.build`
- **Purpose:** Registers the `nss_myhostname` NSS shared module in systemd’s Meson build graph.
- **Important configuration/symbols:**
  - `name: 'nss_myhostname'`
  - `conditions: ['ENABLE_NSS_MYHOSTNAME']` (feature-gated build)
  - `sources: files('nss-myhostname.c')`
  - `version-script: .../nss-myhostname.sym` (controls exported ABI symbols)
- **Dependencies:** Uses shared `nss_template` module metadata from the surrounding build system.
- **Integration role:** Produces the NSS plugin artifact that glibc can load via `nsswitch.conf` (`hosts:` chain).
- **Risks:** If `ENABLE_NSS_MYHOSTNAME` is off or symbol script mismatches implementation, runtime NSS resolution will silently miss this provider.
- **Study notes:** Confirm where `nss_template` sets install path/soname and how distro packaging enables `ENABLE_NSS_MYHOSTNAME`.

## `sources/base-system/systemd/src/nss-myhostname/nss-myhostname.c`
- **Purpose:** Implements glibc NSS host lookup hooks for local hostname-related resolution (`localhost`, machine hostname, `_gateway`, `_outbound`) in both forward and reverse directions.
- **Important symbols/configuration:**
  - `LOCALADDRESS_IPV4` uses `INADDR_LOCALADDRESS` (`127.0.0.2`) to map local hostname distinctly from `127.0.0.1`.
  - `LOCALADDRESS_IPV6` is `::1`.
  - Entry points:
    - `_nss_myhostname_gethostbyname4_r`
    - `_nss_myhostname_gethostbyname3_r`
    - `_nss_myhostname_gethostbyaddr2_r`
    - plus fallback macro-generated variants.
  - `fill_in_hostent(...)` centralizes packed-buffer construction for `hostent`.
  - TTL is always set to `0` when provided.
- **Dependencies:**
  - glibc NSS ABI (`<nss.h>`, `struct hostent`, `struct gaih_addrtuple` semantics).
  - systemd helpers: hostname parsing, local address/gateway/outbound discovery, IPv6 enablement checks, safe arithmetic/alignment, errno-protection macros.
- **Integration role:** Provides deterministic local-name resolution without requiring `/etc/hosts` entries; supports both `getaddrinfo`-style and legacy host APIs.
- **Risks:**
  - Manual buffer packing/alignment is correctness-critical; mistakes become memory corruption or wrong NSS results.
  - Behavior differs by IPv6 availability (`socket_ipv6_is_enabled()`), which can cause environment-dependent lookup results.
  - Reverse lookup prioritization (`localhost`/hostname/gateway) and fallback addresses can surprise callers expecting DNS-only semantics.
  - Uses low-level casts/writes (`*(uint32_t*)`, pointer math) that depend on strict ABI/layout assumptions.
- **Study notes:**
  - Trace address ordering: tuples are built in reverse then linked to preserve desired output order.
  - Verify link-local IPv6 handling (`scopeid` from `ifindex`) in callers using returned tuples.
  - Compare with `nss-resolve`/`nss-files` precedence in `nsswitch.conf` to understand real-world resolution outcomes.

## `sources/base-system/systemd/src/nss-myhostname/nss-myhostname.sym`
- **Purpose:** Linker version script defining the public symbol surface for the NSS module.
- **Important symbols/configuration:**
  - Exports only `_nss_myhostname_gethostby{name,addr}*` variants required by glibc NSS loader.
  - `local: *;` hides all other symbols.
- **Dependencies:** Must stay synchronized with functions implemented (including macro-generated fallbacks) in `nss-myhostname.c`.
- **Integration role:** Enforces stable/clean ABI and prevents accidental symbol leakage from the shared object.
- **Risks:** Missing or mismatched exports lead to NSS method lookup failures at runtime.
- **Study notes:** When adding new NSS hooks, update both implementation and `.sym`; validate with `nm -D`/`readelf --dyn-syms` during build review.


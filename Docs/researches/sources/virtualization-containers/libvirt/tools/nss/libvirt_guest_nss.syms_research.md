# Research: sources/virtualization-containers/libvirt/tools/nss/libvirt_guest_nss.syms

Source group: `group-032292-98d4e650825f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tools/nss/libvirt_guest_nss.syms`
- **Purpose:** GNU ld version-script style export list for the `libvirt_guest` NSS module variant.
- **Important symbols/config:** Exports only `_nss_libvirt_guest_gethostbyname_r`, `_gethostbyname2_r`, `_gethostbyname3_r`, `_gethostbyname4_r`; `local: *;` hides everything else.
- **Dependencies:** Consumed by linker via Meson (`version_script_flags` path wiring).
- **Integration role:** Defines ABI surface expected by glibc NSS loader for the guest-oriented module.
- **Risks:** Missing/renamed symbol breaks runtime NSS lookup silently or yields resolver failures.
- **Study notes:** Compare with `libvirt_nss.syms` to understand host-vs-guest naming contract.

### `sources/virtualization-containers/libvirt/tools/nss/libvirt_nss.c`
- **Purpose:** Core NSS backend implementation mapping VM/domain names to IPs from libvirt-managed dnsmasq lease data.
- **Important symbols/config:**
  - `LEASEDIR` fixed to `LOCALSTATEDIR "/lib/libvirt/dnsmasq/"`.
  - `findLease()` scans `.status` (and `.macs` under `LIBVIRT_NSS_GUEST`) and aggregates addresses.
  - NSS entrypoints: `NSS_NAME(gethostbyname|2|3|4)`.
  - `move_and_align()` + `LIBVIRT_ALIGN` handle packed caller buffer layout.
  - BSD compatibility path guarded by `WITH_BSD_NSS` (`nss_module_register`, `_nss_compat_getaddrinfo`).
- **Dependencies:** `libvirt_nss_leases.*`, optionally `libvirt_nss_macs.*`; libc resolver/netdb APIs; directory APIs; build-time feature macros.
- **Integration role:** Main bridge between NSS API and libvirt lease metadata, producing `hostent`/`gaih_addrtuple` results for libc name resolution.
- **Risks:**
  - Buffer packing logic is delicate; size/alignment bugs can corrupt returned structures.
  - `AF_UNSPEC` in `gethostbyname3` is forced to IPv4 only (documented tradeoff) and may surprise callers.
  - Directory-wide scan on each lookup can be expensive on systems with many networks/lease files.
- **Study notes:** Trace `findLease -> findLeases/findMACs -> address sort by expiry` to understand answer ordering and filtering semantics.

### `sources/virtualization-containers/libvirt/tools/nss/libvirt_nss.h`
- **Purpose:** Shared public/internal header for NSS module variants.
- **Important symbols/config:**
  - `NSS_NAME(s)` macro selects symbol prefix (`_nss_libvirt_*` vs `_nss_libvirt_guest_*`).
  - Fallback implementations for `g_autofree` and `g_steal_pointer`.
  - Prototypes for NSS entrypoints and BSD registration.
- **Dependencies:** `<nss.h>`, socket/netdb headers, logging header.
- **Integration role:** Keeps symbol naming and function signatures consistent across build variants.
- **Risks:** Macro-controlled naming means inconsistent compile flags can produce wrong exported ABI.
- **Study notes:** This file explains why same C source builds both normal and guest NSS plugins.

### `sources/virtualization-containers/libvirt/tools/nss/libvirt_nss.syms`
- **Purpose:** Export map for standard (non-guest) GNU NSS module.
- **Important symbols/config:** Exports `_nss_libvirt_gethostbyname_r`, `_gethostbyname2_r`, `_gethostbyname3_r`, `_gethostbyname4_r` only.
- **Dependencies:** Used by linker script flags from Meson.
- **Integration role:** Defines exact resolver entrypoints glibc will dlsym.
- **Risks:** ABI drift if header/macros and symbol map diverge.
- **Study notes:** Paired with `NSS_NAME` macro behavior in `libvirt_nss.h`.

### `sources/virtualization-containers/libvirt/tools/nss/libvirt_nss_bsd.syms`
- **Purpose:** Export map for BSD NSS module flavor.
- **Important symbols/config:** Exports only `nss_module_register`.
- **Dependencies:** `WITH_BSD_NSS` build path.
- **Integration role:** BSD systems use module registration table instead of glibc-style `_nss_*` symbol probing.
- **Risks:** If registration symbol is hidden, module is unloadable.
- **Study notes:** Complements BSD-specific method table in `libvirt_nss.c`.

### `sources/virtualization-containers/libvirt/tools/nss/libvirt_nss_leases.c`
- **Purpose:** JSON lease parser and address extractor from dnsmasq `.status` files.
- **Important symbols/config:**
  - `appendAddr()` parses numeric host IPs with `getaddrinfo`, deduplicates, stores family+expiry.
  - `findLeaseInJSON()` matches by hostname or MAC, enforces expiry, pulls `"ip-address"`.
  - `findLeases()` streaming parse with json-c tokener (`STRICT` + `VALIDATE_UTF8` flags).
- **Dependencies:** `json-c`, libc I/O (`open/read/close`), netdb/socket APIs, `leaseAddress` struct.
- **Integration role:** Data-plane parser called from core NSS logic per lease file.
- **Risks:**
  - Parser treats malformed JSON as hard failure for that lookup path.
  - Missing `"expiry-time"` is fatal in matched entries.
  - Fixed read chunk size (1024) is fine with tokener continuation but still per-call overhead.
- **Study notes:** The `found` flag is independent from `naddrs` (match may exist but no usable address).

### `sources/virtualization-containers/libvirt/tools/nss/libvirt_nss_leases.h`
- **Purpose:** Interface for lease parsing component.
- **Important symbols/config:** `leaseAddress` struct (`addr[16]`, `af`, `expirytime`) and `findLeases(...)` signature.
- **Dependencies:** `time_t`, `size_t`, `bool` use from included/system types.
- **Integration role:** Contract between `libvirt_nss.c` and lease parser.
- **Risks:** Struct layout assumptions (16-byte addr) tied to IPv4/IPv6 only.
- **Study notes:** No reverse lookup support; strictly forward name->IP data model.

### `sources/virtualization-containers/libvirt/tools/nss/libvirt_nss_log.c`
- **Purpose:** Lightweight debug/error logger for NSS modules.
- **Important symbols/config:**
  - `nssLog()` gated by `LIBVIRT_NSS_DEBUG` env var.
  - Preserves `errno`, prints file/function/line, appends strerror text for `NSS_ERROR`.
  - `nssLogPriorityToString()` maps enum to labels.
- **Dependencies:** stdio/stdarg/string/errno; uses `g_autofree` from shared header.
- **Integration role:** Central logging backend for `DEBUG`/`ERROR` macros.
- **Risks:** Logging to `stderr` from NSS path can be noisy in system contexts if env var enabled.
- **Study notes:** Error log includes saved errno at call time, useful for tracing parser/open failures.

### `sources/virtualization-containers/libvirt/tools/nss/libvirt_nss_log.h`
- **Purpose:** Logging API/macro definitions.
- **Important symbols/config:** `NSS_DEBUG`/`NSS_ERROR` enum, `DEBUG(...)`, `ERROR(...)`, `NSS_LOG_ENV_VAR`.
- **Dependencies:** None heavy; relies on C varargs format checking attribute.
- **Integration role:** Makes callsites concise and consistent across parser/core code.
- **Risks:** Macro use requires printf-style format correctness (compiler helps).
- **Study notes:** Env var name is part of operational debugging interface.

### `sources/virtualization-containers/libvirt/tools/nss/libvirt_nss_macs.c`
- **Purpose:** JSON parser for `.macs` files mapping domain names to MAC lists (guest variant support).
- **Important symbols/config:**
  - `findMACsFromJSON()` searches entries where `"domain"` matches requested name, collects `"macs"` array strings.
  - `findMACs()` streams JSON parsing using json-c tokener flags similar to lease parser.
- **Dependencies:** `json-c`, file I/O, memory allocation, shared logging.
- **Integration role:** Enables guest module to resolve by first obtaining MACs then matching leases by `"mac-address"`.
- **Risks:**
  - Partial allocation failures require cleanup; handled but complex.
  - Duplicate MACs are not explicitly deduplicated.
  - Strict parse errors can suppress resolution for affected network file.
- **Study notes:** Matching is case-insensitive for domain (`strcasecmp`) and exact for MAC string.

### `sources/virtualization-containers/libvirt/tools/nss/libvirt_nss_macs.h`
- **Purpose:** Header for MAC lookup helper.
- **Important symbols/config:** `findMACs(const char *file, const char *name, char ***macs, size_t *nmacs)`.
- **Dependencies:** basic type headers.
- **Integration role:** Imported only in guest-enabled build path.
- **Risks:** Caller owns returned string array; misuse can leak/free incorrectly.
- **Study notes:** API is append-oriented (`macs`/`nmacs` may already contain data).

### `sources/virtualization-containers/libvirt/tools/nss/meson.build`
- **Purpose:** Build orchestration for NSS shared modules (standard + guest) across GNU/BSD NSS flavors.
- **Important symbols/config:**
  - `WITH_BSD_NSS` toggles symbol files, `so` version (`1` BSD vs `2` non-BSD), and `name_prefix`.
  - Builds two static impl libs: `nss_libvirt_impl` and `nss_libvirt_guest_impl` (`-DLIBVIRT_NSS_GUEST` adds MAC parser).
  - Produces shared libs `nss_libvirt` and `nss_libvirt_guest` with `link_whole` and version-script link args when available.
- **Dependencies:** `json_c_dep`, `tools_dep`, linker flags (`libvirt_export_dynamic`, `coverage_flags`, `version_script_flags`).
- **Integration role:** Encodes packaging/ABI strategy and variant matrix used by system NSS loading.
- **Risks:**
  - Wrong symbol script selection breaks runtime discovery.
  - Name/version differences across BSD vs glibc can complicate distro packaging.
- **Study notes:** Build graph shows clean separation: core sources shared; guest adds MAC stage only.


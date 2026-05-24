# Research: sources/base-system/networkmanager/src/libnm-platform/wifi/nm-wifi-utils-nl80211.c

Source group: `group-004049-408677cb5f45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `nm-wifi-utils-nl80211.c`
**Purpose**
- Concrete `NMWifiUtils` backend using `nl80211`/generic netlink for modern Wi-Fi control and capability discovery.

**Important symbols/config**
- `NMWifiUtilsNl80211`: stores `nl_sock`, `genl_family_id`, `phy`, frequency table, WoWLAN support.
- Netlink flow helpers: `nl80211_alloc_msg()`, `nl80211_send_and_recv()`, callback trio `ack_handler`/`finish_handler`/`error_handler`.
- Capability parsing: `nl80211_wiphy_info_handler()` sets `_NM_WIFI_DEVICE_CAP_*`, scan support, cipher support, band support, WoWLAN support.
- Ops wired into vtable: mode/powersave/WoWLAN/freq/station/mesh/addressing indication.
- Constructor `nm_wifi_utils_nl80211_new()` validates driver support and rejects partial/broken capability reports.

**Dependencies**
- Linux `nl80211.h`, libnl-style message/attribute APIs via NM netlink wrappers.
- GLib/GObject and NM platform/log utilities.

**Integration role**
- Primary backend selected first by `nm_wifi_utils_new()`.
- Supplies richer capabilities (WoWLAN, station stats, supported iftypes/frequencies) than WEXT fallback.

**Risks**
- Uses numeric constants for critical protocol cmd/attrs (`98/99`, `179/180`) instead of named enums in this file; readability and future kernel enum drift risk.
- `GET_SCAN` dump-interrupt errors are intentionally tolerated; good for robustness but may hide transient scan-list churn issues.
- Signal quality conversion uses heuristic dBm clamp (`-90..-20`) and may not match all chipsets.
- Mesh channel setting indexes internal freq array; externally constrained elsewhere, but semantics are “index in supported freq list,” not raw RF channel number.

**Study notes**
- Good reference for how NM normalizes heterogeneous nl80211 attrs into stable internal capability flags.
- Watch constructor’s fail-fast checks to understand why NM falls back to WEXT.

---

## `nm-wifi-utils-nl80211.h`
**Purpose**
- Public/internal declaration surface for nl80211 backend type and constructor.

**Important symbols/config**
- GObject type macros for `NMWifiUtilsNl80211`.
- `nm_wifi_utils_nl80211_new(struct nl_sock *genl, guint16 genl_family_id, int ifindex)`.

**Dependencies**
- `nm-wifi-utils.h` base API.
- `nm-netlink.h` for `struct nl_sock`.

**Integration role**
- Enables factory (`nm_wifi_utils_new`) to instantiate nl80211 implementation.

**Risks**
- Minimal; mostly ABI/type declaration coupling.

**Study notes**
- Confirms nl80211 backend depends on pre-initialized generic-netlink context.

---

## `nm-wifi-utils-private.h`
**Purpose**
- Internal class/vtable contract for all Wi-Fi backends.

**Important symbols/config**
- `NMWifiUtilsClass` function pointers define backend operations:
  - mode, powersave, WoWLAN, freq selection, station stats, mesh ops, addressing hint.
- Base instance struct `NMWifiUtils` carries shared fields: `ifindex`, capability bitmask.

**Dependencies**
- Depends on public base header/types (`_NM80211Mode`, `_NMDeviceWifiCapabilities`, etc.).

**Integration role**
- Central polymorphism layer; both nl80211 and wext register implementations here.

**Risks**
- Optional methods must be null-checked by callers; behavior varies by backend support.
- API evolution risk: adding new ops requires coordinated backend updates.

**Study notes**
- This file is the key to understanding how backend-specific code stays hidden behind one API.

---

## `nm-wifi-utils-wext.c`
**Purpose**
- Legacy Wireless Extensions backend for devices/drivers lacking usable nl80211 support.

**Important symbols/config**
- `NMWifiUtilsWext`: stores ioctl socket fd, max quality template, static freq list.
- ioctl-based ops: mode (`SIOCGIWMODE`/`SIOCSIWMODE`), power save, freq, BSSID, bitrate, signal stats.
- `wext_qual_to_percent()` handles multiple driver quality encodings and noisy/invalid flag combinations.
- Capability discovery from `iw_range`: encryption flags, scan support, freq bands; assumes adhoc support.
- `nm_wifi_utils_wext_new()` validates WEXT version (`>=21`), scanning ability, and initializes capabilities.
- `nm_wifi_utils_wext_is_wifi()` probes `SIOCGIWNAME`.

**Dependencies**
- Linux WEXT headers (`linux/wireless.h`), socket/ioctl syscalls.
- GLib/GObject and NM logging/platform helpers.

**Integration role**
- Fallback backend when nl80211 init fails and `HAVE_WEXT` is enabled.

**Risks**
- WEXT is legacy/deprecated; driver behavior is inconsistent and often heuristic-driven.
- Signal/quality mapping may be inaccurate across chipsets; code already includes defensive fallbacks.
- Capability inference is partial (e.g., AP support not reliably detectable).

**Study notes**
- Useful for understanding backward-compatibility path and why NM prefers nl80211 first.
- Large amount of defensive logic reflects historical driver non-conformance.

---

## `nm-wifi-utils-wext.h`
**Purpose**
- Declarations for WEXT backend type, constructor, and Wi-Fi probe helper.

**Important symbols/config**
- GObject type macros for `NMWifiUtilsWext`.
- `nm_wifi_utils_wext_new(int ifindex, gboolean check_scan)`.
- `nm_wifi_utils_wext_is_wifi(const char *iface)`.

**Dependencies**
- Base `nm-wifi-utils.h`.

**Integration role**
- Conditional fallback surface used when `HAVE_WEXT` is compiled in.

**Risks**
- Compile-time feature gating means runtime behavior differs by build configuration.

**Study notes**
- Small header; mostly wiring for factory/probe logic in base module.

---

## `nm-wifi-utils.c`
**Purpose**
- Abstract base implementation and backend selection/orchestration.

**Important symbols/config**
- `nm_wifi_utils_new()`: tries nl80211 first, then WEXT fallback (`#if HAVE_WEXT`).
- Thin wrappers dispatch to backend vtable (`NMWifiUtilsClass`) for all operations.
- `nm_wifi_utils_is_wifi()`: sysfs `phy80211` check first; WEXT probe fallback if built.

**Dependencies**
- Private vtable header, nl80211 backend header, optional wext header.
- GLib/GObject base type.

**Integration role**
- Single entry point used by higher layers; isolates them from backend differences.

**Risks**
- Behavior/capabilities can vary significantly by chosen backend.
- Mesh channel wrapper enforces `channel <= 13`, which may constrain newer band/channel scenarios regardless of backend internals.

**Study notes**
- Start here to trace control flow into concrete backend implementations.

---

## `nm-wifi-utils.h`
**Purpose**
- Public API for Wi-Fi utility abstraction used by NM platform code.

**Important symbols/config**
- Type declaration and creation/probe APIs.
- Accessors and mutators for mode, freq, station stats, powersave, WoWLAN, mesh, and addressing-running hint.
- Documents output units: frequency MHz, rate Kbps, quality percent.

**Dependencies**
- NM base types and netlink forward declarations.

**Integration role**
- Stable consumer-facing contract above backend-specific implementations.

**Risks**
- API exposes features not uniformly supported by all backends; callers rely on base wrappers/default behaviors.

**Study notes**
- Pair with `nm-wifi-utils-private.h` to map public API calls to backend vtable methods.


# Research: sources/base-system/networkmanager/src/core/devices/nm-lldp-listener.h

Source group: `group-003949-fdcad64d1af0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/core/devices/nm-lldp-listener.c`

**Purpose**
- Implements an LLDP receive listener bound to one interface (`ifindex`) and maintains a deduplicated in-memory neighbor set.
- Converts `NMLldpNeighbor` objects into a stable `GVariant` shape (`aa{sv}`) for consumers.
- Emits change notifications via a callback, with rate limiting to avoid excessive updates.

**Important symbols / configuration**
- `NMLldpListener` state: `lldp_rx`, `lldp_neighbors` hash, cached `variant`, callback fields, and rate-limit state (`ratelimit_source`, `ratelimit_next_nsec`).
- Limits/timing: `MAX_NEIGHBORS = 128`, `MIN_UPDATE_INTERVAL_NSEC = 2s`.
- Identity and dedupe:
  - Hash/equality based on LLDP ID (`nm_lldp_neighbor_get_id`, `nm_lldp_neighbor_id_hash/cmp`).
  - Content equality compares raw TLV payload bytes (`lldp_neighbor_equal`), so same ID with changed payload triggers update.
- Serialization path:
  - `lldp_neighbor_to_variant()` builds base attrs (`raw`, chassis/port type+id, destination, system fields).
  - Parses selected TLVs: management address, IEEE 802.1 VLAN/PVID/PPVID, IEEE 802.3 MAC/PHY + PoE + max frame size, IANA MUD URL.
- Test helper: `nmtst_lldp_parse_from_raw()` parses one raw frame into the same variant format without live listener lifecycle.

**Dependencies**
- LLDP engine: `libnm-lldp/nm-lldp-rx.h` (`nm_lldp_rx_*`, `nm_lldp_neighbor_*`).
- GLib core types and containers (`GHashTable`, `GVariant`, `GSource`).
- NM utility layers: logging, time, endian/unaligned reads, address/string formatting (`nm_utils_*`, `nm_inet_ntop_dup`, `unaligned_read_be*`).

**Integration role**
- Sits between low-level LLDP frame processing and higher-level device state publication.
- `nm_lldp_listener_new()` wires callback into RX engine and starts capture; `nm_lldp_listener_get_neighbors()` gives consumers a cached, sorted snapshot.
- `process_lldp_neighbor()` handles add/update/remove events and schedules deferred notification.

**Risks / edge cases**
- Only a subset of vendor/private TLVs are surfaced; unknown/private content is dropped silently.
- Fallback stringification for unsupported/invalid chassis/port IDs is hex and explicitly “not stable” API-wise.
- Rate-limited notifications can temporarily hide bursty intermediate states (eventual consistency, not per-event delivery).
- Parsing is defensive on lengths, but malformed TLVs are mostly skipped; observability of parse failures is limited.

**Study notes**
- Good reference for robust TLV parsing patterns: strict bounds checks first, then typed extraction.
- Caching strategy: neighbor-level cached variant + listener-level cached array variant, both invalidated on data change.
- Sorting (`nm_utils_hash_keys_to_array` + ID comparator) ensures deterministic neighbor order for consumers/tests.

---

## `sources/base-system/networkmanager/src/core/devices/nm-lldp-listener.h`

**Purpose**
- Public interface for creating/destroying an LLDP listener and reading current neighbors.
- Declares notification callback type used by listener clients.

**Important symbols**
- `NMLldpListenerNotify`: callback signature `(NMLldpListener *self, gpointer user_data)`.
- Lifecycle/API:
  - `nm_lldp_listener_new(...)`
  - `nm_lldp_listener_destroy(...)`
  - `nm_lldp_listener_get_ifindex(...)`
  - `nm_lldp_listener_get_neighbors(...)`
- Test utility declaration: `nmtst_lldp_parse_from_raw(...)`.

**Dependencies / integration role**
- Minimal header surface intended for device-core users that need LLDP neighbor snapshots as `GVariant`.
- Pairs with `.c` implementation that handles actual RX, parsing, dedupe, and caching.

**Risks / study notes**
- Header exposes opaque listener behavior through `GVariant`; consumers must know expected `aa{sv}` schema from constants/docs elsewhere.
- Test helper in public header suggests cross-module test usage; worth checking where it is consumed to understand compatibility expectations.


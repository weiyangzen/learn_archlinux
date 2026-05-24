## `sources/base-system/iwd/linux/nl80211.h` (chunk `00002-of-00002`)

### Purpose
This chunk defines a large part of the **nl80211 UAPI contract** for advanced Wi‑Fi features: capability advertisement, scan behavior, NAN, FTM/PMSR ranging, DFS/radar, FILS/6 GHz discovery, SAR limits, MBSSID/EMA AP config, and AP settings flags. It is mostly enums/bitmasks/attribute IDs used in netlink messages.

### Important symbols and configuration surfaces
- `enum nl80211_feature_flags`: base 32-bit feature bitmap (e.g., random MAC scan, TDLS channel switch, dynamic SMPS, WMM admission).
- `enum nl80211_ext_feature_index`: extensible feature index space (`NUM_NL80211_EXT_FEATURES`) for many modern capabilities (SAE/FILS offload, DFS offload, OCV, AQL, beacon protection, secure RTT/LTF, BSS color, puncturing, secure NAN, etc.).
- Scan controls: `enum nl80211_scan_flags` with behavioral flags and exclusivity rules (`LOW_SPAN`/`LOW_POWER`/`HIGH_ACCURACY` are mutually exclusive).
- DFS/radar lifecycle: `nl80211_radar_event`, `nl80211_dfs_state`.
- Vendor command plumbing: `NL80211_VENDOR_ID_IS_LINUX`, `struct nl80211_vendor_cmd_info`.
- NAN model: function types/attrs, SRF attrs, match attrs, termination reasons, service ID constants.
- FTM/PMSR model: capability, request, response, failure-reason enums; responder stats; preamble selection.
- 11ax/11be-era tuning: OBSS PD attrs, BSS color attrs, FILS discovery attrs, unsolicited broadcast probe response attrs, SAE PWE mechanism.
- Regulatory/power/AP config:
  - SAR: `nl80211_sar_*` attrs/spec attrs.
  - MBSSID/EMA: `nl80211_mbssid_config_attributes`.
  - AP settings flags: `nl80211_ap_settings_flags`.

### Dependencies
- Depends on nl80211/netlink attribute conventions and Linux UAPI integer types (`__u8`, `__u32`, `__s64`, etc.).
- References enums/attrs declared elsewhere in the same header (e.g., `nl80211_band`, `nl80211_chan_width`, `nl80211_rate_info`, top-level `NL80211_ATTR_*` keys).
- Consumed by kernel cfg80211/mac80211 side and userspace wireless managers (e.g., iwd/hostapd/wpa_supplicant class tooling).

### Integration role
- Serves as a **stable ABI schema**: userspace builds netlink requests/events using these IDs; kernel/driver advertises capabilities and parses policy by the same IDs.
- Enables feature-gated behavior: userspace must probe feature/ext-feature bits before setting related flags/attrs.
- Encodes nested attribute layouts for complex flows (NAN and PMSR), not just simple toggles.

### Risks and gotchas
- Capability mismatch risk: sending unsupported flags/attrs causes failures or undefined behavior in practice.
- Bitmask/index confusion: base features are bit values; ext features are indices in a separate bitmap.
- Strict semantic constraints: mutually exclusive flags, required/optional attr combinations, unit semantics (TU, kHz, 0.25 dBm, ps, mm).
- ABI evolution sensitivity: new enum values must be appended before `*_MAX`/`NUM_*`; reordering breaks compatibility.
- Chunk begins mid-comment, so some nearby context is truncated in this excerpt.

### Study notes
- Read this chunk by domains: `feature bits -> scan -> DFS -> NAN -> PMSR/FTM -> 6GHz/FILS -> SAR/MBSSID/AP`.
- Track “capability advert” enums separately from “request/response attribute” enums.
- Build a quick mapping table of each request flag to its prerequisite feature/ext-feature bit; this prevents invalid netlink compositions.

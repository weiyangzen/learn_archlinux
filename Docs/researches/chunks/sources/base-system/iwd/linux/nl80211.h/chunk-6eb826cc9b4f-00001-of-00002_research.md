## `sources/base-system/iwd/linux/nl80211.h` (Chunk `00001/00002`)

### Purpose
`nl80211.h` is the Linux userspace UAPI contract for Wi‑Fi control via Generic Netlink (`NL80211_GENL_NAME`).  
This chunk defines protocol vocabulary: command IDs, attribute IDs, capability bits, and many related enums/structs used between userspace (e.g., iwd/wpa_supplicant/hostapd) and kernel wireless stack (`cfg80211`/drivers).

### Important symbols/configuration
- **Family/multicast names**
  - `NL80211_GENL_NAME`
  - multicast groups: `config`, `scan`, `regulatory`, `mlme`, `vendor`, `nan`, `testmode`
- **Core ABI enums**
  - `enum nl80211_commands`: very large command surface (`CONNECT`, `START_AP`, `TRIGGER_SCAN`, `FRAME`, `SET_TID_CONFIG`, `START_NAN`, `EXTERNAL_AUTH`, MLO link ops, etc.)
  - `enum nl80211_attrs`: attribute namespace for all commands/events (station, keying, scanning, regulatory, power, QoS, NAN, FILS, SAE, MLO, timestamps, etc.)
- **Compatibility/ABI guards**
  - Many `#define X X` feature defines for userspace `#ifdef`
  - alias defines for deprecated names and source-level compatibility
  - explicit comments: **do not reorder enum members** (ABI-stable numbering)
- **Protocol constants**
  - capability lengths (`NL80211_HT_CAPABILITY_LEN`, `...HE...`, `...EHT...`)
  - key layout offsets (`NL80211_TKIP_DATA_OFFSET_*`)
  - limits (`NL80211_MAX_SUPP_RATES`, `NL80211_MAX_NR_AKM_SUITES` obsolete note)
- **Major typed subspaces in this chunk**
  - interface/station/mesh: `nl80211_iftype`, `nl80211_sta_flags`, mesh config/setup/peer state enums
  - rate/channel/band: `nl80211_rate_info`, RU/GI/LTF enums, `nl80211_chan_width`, `nl80211_band*`
  - regulatory: `nl80211_frequency_attr`, reg initiator/type/rule flags, DFS regions
  - power/quality/offload: PS, CQM, WoWLAN triggers/TCP wake, coalesce rules
  - security/auth: auth types, key attrs/types/modes, PMK/PMKSA/FILS/SAE related attrs
  - emerging features: 6 GHz/HE/EHT, MBSSID, MLO (`MLO_LINK_ID`, `MLO_LINKS`, `MLD_ADDR`)

### Dependencies
- Direct include: `#include <linux/types.h>`
- Semantic dependency on kernel wireless implementation (`cfg80211`/drivers) honoring these IDs and attribute formats.
- Userspace netlink code must use this exact numbering/packing (`__attribute__((packed))` on several structs).

### Integration role
- Acts as the shared schema between iwd and kernel for all Wi‑Fi lifecycle flows:
  - device/interface discovery and setup
  - scanning/association/roaming/authentication
  - AP/mesh/NAN/P2P operation
  - key management/offloads
  - telemetry/events (station stats, CQM, radar, channel switch, frame TX/RX status)

### Risks and pitfalls
- **ABI fragility:** enum order is protocol ABI; accidental reorder/reuse breaks compatibility.
- **Version skew:** userspace built with newer header may send attrs/commands unsupported by running kernel.
- **Alias/deprecation traps:** old/new names coexist; wrong assumptions can cause subtle behavior mismatch.
- **State-machine complexity:** many commands are dual request/event; socket ownership and async events require strict handling.
- **Security/regulatory sensitivity:** misuse of keying, MFP, DFS/regdom attrs can cause failures or noncompliance.
- **Chunk is partial:** file continues beyond `NL80211_FEATURE_AP_M...`; full feature-flag set and later definitions are not visible here.

### Study notes
- Learn this header by **domains**, not linearly:
  1. commands (`nl80211_commands`)
  2. shared attrs (`nl80211_attrs`)
  3. per-domain nested attrs/enums (scan, station, mesh, regulatory, security)
- Build a command→required attrs cheat sheet for commonly used flows (`CONNECT`, `START_AP`, `TRIGGER_SCAN`, `FRAME`, `SET_KEY`).
- Pay extra attention to modern additions: **MLO**, **HE/EHT**, **offload flags**, and **socket ownership semantics**.

# Research: sources/base-system/bluez/mesh/net-keys.c

## Purpose
Manages network/friend key material, packet encrypt/decrypt lookup, and secure/private beacon compose/verify plus adaptive beacon scheduling.

## Important Symbols
- `struct net_key`: keyset material (`nid`, enc/prv keys, snb/pvt keys, net_id), beacon state, refs.
- `net_key_add()` / `net_key_frnd_add()` / `net_key_unref()`: key lifecycle.
- `net_key_decrypt()` / `net_key_encrypt()`: network PDU crypt operations with packet-level cache.
- `net_key_beacon()`: validates incoming SNB/MPB and returns matching key ID + IV/KR/IVU flags.
- `net_key_beacon_refresh()`: composes outgoing beacon frames and schedules send.
- `net_key_beacon_enable/disable()`: reference-counted beacon mode toggles (S/N private and secure).

## Dependencies
- Crypto primitives (`k2`, `k3`, `nkbk`, `nkpk`, beacon CMAC, AES-CCM).
- Mesh IO send path for beacon advertisements.
- `net_local_beacon()` callback into network layer for local propagation.

## Integration Role
- Supplies key IDs used by `net.c` for TX key selection, RX decryption matching, key refresh, and IV update signaling.

## Risks / Observations
- Global decrypt cache (`cache_pkt/cache_plain`) is process-shared; assumes single-threaded event model.
- Beacon cache suppression (`BEACON_CACHE_MAX` define exists, but queue pruning behavior is not explicit here).
- Adaptive beacon interval logic is non-trivial; tuning mistakes can affect spec compliance and network visibility.

## Study Notes
- Private beacon auth is tested against all known keys using `pvt_key` decrypt check.
- MPB refresh timer (`mpb_to`) supports periodic random payload refresh independent of beacon transmit cadence.

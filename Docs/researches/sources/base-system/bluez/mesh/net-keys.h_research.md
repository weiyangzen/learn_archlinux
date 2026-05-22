# Research: sources/base-system/bluez/mesh/net-keys.h

## Purpose
Header for net key and beacon management interfaces/constants.

## Important Symbols
- Beacon constants: `BEACON_TYPE_SNB`, `BEACON_TYPE_MPB`, `BEACON_LEN_*`, `KEY_REFRESH`, `IV_INDEX_UPDATE`.
- Lifecycle APIs: `net_key_add`, `net_key_frnd_add`, `net_key_unref`, `net_key_cleanup`.
- Crypto path APIs: `net_key_decrypt`, `net_key_encrypt`, `net_key_network_id`.
- Beacon APIs: `net_key_beacon`, `net_key_snb_check`, `net_key_beacon_seen`, `net_key_beacon_refresh`, `net_key_beacon_enable/disable`.

## Dependencies
- Expects mesh core types and standard integer/bool types from including context.

## Integration Role
- Used mainly by `net.c` and related key refresh/beacon logic.

## Risks / Observations
- API is stateful/global; callers rely on implicit singleton key store behavior.

## Study Notes
- `NET_MPB_REFRESH_DEFAULT` sets default private beacon refresh interval behavior.

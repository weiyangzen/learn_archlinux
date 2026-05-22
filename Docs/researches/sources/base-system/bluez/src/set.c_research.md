# Research: sources/base-system/bluez/src/set.c

## Purpose
Implements experimental CSIP-style Device Set object (`org.bluez.DeviceSet1`) management: grouping devices by SIRK, publishing D-Bus properties, and assisting coordinated LE connection attempts.

## Important symbols/config
- Core struct: `struct btd_device_set` with adapter/path/SIRK/size/autoconnect/device queue.
- D-Bus interface methods: `Connect`/`Disconnect` placeholders (`TODO` stubs).
- D-Bus properties: `Adapter`, `AutoConnect`, `Devices`, `Size`.
- Set management APIs: `btd_set_add_device`, `btd_set_remove_device`, `btd_set_get_path`.
- Matching helpers: `set_find`, `foreach_rsi` using `BT_AD_CSIP_RSI` and `bt_crypto_sih`.

## Dependencies
- BlueZ device/adapter/dbus integration.
- Shared queue/crypto/AD/GATT DB helpers.

## Integration role
Tracks coordinated sets and opportunistically links new devices using RSI matching; exposes set topology via D-Bus.

## Risks
- Connect/Disconnect method bodies are unimplemented, so interface is partially functional.
- RSI-driven matching and GATT DB reuse are sensitive to advertisement correctness and database compatibility assumptions.

## Study notes
- If encrypted SIRK key is present, `bt_crypto_sef` decrypts before matching.
- Empty set removal triggers D-Bus interface unregistration and set object destruction.

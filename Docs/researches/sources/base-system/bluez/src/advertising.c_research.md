# Research: sources/base-system/bluez/src/advertising.c

## Purpose
Implements LE advertising manager (`org.bluez.LEAdvertisingManager1`) and per-client advertisement ingestion from `org.bluez.LEAdvertisement1`; translates D-Bus properties into kernel mgmt advertising commands (legacy and extended).

## Important symbols/config
- Manager/client structures: `btd_adv_manager`, `btd_adv_client`.
- Registration methods: `RegisterAdvertisement`, `UnregisterAdvertisement`.
- Property parser table `parsers[]` maps D-Bus fields (`Type`, UUID lists, manufacturer/service data, `Includes`, `LocalName`, intervals, `TxPower`, etc.) to validators.
- Packet generation: `generate_adv_data`, `generate_scan_rsp`, `get_adv_flags`, `calc_max_adv_len`.
- Kernel paths:
  - Legacy: `MGMT_OP_ADD_ADVERTISING`
  - Extended: `MGMT_OP_ADD_EXT_ADV_PARAMS` + `MGMT_OP_ADD_EXT_ADV_DATA`
- Capability exposure: supported includes, secondary PHYs, features, tx-power/min-max via `SupportedCapabilities`.
- Security-ish data handling: RSI validation/generation using CSIS SIRK via `bt_crypto_*`.

## Dependencies
- Adapter/btd options, mgmt shared API, `bt_ad` builder utilities, `timeout`, queue management, dbus-common dict helpers.

## Integration role
- Accepts third-party advertisement objects and keeps kernel programming synchronized with runtime property changes.
- Emits manager property changes (`ActiveInstances`, `SupportedInstances`, etc.) for clients observing capacity/status.

## Risks
- Large parser surface with many optional fields; malformed property combinations can fail late at refresh time.
- Interval conversion (`ms / 0.625`) and range checks rely on correct units and implicit float-to-int behavior.
- Extended vs legacy branching depends on kernel feature detection; behavior differs materially and needs separate test coverage.

## Study notes
- Compare `parse_advertisement` validation constraints against Bluetooth spec assumptions in comments.
- Verify cleanup paths for partially registered clients (`client->reg`, `add_adv_id`, disconnect watchers).

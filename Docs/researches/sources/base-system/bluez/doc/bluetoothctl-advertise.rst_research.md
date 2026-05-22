# Research: sources/base-system/bluez/doc/bluetoothctl-advertise.rst

- Purpose: Comprehensive command reference for `bluetoothctl` advertising submenu (LE advertising + scan response configuration).
- Important symbols/config: Commands include `uuids`, `solicit`, `service`, `manufacturer`, `data`, `sr-*` variants, `discoverable`, `discoverable-timeout`, `tx-power`, `name`, `appearance`, `duration`, `timeout`, `secondary`, `rsi`, `interval`, `clear`.
- Dependencies: Primarily `org.bluez.LEAdvertisement(5)` and `org.bluez.LEAdvertisingManager(5)` properties/methods; constrained by controller payload limits and PHY capabilities.
- Integration role: Main interactive surface for composing advertising payloads, scan response payloads, discoverability behavior, and timing/PHY knobs.
- Risks: Payload oversizing leads to registration failures (`Too much data` / `Failed to register advertisement`); mixed settings (discoverable vs limited timeout) can produce surprising flags.
- Study notes: Distinguish primary AD fields from scan response (`sr-*`); use `clear` deliberately when modifying live configurations.

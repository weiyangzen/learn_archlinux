# Research: sources/base-system/bluez/doc/org.bluez.LEAdvertisingManager.rst

## Purpose
Documents `org.bluez.LEAdvertisingManager1` for registration and capability discovery of LE advertising instances.

## Important symbols/config
- Methods: `RegisterAdvertisement(advertisement, options)`, `UnregisterAdvertisement(advertisement)`.
- Key errors: `InvalidArguments`, `AlreadyExists`, `InvalidLength`, `NotPermitted`.
- Properties: `ActiveInstances`, `SupportedInstances`, `SupportedIncludes`, `SupportedSecondaryChannels`, `SupportedCapabilities`, optional `SupportedFeatures` (`CanSetTxPower`, `HardwareOffload`).

## Dependencies and relations
- Expects client objects implementing `LEAdvertisement1`.

## Integration role
Admission-control and capability broker for advertisement publishing.

## Risks and edge cases
- Instance exhaustion and length limits are common operational failures.
- Feature availability differs across controllers/platforms.

## Study notes
- Probe capabilities first and synthesize advertisement content accordingly.

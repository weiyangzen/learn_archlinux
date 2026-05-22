# Research: sources/base-system/bluez/src/bluetooth.conf

## Purpose
System bus policy file granting D-Bus permissions required by `bluetoothd` (`org.bluez`) and selected client interfaces.

## Important symbols/config
- `policy user="root"` allows owning/sending to `org.bluez` plus specific interfaces:
  - `org.bluez.AdvertisementMonitor1`
  - `org.bluez.Agent1`
  - `org.bluez.MediaEndpoint1`
  - `org.bluez.MediaPlayer1`
  - `org.bluez.Profile1`
  - `org.bluez.GattCharacteristic1`
  - `org.bluez.GattDescriptor1`
  - `org.bluez.LEAdvertisement1`
  - standard ObjectManager/Properties and MPRIS player interface.
- `policy context="default"` allows send destination `org.bluez`.

## Dependencies
- Depends on system D-Bus daemon consuming this XML policy.

## Integration role
- Security boundary that enables BlueZ daemon and clients to exchange required method calls/signals.

## Risks
- Missing interface entries can break runtime features silently.
- Overly broad destination allowance for default context is intentional but should be reviewed with overall bus policy posture.

## Study notes
- Compare against enabled BlueZ features/plugins to verify least-privilege fit.

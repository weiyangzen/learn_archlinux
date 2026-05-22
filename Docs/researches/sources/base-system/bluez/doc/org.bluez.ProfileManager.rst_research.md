# File Research: sources/base-system/bluez/doc/org.bluez.ProfileManager.rst

## Purpose
Documents `org.bluez.ProfileManager1` profile registration API for built-in and vendor-defined Bluetooth profiles.

## Important Symbols / Config
- Methods: `RegisterProfile(profile, uuid, options)`, `UnregisterProfile(profile)`.
- Built-in UUID defaults listed for HFP/HSP AG/HS (channels, versions, features, auth defaults).
- Rich `options` dictionary: `Role`, `Channel`, `PSM`, auth/authorization flags, `AutoConnect`, `ServiceRecord`, SDP `Version`/`Features`.

## Dependencies
- Depends on client-implemented `org.bluez.Profile1` object.
- Integrates with SDP publication and RFCOMM/L2CAP binding layers.

## Integration Role
Main extension point for custom profile daemons to bind transport and SDP behavior into bluetoothd.

## Risks
- Wrong defaults or conflicting channel/PSM values can produce hard-to-debug connection failures.
- Security posture depends on `RequireAuthentication`/`RequireAuthorization` choices.

## Study Notes
- For vendor UUIDs, options are mandatory because no defaults are applied.

# Research: sources/base-system/bluez/mesh/bluetooth-mesh.conf

## Purpose
D-Bus system-bus policy fragment for `org.bluez.mesh` service.

## Important symbols/config
- Root policy allows `user="root"` to own/send to `org.bluez.mesh`.
- Explicitly allows send to interfaces:
- `org.bluez.mesh.Application1`
- `org.bluez.mesh.Element1`
- `org.bluez.mesh.ProvisionAgent1`
- `org.bluez.mesh.Provisioner1`
- Default context can send to destination `org.bluez.mesh`.

## Dependencies
- Loaded by system D-Bus daemon policy chain.

## Integration role
Security gate enabling app<->daemon messaging for mesh object model.

## Risks
- Misconfiguration blocks mesh daemon registration or application RPC.

## Study notes
Cross-check with interface names declared in mesh D-Bus registration files.

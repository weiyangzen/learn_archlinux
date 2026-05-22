# Research: sources/base-system/bluez/test/test-join

## Purpose
Focused Bluetooth Mesh join/attach sample with one element and OnOff server model.

## Important symbols/config
- Mesh interfaces: `Network1`, `Node1`, `Application1`, `Element1`.
- `Application` exposes app metadata and provisioning agent via `GetManagedObjects`.
- `Element` routes incoming messages to registered models.
- `OnOffServer` handles Generic OnOff opcodes and supports timed publication via `PubTimer`.
- `main()` calls `mesh_net.Join(...)`, then `JoinComplete` triggers `Attach`.

## Dependencies
- `dbus`, `dbus.service`, GLib mainloop, `numpy`, `struct`, local `agent` module.

## Integration role
Introductory mesh-node test, simpler than `test-mesh`, for provisioning and basic model messaging.

## Risks
- Uses sample/static assumptions and thread timers; race risks possible.
- Limited validation and minimal menu/control tooling.

## Study notes
Good stepping stone before studying the larger interactive `test-mesh` framework.

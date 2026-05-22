# Research: sources/base-system/bluez/doc/org.bluez.Adapter.rst

## Purpose
Documents `org.bluez.Adapter1`, the primary per-controller D-Bus API for discovery, adapter mode control, and local adapter metadata.

## Important symbols/config
- Methods: `StartDiscovery`, `StopDiscovery`, `RemoveDevice`, `SetDiscoveryFilter`, `GetDiscoveryFilters`, experimental `ConnectDevice`.
- Discovery filter keys include `UUIDs`, `RSSI`, `Pathloss`, `Transport`, `DuplicateData`, `Discoverable`, `Pattern`, `AutoConnect`.
- Key properties: `Powered`, `PowerState` (experimental), `Connectable`, `Discoverable`, `Pairable`, timeouts, `Discovering`, `UUIDs`, `Roles`, `ExperimentalFeatures`, manufacturer/version.
- Object path shape: `[prefix]/{hci0,hci1,...}`.

## Dependencies and relations
- Discovery operations create/update `org.bluez.Device1` objects.
- Uses global adapter policy; multi-client discovery sessions are merged by daemon.
- Consumed by CLI tools (`bluetoothctl`, scan helper).

## Integration role
Acts as top-level control surface for each adapter, mediating scanning behavior and adapter-wide policy visible to all clients.

## Risks and edge cases
- Discovery is shared across clients; stop only releases one session.
- Filter merge across clients means each client must post-filter updates.
- `Connectable`/`Discoverable` interactions are non-reversible automatically.
- Some properties/methods are experimental or controller-dependent.

## Study notes
- Model discovery as reference-counted shared resource.
- Validate feature support before using experimental controls.

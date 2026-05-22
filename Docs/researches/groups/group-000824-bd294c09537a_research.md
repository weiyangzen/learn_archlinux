# Group Research Trace: group-000824-bd294c09537a

## Scope summary
This group covers BlueZ test utilities under `sources/base-system/bluez/test`, mainly Python D-Bus scripts for adapter/device management, discovery, GATT client/server, media endpoints/players, OBEX clients/agents (OPP/FTP/MAP/PBAP), PAN/HFP profile tests, and Bluetooth Mesh join/runtime tools. It also includes SDP XML service-record templates and a DTD schema.

## Cross-cutting observations
- Common architectural pattern: local D-Bus objects exported with `dbus.service.Object` + `ObjectManager.GetManagedObjects()`.
- Heavy use of GLib main loop and async callback/signal handling.
- Many scripts are intentionally test-grade: static sample values, broad exception handling, interactive input, and legacy API compatibility.
- `bluezutils.py` is the key dependency utility reused across most scripts.

## Per-file research docs written
- `Docs/researches/sources/base-system/bluez/test/agent.py_research.md`
- `Docs/researches/sources/base-system/bluez/test/bluezutils.py_research.md`
- `Docs/researches/sources/base-system/bluez/test/dbusdef.py_research.md`
- `Docs/researches/sources/base-system/bluez/test/example-adv-monitor_research.md`
- `Docs/researches/sources/base-system/bluez/test/example-advertisement_research.md`
- `Docs/researches/sources/base-system/bluez/test/example-battery-provider_research.md`
- `Docs/researches/sources/base-system/bluez/test/example-endpoint_research.md`
- `Docs/researches/sources/base-system/bluez/test/example-gatt-client_research.md`
- `Docs/researches/sources/base-system/bluez/test/example-gatt-server_research.md`
- `Docs/researches/sources/base-system/bluez/test/example-player_research.md`
- `Docs/researches/sources/base-system/bluez/test/exchange-business-cards_research.md`
- `Docs/researches/sources/base-system/bluez/test/ftp-client_research.md`
- `Docs/researches/sources/base-system/bluez/test/get-managed-objects_research.md`
- `Docs/researches/sources/base-system/bluez/test/get-obex-capabilities_research.md`
- `Docs/researches/sources/base-system/bluez/test/list-devices_research.md`
- `Docs/researches/sources/base-system/bluez/test/list-folders_research.md`
- `Docs/researches/sources/base-system/bluez/test/map-client_research.md`
- `Docs/researches/sources/base-system/bluez/test/monitor-bluetooth_research.md`
- `Docs/researches/sources/base-system/bluez/test/opp-client_research.md`
- `Docs/researches/sources/base-system/bluez/test/pbap-client_research.md`
- `Docs/researches/sources/base-system/bluez/test/service-did.xml_research.md`
- `Docs/researches/sources/base-system/bluez/test/service-ftp.xml_research.md`
- `Docs/researches/sources/base-system/bluez/test/service-opp.xml_research.md`
- `Docs/researches/sources/base-system/bluez/test/service-record.dtd_research.md`
- `Docs/researches/sources/base-system/bluez/test/service-spp.xml_research.md`
- `Docs/researches/sources/base-system/bluez/test/simple-agent_research.md`
- `Docs/researches/sources/base-system/bluez/test/simple-asha_research.md`
- `Docs/researches/sources/base-system/bluez/test/simple-endpoint_research.md`
- `Docs/researches/sources/base-system/bluez/test/simple-obex-agent_research.md`
- `Docs/researches/sources/base-system/bluez/test/simple-player_research.md`
- `Docs/researches/sources/base-system/bluez/test/test-adapter_research.md`
- `Docs/researches/sources/base-system/bluez/test/test-device_research.md`
- `Docs/researches/sources/base-system/bluez/test/test-discovery_research.md`
- `Docs/researches/sources/base-system/bluez/test/test-gatt-profile_research.md`
- `Docs/researches/sources/base-system/bluez/test/test-hfp_research.md`
- `Docs/researches/sources/base-system/bluez/test/test-join_research.md`
- `Docs/researches/sources/base-system/bluez/test/test-manager_research.md`
- `Docs/researches/sources/base-system/bluez/test/test-mesh_research.md`
- `Docs/researches/sources/base-system/bluez/test/test-nap_research.md`
- `Docs/researches/sources/base-system/bluez/test/test-network_research.md`
- `Docs/researches/sources/base-system/bluez/test/test-profile_research.md`

# Research: sources/base-system/bluez/test/agent.py

## Purpose
Implements a Bluetooth Mesh provisioning agent (`org.bluez.mesh.ProvisionAgent1`) used by mesh test apps to satisfy OOB/authentication callbacks during join/provision flows.

## Important Symbols / Config
- `AGENT_IFACE`, `AGENT_PATH`: exported D-Bus interface and object path.
- `Agent.get_properties()`: advertises capabilities (`out-numeric`, `static-oob`) and OOB info.
- Methods: `DisplayNumeric`, `PromptNumeric`, `PrivateKey`, `PromptStatic`, `Cancel`.
- `PrivateKey()` returns spec sample keypair (explicitly marked DO-NOT-USE).

## Dependencies
- `dbus`, `dbus.service` for service export.
- `numpy` for random static OOB bytes.
- Optional `termcolor` for CLI emphasis.

## Integration Role
- Imported by `test-join` and optionally `test-mesh` as provisioning agent backend.
- Supplies local object for `Application.GetManagedObjects()` in mesh examples.

## Risks / Caveats
- Includes hardcoded sample cryptographic material; unsafe outside testing.
- Busy/simple interactive behavior; no secure key persistence.
- Requires `numpy` runtime; missing dependency breaks static-OOB path.

## Study Notes
Good reference for expected mesh provisioning callback signatures and value types (`u`, `ay`, etc.) in Python D-Bus.

# File Research: sources/base-system/bluez/doc/settings-storage.txt

## Purpose
Comprehensive reference for BlueZ persistent storage layout and INI schema under `/var/lib/bluetooth` (or configured state directory).

## Important Symbols / Config
- Directory model: adapter root contains `settings`, `attributes`, `admin_policy_settings`, `cache/`, and per-device subdirectories (`info`, `attributes`, `ccc`).
- `addresses` file supports static address assignment for adapters without pre-allocated addresses.
- Detailed section schemas: adapter general settings, identity key, GATT attributes, admin allowlist, CCC persistence, cache-record serialization, device `info` key material and connection params.
- Service-changed state fields include `CCC_LE` and `CCC_BR/EDR`.

## Dependencies
- Consumed by `bluetoothd`; direct out-of-band edits are discouraged in document text.
- Systemd `StateDirectory` can relocate storage root.

## Integration Role
Authoritative data-contract for persistence and migration tooling around BlueZ state.

## Risks
- Manual edits can corrupt device trust/keys/attribute caches.
- Inconsistent serialization parsing (`Attributes`/`Endpoints`) can break restore logic.

## Study Notes
- Essential reference before writing backup/restore, forensic, or migration scripts.

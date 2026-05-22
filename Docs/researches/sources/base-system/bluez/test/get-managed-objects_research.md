**Purpose**
Dumps the full BlueZ object tree and interface/property map from `ObjectManager.GetManagedObjects()`.

**Important Symbols / Config**
- Filters out introspection/property helper interfaces during display.
- Prints each object path then interfaces and key/value properties.

**Dependencies**
- `dbus` system bus.

**Integration Role**
General diagnostics script to inspect runtime BlueZ state for adapters, devices, services, profiles, and test objects.

**Risks**
- Raw property dump can expose sensitive metadata in shared logs.
- No pagination or filtering for large object trees.

**Study Notes**
Baseline utility used to verify object existence/path assumptions before running more specialized scripts.

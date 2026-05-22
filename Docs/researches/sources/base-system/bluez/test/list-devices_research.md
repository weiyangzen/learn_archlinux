**Purpose**
Enumerates adapters and their child `Device1` objects with formatted key properties and UUID simplification.

**Important Symbols / Config**
- `extract_uuids()` condenses Bluetooth base UUIDs to short hex forms.
- Prints adapter properties, then each associated device block.
- Special formatting for `Class`, `Vendor`, `Product`, `Version` as hex.

**Dependencies**
- `dbus` system bus `ObjectManager` snapshot.

**Integration Role**
Human-readable inventory tool for local Bluetooth topology.

**Risks**
- `all_devices` is a generator consumed progressively; coupling with adapter iteration can be subtle.
- No filtering options for large fleets.

**Study Notes**
Demonstrates adapter->device association by path prefix and `Adapter` property.

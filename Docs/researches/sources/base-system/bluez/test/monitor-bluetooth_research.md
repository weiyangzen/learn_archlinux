**Purpose**
Live monitor for adapter/device add/remove and property change events emitted by BlueZ ObjectManager/Properties.

**Important Symbols / Config**
- `relevant_ifaces`: tracks only `Adapter1` and `Device1`.
- Handlers print normalized event lines for property updates and interface lifecycle.
- Subscribes on system bus and runs GLib main loop indefinitely.

**Dependencies**
- `dbus`, GLib/GObject.

**Integration Role**
Low-overhead observability tool during discovery/pairing/connect tests.

**Risks**
- No filtering by adapter/path; noisy in busy Bluetooth environments.

**Study Notes**
Useful to correlate state transitions while running other scripts in parallel.

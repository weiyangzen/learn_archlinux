**Purpose**
Interactive pairing agent implementing `org.bluez.Agent1` and optionally initiating pairing with a target device.

**Important Symbols / Config**
- `Agent` methods cover full pairing flow: `RequestPinCode`, `RequestPasskey`, `DisplayPasskey`, `RequestConfirmation`, `AuthorizeService`, etc.
- `set_trusted()` marks devices trusted upon approved interactions.
- Registers with `AgentManager1` and optionally requests default agent role.
- CLI options: adapter pattern, IO capability, timeout.

**Dependencies**
- `dbus`, `bluezutils`, GLib/GObject loop, stdin prompts.

**Integration Role**
Main manual-authentication test entry for classic/LE pairing and service authorization prompts.

**Risks**
- Trust is granted eagerly after certain callbacks.
- Human input required; not suitable for unattended automation.

**Study Notes**
Reference implementation for agent callback signatures and common pairing UX patterns.

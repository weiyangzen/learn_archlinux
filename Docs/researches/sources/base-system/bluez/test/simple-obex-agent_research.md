**Purpose**
Interactive OBEX push authorization agent implementing `org.bluez.obex.Agent1`.

**Important Symbols / Config**
- Registers with `org.bluez.obex.AgentManager1` on session bus.
- `AuthorizePush(path)` fetches `Transfer1` properties (notably `Name`) and prompts user approval.
- `Cancel()` clears pending authorization state.

**Dependencies**
- Session-bus `dbus`, GLib/GObject loop, user stdin.

**Integration Role**
Gatekeeper for incoming OBEX push operations during manual security/UX tests.

**Risks**
- References undefined `transfers` variable in keyboard interrupt branch.
- Interactive-only flow; no policy backend.

**Study Notes**
Good for understanding OBEX agent authorization callback contract and transfer metadata access.

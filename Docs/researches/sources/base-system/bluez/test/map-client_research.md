**Purpose**
Feature-complete OBEX MAP client for folder navigation, message listing/retrieval, push operations, property toggles (read/deleted), and inbox updates.

**Important Symbols / Config**
- Interfaces: `Client1`, `Session1`, `MessageAccess1`, `Message1`, `Transfer1`.
- `MapClient` tracks transfer objects and consumes `PropertiesChanged` status events.
- `unwrap()` normalizes D-Bus typed values for readable output.
- CLI options support: `--lsdir`, `--lsmsg`, `--get`, `--push`, property toggles, `--update-inbox`.

**Dependencies**
- Session bus `dbus`, GLib/GObject main loop, `pprint`.

**Integration Role**
Main MAP experimentation client for mailbox content and metadata manipulation over OBEX.

**Risks**
- Python 2 compatibility code (`unicode`, `long`) may break in pure Python 3 environments.
- `get_message` assumes message object path naming pattern `/message<handle>`.

**Study Notes**
Good reference for MAP transfer retrieval flow and message-property control APIs.

**Purpose**
Audio streaming demo for ASHA-like hearing aid transport: acquires BlueZ media transport FD and writes G.722 framed packets.

**Important Symbols / Config**
- Locates device and `/asha` endpoint, then reads `MediaEndpoint1.Transport` property.
- Sets transport volume (`MediaTransport1.Volume`) and calls `Acquire()`.
- GStreamer pipeline decodes input file, resamples, encodes `g722`, and emits 20ms buffers via `appsink`.
- Prepends sequence byte to each 160-byte payload (packet size 161).

**Dependencies**
- `dbus`, `bluezutils`, `gi` (`GLib`, `Gst`), local file I/O, signal handling.

**Integration Role**
Specialized transport-level media test for hearing-aid/LE audio experimentation using BlueZ media transport semantics.

**Risks**
- Assumes specific MTU/payload framing and endpoint availability (`/asha`).
- Weak error handling on write failures and volume bounds continuation.

**Study Notes**
Strong example of integrating BlueZ acquired transport FDs with user-space media pipelines.

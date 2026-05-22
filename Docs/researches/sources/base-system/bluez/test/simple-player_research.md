**Purpose**
Registers a basic media player object with `Media1.RegisterPlayer`, optionally mirroring a remote `MediaPlayer1` object or exposing synthetic local metadata.

**Important Symbols / Config**
- `Player.set_object()` chooses mirror vs synthetic property mode.
- Exposes `org.freedesktop.DBus.Properties.Set` and emits `PropertiesChanged` signal.
- Interactive `InputHandler` executes user-typed method calls for runtime updates.

**Dependencies**
- `dbus`, `bluezutils`, GLib/GObject, terminal input.

**Integration Role**
Legacy/simple player registration sample for AVRCP/media-control behavior testing.

**Risks**
- Uses dynamic `exec` on raw input.
- Mixed Python 2/3 style code paths.

**Study Notes**
Contrasts with `example-player`; this file emphasizes direct `RegisterPlayer` API path.

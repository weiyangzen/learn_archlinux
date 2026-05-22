**Purpose**
OBEX OPP CLI for sending files and pulling remote business cards with progress reporting.

**Important Symbols / Config**
- `OppClient` handles async transfer path capture and `Transferred` progress metrics.
- Options: `--pull FILE`, `--send FILE`, plus `--device` and `--verbose`.
- Uses `ObjectPush1` over session target `OPP`.

**Dependencies**
- Session bus `dbus`, GLib/GObject.

**Integration Role**
Standard OPP transfer smoke/functional test utility.

**Risks**
- Single-transfer state tracking (`transfer_path`) may not handle overlapping transfers.
- No automatic cleanup of partial local files.

**Study Notes**
Mirrors `ftp-client` transfer signal handling pattern, simplified for push profile.

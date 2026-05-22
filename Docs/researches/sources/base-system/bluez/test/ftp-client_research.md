**Purpose**
Command-line OBEX FTP client covering directory traversal/listing and file get/put/move/copy/delete operations.

**Important Symbols / Config**
- `FtpClient` tracks active transfer path/size and prints incremental throughput from `Transferred` property.
- Uses `OptionParser` flags (`--chdir`, `--list`, `--get`, `--put`, `--move`, `--copy`, `--remove`, `--destname`).
- Connects to `org.bluez.obex.FileTransfer1` over session target `ftp`.

**Dependencies**
- Session bus `dbus`, GLib/GObject main loop.

**Integration Role**
Feature-rich OBEX FTP functional test harness and reference for asynchronous transfer monitoring via `PropertiesChanged`.

**Risks**
- Typo constant `FILE_TRASNFER_INTERFACE` (works only because reused consistently).
- No strict validation of destination args for move/copy combinations.

**Study Notes**
Shows standard pattern: start async request -> capture transfer object path -> react to status/progress signals.

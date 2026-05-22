**Purpose**
Lists remote OBEX FTP directory entries, optionally changing into a provided subpath first.

**Important Symbols / Config**
- Creates FTP session target `ftp` and iteratively calls `ChangeFolder` per path segment.
- `ListFolder()` output is formatted with `/` suffix for directory entries.

**Dependencies**
- Session bus `dbus`, OBEX Client/FileTransfer interfaces.

**Integration Role**
Read-only navigation helper for remote filesystem browsing in OBEX tests.

**Risks**
- No transfer/session teardown and no error callbacks.
- Assumes slash-separated path semantics accepted by server.

**Study Notes**
Companion lightweight alternative to `ftp-client` when only listing is needed.

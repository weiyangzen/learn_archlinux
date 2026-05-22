**Purpose**
Simple OBEX session utility to fetch peer capabilities string via `Session.GetCapabilities()`.

**Important Symbols / Config**
- Requires `<device> <target>`; passes target directly to `CreateSession`.
- Prints resulting capabilities document.

**Dependencies**
- Session bus `dbus`, OBEX client/session interfaces.

**Integration Role**
Quick capability probe for targets like `ftp`, `map`, `pbap`, `opp` before running profile-specific tools.

**Risks**
- No cleanup (`RemoveSession`) or error handling.
- Caller must know valid target names.

**Study Notes**
Useful one-liner pattern for validating OBEX target support.

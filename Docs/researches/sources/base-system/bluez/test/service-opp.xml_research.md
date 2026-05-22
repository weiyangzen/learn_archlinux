**Purpose**
SDP record template for OBEX Object Push (`0x1105`) including supported formats list.

**Important Symbols / Config**
- Protocol stack mirrors FTP record (L2CAP/RFCOMM channel 23/OBEX).
- Profile descriptor `0x1105` version `0x0100`.
- Attribute `0x0303` advertises supported object formats bytes (`0x01..0x06`, `0xff`).

**Dependencies**
- XML structure follows `service-record.dtd`.

**Integration Role**
Used for profile test registration where explicit OPP SDP is needed.

**Risks**
- Hardcoded channel and format list may not match actual implementation capabilities.

**Study Notes**
Good specimen for adding profile-specific extension attributes beyond core descriptors.

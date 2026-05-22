**Purpose**
SDP record template advertising OBEX File Transfer service (`0x1106`).

**Important Symbols / Config**
- Protocol descriptor list includes L2CAP (`0x0100`), RFCOMM channel `23`, OBEX (`0x0008`).
- Profile descriptor declares FTP version `0x0100`.
- Service name attribute: `OBEX File Transfer`.

**Dependencies**
- Validated against `service-record.dtd` grammar.

**Integration Role**
Reusable service record for `test-profile` or manual SDP-based server registration scenarios.

**Risks**
- Fixed RFCOMM channel may conflict with runtime assignments.

**Study Notes**
Represents classic SDP encoding structure for OBEX-over-RFCOMM services.

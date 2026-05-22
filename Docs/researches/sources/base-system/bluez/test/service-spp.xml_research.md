**Purpose**
SDP record template for Serial Port Profile (`0x1101`) using RFCOMM channel 23.

**Important Symbols / Config**
- Service class list contains SPP UUID `0x1101`.
- Protocol descriptor sequence includes L2CAP + RFCOMM channel `23`.
- Service name attribute is `COM5`.

**Dependencies**
- Intended to conform with `service-record.dtd`.

**Integration Role**
Example service record for testing custom profile registration exposing classic serial service.

**Risks**
- Fixed channel/name are synthetic and may collide or confuse client expectations.

**Study Notes**
Simplest classic profile XML in this set; useful starter for custom SDP editing.

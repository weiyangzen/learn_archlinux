**Purpose**
Static SDP service record for Device ID profile (`uuid 0x1200`) used in profile-registration tests.

**Important Symbols / Config**
- Attributes `0x0200..0x0205` encode DID metadata:
  - `id=0x0102`, vendor `0x0a12` (CSR), product `0x4711`, version `0x0000`, primary record `true`, source `0x0002`.

**Dependencies**
- Conforms to local `service-record.dtd` schema.

**Integration Role**
Can be passed via profile registration options (`ServiceRecord`) for SDP exposure tests.

**Risks**
- Values are placeholder/test-oriented; may misrepresent real hardware identity.

**Study Notes**
Minimal DID record example; useful when building synthetic SDP payloads.

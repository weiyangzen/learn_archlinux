# Research: sources/base-system/glibc/socket/bits/types/struct_osockaddr.h

Source group: `group-002584-e1b5ecc82a23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/socket/bits/types/struct_osockaddr.h`

**Purpose**
Defines legacy `struct osockaddr`, explicitly documented as the 4.3 BSD `struct sockaddr` wire format used by the old 4.3 `talk` protocol.

**Important symbols / configuration**
- Include guard:
  - `__osockaddr_defined`
- Type:
  - `struct osockaddr`
    - `unsigned short int sa_family`
    - `unsigned char sa_data[14]`

**Dependencies**
- No direct includes in this file.
- Relies only on builtin C integer types.
- Practical dependency is on surrounding glibc socket type ecosystem where this struct may be referenced for compatibility.

**Integration role**
- Acts as a compatibility type in glibc headers for legacy protocol/layout expectations.
- Preserves old binary/wire layout (`sa_family` + 14-byte payload) distinct from modern socket address abstractions.

**Risks / caveats**
- Legacy-only format; easy to misuse for modern networking code.
- Fixed 14-byte `sa_data` is restrictive and protocol-family-dependent.
- Potential portability pitfalls from historical layout assumptions (e.g., size/alignment/endianness when serialized or cast).
- Confusion risk with modern `struct sockaddr` due to similar naming and field pattern.

**Study notes**
- Treat this as historical ABI/wire-compat support, not a preferred application-facing API.
- Useful follow-up: compare with modern glibc socket struct definitions to understand why this compatibility type is isolated in `bits/types/`.


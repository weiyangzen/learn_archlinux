# Research: sources/base-system/bluez/emulator/smp.c

## Purpose
Implements Security Manager Protocol behavior for emulator connections (LE SMP and BR/EDR SMP-over-L2CAP), including legacy and LE Secure Connections pairing paths.

## Important Symbols / Config
- Core state: `struct smp`, `struct smp_conn` with randoms, confirm values, keys, ECC material.
- Method selection tables: `gen_method`, `sc_method`; selector helpers `get_auth_method`, `sc_select_method`.
- Pairing pipeline: `pairing_req/rsp/cfm/rnd`, key distribution handlers, LTK retrieval.
- Secure Connections flow: public key exchange, DHKey generation/check, f4/f5/f6 operations, passkey-round state machine.
- Address/cid handling: LE SMP CID `0x0006`, BR/EDR SMP CID `0x0007`.

## Dependencies
- Shared crypto/ecc modules (`bt_crypto_*`, `ecc_make_key`, `ecdh_shared_secret`).
- Host integration via `bthost_*` APIs.

## Integration Role
Attached per connection by `bthost.c`; receives SMP PDUs from L2CAP and drives authentication/encryption transitions.

## Risks
- Complex multi-branch state machine with silent fall-through in some unexpected opcode cases.
- Some key distribution handlers are placeholders (e.g., `encrypt_info`, `ident_addr_info`).
- Security behavior is emulator-oriented; not a complete production-grade SMP implementation.

## Study Notes
- Trace from `smp_pair` / `smp_data` entrypoints and then follow SC-specific helpers for modern pairing.
- BR/EDR SC trigger depends on fixed-channel capability bit from host.

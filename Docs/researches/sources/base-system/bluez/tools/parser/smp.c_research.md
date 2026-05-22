# Research: `sources/base-system/bluez/tools/parser/smp.c`

## Purpose
Decodes Bluetooth LE Security Manager Protocol (SMP) command PDUs, including pairing parameters, key material containers, failure reasons, and identity/signing information.

## Important Symbols / Config
- Command codes (`SMP_CMD_*`) and helper mappers (`smpcmd2str`, `smpio2str`, `smpreason2str`).
- Key distribution/auth bit constants (`SMP_DIST_*`, `SMP_AUTH_*`).
- Per-command dump helpers (`smp_cmd_pairing_dump`, `smp_cmd_pairing_confirm_dump`, etc.).
- `smp_dump(...)`: reads command byte and dispatches to typed decoders; falls back to raw for unknowns.

## Dependencies
- Internal parser helpers from `parser.h` (`p_get_u*`, `p_indent`, `p_ba2str`, raw dump).

## Integration Role
- Used when ATT/L2CAP layer classifies payload as SMP.
- Produces analyst-readable security negotiation traces.

## Risks / Edge Cases
- Most command helpers assume minimum payload size and consume fixed bytes without pre-checking `frm->len`.
- `smp_cmd_ident_addr_info_dump` converts address using `(bdaddr_t *) frm` rather than `frm->ptr`, and does not advance cursor; likely bookkeeping bug.
- Sensitive material (LTK/IRK/CSRK/randoms) is printed plainly in verbose traces.

## Study Notes
- Output focuses on protocol semantics (capabilities/auth/key distribution) rather than cryptographic verification.
- Useful for pairing-debug workflows and interoperability diagnosis.

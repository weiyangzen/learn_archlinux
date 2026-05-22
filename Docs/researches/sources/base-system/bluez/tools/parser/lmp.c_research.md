# Research: `sources/base-system/bluez/tools/parser/lmp.c`

## Purpose
Decodes Bluetooth LMP PDUs for `btmon`-style traces. It prints opcode names, verbose field breakdowns, and tracks legacy pairing message flow to emit correlated pairing material.

## Important Symbols / Config
- `pairing_state` + `pairing_data`: state machine across `in_rand`, `comb_key`, `au_rand`, `sres` to reconstruct pairing sequence.
- `opcode2str(uint16_t)`: central mapping for base and extended LMP opcodes.
- `lmp_dump(...)`: top-level dispatcher; parses TID/opcode and routes to dozens of specialized `*_dump` helpers.
- `parser.flags & DUMP_VERBOSE`: controls whether payload is decoded structurally or emitted raw.
- `LMP_U8/U16/U32`: access macros wrapping frame reads and host-endian conversion.

## Dependencies
- Internal: `parser.h` for frame access, indentation, raw dump, and flags.
- Bluetooth stack headers: `bluetooth/hci.h`, `bluetooth/hci_lib.h` (string helpers like `lmp_vertostr`, `bt_compidtostr`).
- C runtime: `ctype.h`, `stdio.h`, socket-related includes.

## Integration Role
- Called from HCI/LMP path (via parser core) to render link-manager traffic.
- Cooperates with global parser formatting (`p_indent`) and raw fallback output.
- Emits additional derived diagnostics (pairing material summary) not present as a single packet field.

## Risks / Edge Cases
- Heavily trust-based parsing: many helpers consume fixed bytes without explicit bounds checks.
- `auth_resp_dump` moves `ptr` forward then back without reducing `len`; consumption bookkeeping is inconsistent.
- Several format specifiers truncate width (e.g., 32-bit values shown with `%4.4x`), reducing fidelity.
- `pairing_state` is global static state, so interleaved multi-handle captures can mix pairing context.
- Minor quality issue: duplicate `poll period` print in `test_control_dump`.

## Study Notes
- This file is decoder-focused, not protocol-validation-focused.
- Extended opcode handling uses base opcode `127` + second-byte extension (`opcode += tmp << 7`).
- Pairing dump is useful for reverse engineering but is intentionally diagnostic and stateful rather than cryptographically authoritative.

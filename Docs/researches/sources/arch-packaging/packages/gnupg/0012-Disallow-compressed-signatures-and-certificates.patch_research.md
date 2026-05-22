# Research: sources/arch-packaging/packages/gnupg/0012-Disallow-compressed-signatures-and-certificates.patch

## Purpose
Harden packet parser and signature processing by rejecting compressed/partial/indeterminate packets in detached-signature and keyring contexts.

## Important Symbols/Config
- Adds `sigs_only` flag to `parse_packet_ctx_s` (`g10/packet.h`).
- `g10/mainproc.c` sets parser `sigs_only` mode when processing detached signatures and surfaces `STATUS_UNEXPECTED` on unexpected packet types.
- `g10/parse-packet.c` rejects:
  - partial-length packets in detached signatures/keyrings
  - indeterminate-length packets in same contexts
  - non-signature/non-marker packets in detached-signature mode.

## Dependencies
- Packet parser error/status pipeline.
- Existing compression handling code path.

## Integration Role
Reduces decompression attack surface and parser ambiguity in non-message contexts.

## Risks
- Could reject rare but previously tolerated artifacts, impacting edge interoperability.

## Study Notes
- Security-focused constraints tied to bug `T5993`.

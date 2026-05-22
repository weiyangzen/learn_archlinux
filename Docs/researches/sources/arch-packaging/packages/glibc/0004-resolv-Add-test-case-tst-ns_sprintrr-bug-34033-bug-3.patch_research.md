# Research: sources/arch-packaging/packages/glibc/0004-resolv-Add-test-case-tst-ns_sprintrr-bug-34033-bug-3.patch

## Purpose
Adds dedicated resolver regression test `tst-ns_sprintrr` to cover buffer overreads and output truncation behavior for `ns_sprintrr`/`ns_sprintrrf`.

## Important symbols/config
- Updates `resolv/Makefile` to include and link `tst-ns_sprintrr`.
- Adds `resolv/tst-ns_sprintrr.c` (322 lines).
- Core test mechanics:
  - Uses `support_next_to_fault_allocate` for guard-page adjacent buffers.
  - Builds synthetic DNS packets from a static prefix + RR header + payload.
  - Iterates output buffer sizes (1..expected+16) and truncated-RDATA permutations.
  - Encodes record-specific validity rules for TXT/ISDN/CERT/A6/WKS/NSAP.
- Exercises many RR types, including known-incomplete TKEY/TSIG formatting.

## Dependencies
- glibc test support modules: `support/check.h`, `support/next_to_fault.h`, `alloc_buffer.h`.
- Resolver APIs: `ns_initparse`, `ns_parserr`, `ns_sprintrr`.

## Integration role
- Provides reproducible safety regression harness for CVE fixes in adjacent patches.
- Protects deprecated API behavior from silent memory-safety regressions.

## Risks
- Test expectations intentionally preserve known output quirks (e.g., ISDN trailing space, incomplete TKEY/TSIG), which may complicate future cleanup.

## Study notes
- Commit notes indicate part of expected-string updates were auto-generated; test still documents manual reasoning for truncation rules.

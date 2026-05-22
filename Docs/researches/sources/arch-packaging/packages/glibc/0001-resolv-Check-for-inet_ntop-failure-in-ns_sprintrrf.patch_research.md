# Research: sources/arch-packaging/packages/glibc/0001-resolv-Check-for-inet_ntop-failure-in-ns_sprintrrf.patch

## Purpose
Resolver robustness patch: ensures `ns_sprintrrf` checks `inet_ntop` return values and fails cleanly on conversion errors.

## Important symbols/config
- File touched: `resolv/ns_print.c`.
- Record handlers updated: `A`, `AAAA`, `WKS` address field, and `A6` IPv6 suffix formatting path.
- Replaces ignored return values with `if (inet_ntop(...) == NULL) return -1;`.

## Dependencies
- libc resolver formatting path (`ns_sprintrrf`) and POSIX `inet_ntop` behavior.

## Integration role
- Improves deterministic error behavior under small/invalid output buffers.
- Prepares for exhaustive testing of truncation and formatting edge cases.

## Risks
- Behavior change from partial output to hard failure may affect callers expecting best-effort formatting.

## Study notes
- Patch is `[1/4]` in the CVE-related resolver series by Florian Weimer (2026-04-30).

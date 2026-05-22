# File Research: sources/base-system/bluez/doc/test-coverage.txt

## Purpose
Summarizes BlueZ automated test inventory and case counts across unit, end-to-end, and Android-specific suites.

## Important Symbols / Config
- Unit tests total: 771 cases across SDP/GATT/AVRCP/OBEX/etc.
- End-to-end tests total: 408 cases (mgmt/l2cap/rfcomm/sco/etc.).
- Android test totals: 326 end-to-end + 14 unit.
- Per-tool case count table highlights concentration (e.g., `test-gatt`, `mgmt-tester`).

## Dependencies
- Depends on BlueZ tools/test binaries and kernel/VM test infra.

## Integration Role
Coverage snapshot for prioritizing regression testing and identifying weaker areas by count.

## Risks
- Case count is not depth/quality; high numbers may still miss integration edges.
- Snapshot age unknown; current test tree may differ.

## Study Notes
- Useful baseline for deciding which suites to run first when touching protocol-specific code.

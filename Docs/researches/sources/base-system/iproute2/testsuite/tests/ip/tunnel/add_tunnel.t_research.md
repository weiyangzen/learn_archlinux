# Research: sources/base-system/iproute2/testsuite/tests/ip/tunnel/add_tunnel.t

Source group: `group-003369-cd53089539b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iproute2/testsuite/tests/ip/tunnel/add_tunnel.t`

### Purpose
Shell tests for `ip tunnel add/del` basic lifecycle, validating GRE tunnel creation/deletion over both IPv4 and IPv6 in the iproute2 testsuite.

### Important symbols / configuration
- `TUNNEL_NAME="tunnel_test_ip"`: fixed interface name reused across test cases.
- `KMODS="ip6_gre ip6_tunnel ip_gre ip_tunnel gre"`: candidate kernel modules related to GRE/tunnel support.
- `kmods_remove`: dynamically built list of modules that were *not* loaded before test start.
- `ts_log`, `ts_ip` (from `lib/generic.sh`): testsuite logging and command assertion wrappers.
- Test commands:
  - `ip tunnel add ... mode gre local 1.1.1.1 remote 2.2.2.2`
  - `ip tunnel add ... mode ip6gre local dead:beef::1 remote dead:beef::2`
  - matching `ip tunnel del`.

### Dependencies
- Runtime tools: `sh`, `ip`, `lsmod`, `rmmod`, `grep`, `sudo`.
- Testsuite harness file: `. lib/generic.sh`.
- Kernel capabilities/modules for GRE/IP6GRE.
- Sudo rights for module unload cleanup.

### Integration role
- Sits in iproute2 tunnel test coverage as a smoke/regression check for add/delete behavior.
- Uses shared harness API (`ts_ip`) so results are reported consistently with other tests.
- Performs minimal environment hygiene by unloading only modules that were absent at entry (attempting to avoid disturbing host state).

### Risks / caveats
- Cleanup logic appears inverted vs comment intent: it adds modules to `kmods_remove` when `lsmod` **does not** show them, then calls `rmmod` on those names; this may fail/no-op and may not reflect actual loaded-by-test modules.
- Uses static tunnel name; collisions possible if stale interface exists or parallel tests run.
- Hardcoded endpoint addresses may conflict with stricter environments.
- `sudo rmmod` can prompt/fail in non-interactive CI unless passwordless sudo is configured.
- GRE module auto-loading behavior can vary by kernel/config, affecting deterministic cleanup.

### Study notes
- Confirm `ts_ip` semantics (does it auto-clean, assert exit code, capture stderr?).
- Compare with adjacent tunnel tests for expected module lifecycle pattern.
- Verify whether module cleanup is necessary at all in modern kernels/CI namespaces.
- If refactoring, track before/after module state explicitly (e.g., capture `lsmod` snapshot and diff).


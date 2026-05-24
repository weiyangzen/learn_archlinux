# Research: sources/base-system/systemd/test/fuzz/fuzz-dhcp-server/duplicate-input-data

Source group: `group-008911-6adbbb40074f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-dhcp-server/buffer-overflow-1`
- **Purpose**: Malformed DHCP input stressing option parser bounds and length handling.
- **Important symbols/config**: Starts with DHCP-like BOOTP header bytes, then many malformed options (`0x3d` client-id with zero/odd lengths, oversized `0x3b` lease-time length `0xff`, repeated/invalid tags, dense `0xff` payload).
- **Dependencies**: Consumed by `LLVMFuzzerTestOneInput()` in `src/libsystemd-network/fuzz-dhcp-server.c`, parsed via `dhcp_option_parse()` and `parse_request()` in `dhcp-server-request.c`.
- **Integration role**: Exercises robustness paths before/inside `ensure_sane_request()` and option callback logic.
- **Risks**: Historical/targeted risk for OOB read/write, integer/length underflow, and parser desync on invalid TLVs.
- **Study notes**: Good specimen for checking handling of duplicate/contradictory DHCP options and extreme option lengths.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-dhcp-server/buffer-overflow-2`
- **Purpose**: Second adversarial seed with broad malformed option matrix.
- **Important symbols/config**: Repeated server-id (`0x36`), requested-IP (`0x32`), lease-time (`0x33`) with varying lengths; odd/unexpected message types (`0x35 0x01 0x10`); many short/zero-length or contradictory TLVs.
- **Dependencies**: Same fuzz harness and DHCP request parser stack as above.
- **Integration role**: Drives multi-branch parse behavior and state conflict resolution in one packet.
- **Risks**: Parser confusion from repeated options, stale-value overwrite patterns, and malformed length-value coupling.
- **Study notes**: Useful to inspect “last option wins” vs “ignore invalid” behavior consistency.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-dhcp-server/discover-existing`
- **Purpose**: Valid-ish DHCPDISCOVER targeting an already-known client identity.
- **Important symbols/config**: DHCP magic cookie + `0x35=DISCOVER`; client identifier option `0x3d 0x02 0x02 0x02`.
- **Dependencies**: Harness pre-seeds dynamic lease/client-id `02:02 -> 10.0.0.2`.
- **Integration role**: Should hit `dhcp_server_process_discover()` path that reuses existing lease when in pool.
- **Risks**: Regression risk if existing-lease lookup by client-id changes.
- **Study notes**: Baseline corpus for “stable IP reuse” behavior.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-dhcp-server/discover-new`
- **Purpose**: DHCPDISCOVER from unseen client.
- **Important symbols/config**: `0x35=DISCOVER`, `0x3d` client-id length 1/value `0x05`.
- **Dependencies**: Uses pool configured in harness (`10.0.0.1/24`) plus existing/static leases.
- **Integration role**: Exercises address selection/hash probing for new client in `dhcp_server_process_discover()`.
- **Risks**: Address allocation collisions or incorrect pool-availability checks.
- **Study notes**: Complements `discover-existing` by forcing non-reuse branch.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-dhcp-server/duplicate-input-data`
- **Purpose**: Garbage/space-heavy malformed seed for parser hardening.
- **Important symbols/config**: Noncanonical BOOTP fields, many ASCII space bytes (`0x20`), scattered option-like fragments and multiple `0xff` end markers.
- **Dependencies**: Same parser path; primarily tests defensive parsing.
- **Integration role**: Negative corpus for robust failure/ignore behavior.
- **Risks**: Desync across malformed option boundaries, accidental acceptance of invalid frames.
- **Study notes**: Useful for testing idempotence and non-crash guarantees on low-entropy junk inputs.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-dhcp-server/release`
- **Purpose**: DHCPRELEASE scenario.
- **Important symbols/config**: `ciaddr=10.0.0.2`; `0x35=RELEASE (7)`; client-id `02:02`.
- **Dependencies**: Matches pre-seeded existing lease in harness.
- **Integration role**: Exercises lease-release handling and lease-table mutation paths.
- **Risks**: Incorrect lease deletion or mismatch between address/client-id key maps.
- **Study notes**: Good anchor for persistence checks (`save/load leases`) after release operations.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-dhcp-server/request-existing`
- **Purpose**: DHCPREQUEST in selecting state for known lease.
- **Important symbols/config**: `0x35=REQUEST`; `0x32=requested IP 10.0.0.2`; `0x36=server id 10.0.0.1`; client-id `02:02`.
- **Dependencies**: Harness server address is `10.0.0.1`; existing lease for `02:02`.
- **Integration role**: Should follow REQUEST(selecting) checks in `dhcp_server_process_request()` and ACK path.
- **Risks**: RFC-state validation regressions (`ciaddr`/server-id/requested-ip interplay).
- **Study notes**: Canonical positive path for REQUEST(selecting).

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-dhcp-server/request-new`
- **Purpose**: DHCPREQUEST(selecting) for a client without existing lease.
- **Important symbols/config**: `0x35=REQUEST`; client-id length 1/value `0x04`; server-id `10.0.0.1`; requested IP `10.0.0.3`.
- **Dependencies**: Harness includes static lease for client-id `02:04 -> 10.0.0.4`, which may conflict with requested `10.0.0.3`.
- **Integration role**: Exercises decision logic when requested IP differs from static/default assignment policy.
- **Risks**: Incorrect precedence between requested IP and static lease mapping.
- **Study notes**: Important for policy correctness, not just memory safety.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-dhcp-server/request-reboot`
- **Purpose**: DHCPREQUEST in INIT-REBOOT style (no server-id, has requested-ip).
- **Important symbols/config**: `0x35=REQUEST`; client-id `02:02`; `0x32=requested IP 10.0.0.2`; no `0x36`.
- **Dependencies**: Existing lease for `02:02`.
- **Integration role**: Targets `REQUEST (init-reboot)` branch in `dhcp_server_process_request()`.
- **Risks**: Incorrect state branching when server-id absent; false NAK/ACK behavior.
- **Study notes**: Complements selecting/renewing request seeds for state-machine coverage.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-dhcp-server/request-renew`
- **Purpose**: DHCPREQUEST renew/rebind style.
- **Important symbols/config**: `ciaddr=10.0.0.2`; `0x35=REQUEST`; client-id `02:02`; no requested-ip/server-id options.
- **Dependencies**: Existing lease and pool config in harness.
- **Integration role**: Exercises `REQUEST (rebinding/renewing)` branch keyed off `ciaddr`.
- **Risks**: Renew path may mishandle identity/address binding consistency.
- **Study notes**: Paired with `request-reboot` and `request-existing` to cover the three RFC 2131 REQUEST modes.


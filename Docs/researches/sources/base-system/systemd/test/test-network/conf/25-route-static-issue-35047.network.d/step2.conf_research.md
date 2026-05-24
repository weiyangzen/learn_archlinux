# Research: sources/base-system/systemd/test/test-network/conf/25-route-static-issue-35047.network.d/step2.conf

Source group: `group-009155-86a1a65e510e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/test-network/conf/25-route-static-issue-35047.network.d/step1.conf`

- **Purpose**: Defines the first test state for issue `35047` using a point-to-point style `/32` address pair.
- **Important symbols/config**:
  - `SPDX-License-Identifier=LGPL-2.1-or-later`
  - `[Address]`
  - `Address=192.0.2.1/32`
  - `Peer=192.0.2.2/32`
- **Dependencies**:
  - Parsed by `systemd-networkd` `.network` drop-in handling.
  - Depends on Linux address/peer semantics for `/32` point-to-point addressing.
- **Integration role**:
  - Likely establishes baseline link/address behavior before a later step introduces explicit static routing.
  - As a drop-in under `...25-route-static-issue-35047.network.d/`, it is part of a multi-step regression test scenario.
- **Risks/edge cases**:
  - `/32` + `Peer=` behavior can be subtle across kernel/network stack versions.
  - If test assumptions depend on implicit route generation from `Peer=`, behavior changes may break regression expectations.
- **Study notes**:
  - Compare runtime route table after this step vs step2 to isolate what `Peer=` contributes versus explicit `[Route]`.
  - Useful to verify whether any host route to `192.0.2.2/32` is auto-created.

### `sources/base-system/systemd/test/test-network/conf/25-route-static-issue-35047.network.d/step2.conf`

- **Purpose**: Defines the second test state replacing peer-based semantics with an explicit static route.
- **Important symbols/config**:
  - `SPDX-License-Identifier=LGPL-2.1-or-later`
  - `[Address]`
  - `Address=192.0.2.1/32`
  - `[Route]`
  - `Destination=192.0.2.2/32`
- **Dependencies**:
  - `systemd-networkd` route section parsing and route installation behavior.
  - Kernel acceptance of a destination-only `/32` route in this interface context.
- **Integration role**:
  - Acts as comparison/transition step against `step1.conf` in the same issue-focused test case.
  - Helps validate static route handling independent of `Peer=`.
- **Risks/edge cases**:
  - No explicit gateway or scope settings shown; default route inference may be environment-sensitive.
  - If implicit assumptions changed in networkd, destination-only route behavior may regress.
- **Study notes**:
  - Check whether step2 reproduces/fixes issue `35047` conditions by diffing route/address state with step1.
  - Confirm whether test expects persistence, replacement, or cleanup of routes between step files.


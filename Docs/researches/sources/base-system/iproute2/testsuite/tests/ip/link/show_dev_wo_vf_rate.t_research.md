# Research: sources/base-system/iproute2/testsuite/tests/ip/link/show_dev_wo_vf_rate.t

Source group: `group-003364-cbb480ba69c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iproute2/testsuite/tests/ip/link/add_type_bareudp.t`
- **Purpose**: Validates `ip link add ... type bareudp` for multiple `ethertype`/`multiproto` combinations, then verifies kernel-reported link details and cleanup (`link del`).
- **Important symbols/config**
  - `NEW_DEV="$(rand_dev)"`: per-case random interface name to avoid collisions.
  - `ts_ip ... link add dev $NEW_DEV type bareudp dstport 6635 ethertype ... [multiproto]`: core creation command under test.
  - `ip -d link show dev $NEW_DEV` via `ts_ip`, then `test_on` checks:
    - `dstport 6635`
    - expected ethertype rendering (`mpls_uc`, `mpls_mc`, `ip`, `ipv6`)
    - `multiproto` vs `nomultiproto`.
- **Dependencies**
  - `lib/generic.sh` test harness (`ts_log`, `ts_ip`, `test_on`, `rand_dev`).
  - Runtime support for bareudp link type in kernel + iproute2.
- **Integration role**
  - Acts as CLI-to-netlink regression coverage for bareudp parsing/printing behavior in `ip link` output formatting.
- **Risks**
  - Output-string coupling: expects exact text tokens (e.g., `ethertype ip` for IPv4), so formatting changes can break tests without behavior changes.
  - Environment sensitivity if bareudp or needed kernel features are absent.
- **Study notes**
  - Good map of expected user-visible output for bareudp modes.
  - Shows default behavior: no `multiproto` flag implies `nomultiproto`.

### `sources/base-system/iproute2/testsuite/tests/ip/link/add_type_xfrm.t`
- **Purpose**: Tests creation/display/deletion of an XFRM virtual interface with explicit `if_id`.
- **Important symbols/config**
  - `PHYS_DEV="lo"`: binds XFRM device to loopback as underlying device.
  - `IF_ID="0xf"` and `link add ... type xfrm dev $PHYS_DEV if_id $IF_ID`.
  - Verification via `-d link show` and `test_on "if_id $IF_ID"`.
- **Dependencies**
  - `lib/generic.sh` harness.
  - Kernel/IProute2 XFRM interface support.
- **Integration role**
  - Minimal positive-path regression ensuring IF-ID argument plumbing and display output stay correct.
- **Risks**
  - Very narrow coverage: no negative cases, no alternate phys devs, no lifecycle checks beyond basic add/show/del.
- **Study notes**
  - Useful as a canonical “smallest valid xfrm link create” example.

### `sources/base-system/iproute2/testsuite/tests/ip/link/new_link.t`
- **Purpose**: Sanity test for generic virtual link add/show/delete flow using `dummy` type.
- **Important symbols/config**
  - `link add dev $NEW_DEV type dummy`
  - `link show dev $NEW_DEV`
  - `test_lines_count 2`: asserts expected two-line output shape.
- **Dependencies**
  - `lib/generic.sh` (`test_lines_count` in addition to common helpers).
  - Dummy netdevice support.
- **Integration role**
  - Baseline smoke test for `ip link` create/remove behavior and stable show output contract.
- **Risks**
  - `test_lines_count 2` is formatting-fragile across output changes.
  - Does not validate detailed attributes, only presence/shape.
- **Study notes**
  - Good “harness health” indicator: if this fails, broader link tests may also be unreliable.

### `sources/base-system/iproute2/testsuite/tests/ip/link/show_dev_wo_vf_rate.t`
- **Purpose**: Replays a canned netlink monitor capture (`.nl`) to validate display handling for VF devices lacking VF rate info.
- **Important symbols/config**
  - `NL_FILE="tests/ip/link/dev_wo_vf_rate.nl"`
  - `ts_ip ... -d monitor file $NL_FILE`
- **Dependencies**
  - `lib/generic.sh` and support in `ip monitor file` path.
  - Presence/validity of `dev_wo_vf_rate.nl` fixture.
- **Integration role**
  - Regression test for parser/pretty-printer robustness on incomplete VF rate attributes from netlink stream data.
- **Risks**
  - No explicit `test_on` assertions in this file; pass/fail likely depends on harness behavior (e.g., command exit only), reducing strictness.
  - Fixture-driven tests can drift from current kernel message formats.
- **Study notes**
  - Key artifact to inspect next is the `.nl` fixture to understand exact missing-attribute scenario being protected.


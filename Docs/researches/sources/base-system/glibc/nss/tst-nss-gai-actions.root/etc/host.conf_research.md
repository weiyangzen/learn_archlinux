# Research: sources/base-system/glibc/nss/tst-nss-gai-actions.root/etc/host.conf

Source group: `group-002503-52a1fa4426ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/nss/tst-nss-gai-actions.root/etc/host.conf`

- **Purpose**: Test fixture config for resolver behavior inside the `tst-nss-gai-actions` root environment.
- **Important configuration**: `multi on`
  - In glibc host lookup semantics, this enables returning **multiple** addresses for the same hostname from `/etc/hosts` instead of a single match.
- **Dependencies**:
  - Consumed by libc resolver/NSS host lookup path (not an executable itself).
  - Works in tandem with the fixture’s `etc/hosts` data.
- **Integration role**:
  - Forces multi-address resolution behavior so `getaddrinfo`/NSS action handling can be exercised with many A records.
- **Risks / edge cases**:
  - Tests may become order-sensitive if callers assume deterministic ordering differently than resolver behavior.
  - Behavior depends on resolver honoring `host.conf` within this test root.
- **Study notes**:
  - This single line is intentional and high-impact for test behavior; changing it to `multi off` would materially alter expected results.

### FILE: `sources/base-system/glibc/nss/tst-nss-gai-actions.root/etc/hosts`

- **Purpose**: Synthetic `/etc/hosts` fixture mapping one hostname (`example.org`) to a large set of IPv4 addresses.
- **Important symbols/data shape**:
  - Repeated key: `example.org`
  - Address ranges shown: `192.0.0.1`–`192.0.0.254` and `192.0.1.1`–`192.0.1.254` (total **508** entries).
- **Dependencies**:
  - Read by NSS `files` backend during host resolution.
  - Behavior influenced by `host.conf` (`multi on`) and whichever `nsswitch.conf` policy the test root provides.
- **Integration role**:
  - Stresses resolver and `getaddrinfo` result handling for large multi-record host entries.
  - Useful for validating limits, iteration logic, sorting/selection, and action policy handling in the test.
- **Risks / edge cases**:
  - Large host entry sets can expose buffer sizing bugs, truncation, or unexpected performance costs.
  - No IPv6 entries, so this fixture does not cover AAAA-path behavior.
  - Potentially brittle if tests assume exact count/order without accounting for resolver policy.
- **Study notes**:
  - This is clearly machine-generated fixture data; consistency and volume are more important than semantic realism.
  - Reserved TEST-NET-like prefixes (`192.0.x.x`) indicate non-routable documentation/test intent.


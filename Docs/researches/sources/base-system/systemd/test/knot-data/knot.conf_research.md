# Research: sources/base-system/systemd/test/knot-data/knot.conf

Source group: `group-009035-0a33d57b59d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/knot-data/knot.conf`

### Purpose
Test fixture configuration for a Knot DNS instance used by systemd tests. It sets up a multi-zone lab environment that exercises DNSSEC paths (manual and automatic signing, NSEC3, DS propagation), zone transfer/update ACLs, and forwarding behavior.

### Important symbols and configuration
- `server`: runs as `knot:knot`, runtime dir `/run/knot`, listens on three addresses (IPv4 + IPv6) on port 53.
- `log`: syslog target at `info` level for broad visibility in tests.
- `database`/`template.storage`: persistent state under `/var/lib/knot` and `/var/lib/knot/zones`.
- `acl`:
  - `update_acl`: allows `update` from test subnets.
  - `transfer_acl`: allows zone transfer from same subnets.
- `remote`:
  - `parent_zone_server`: parent authoritative endpoint (v4/v6).
  - `forwarded`: dummy upstream resolver target.
- `submission`:
  - `parent_zone_sbm`: DS/parent submission channel with fast `2s` polling.
- `policy`:
  - `auto_rollover`: automatic DNSSEC KSK/ZSK lifecycle + DS push.
  - `auto_rollover_nsec3`: same with NSEC3 enabled.
  - `untrusted`: disables CDS/CDNSKEY publication.
  - `manual`: manual key management.
- `mod-dnsproxy` + `template.forwarded`: per-zone forwarding via `mod-dnsproxy/forwarded`, no local zonefile load.
- `template`:
  - `default`: DNSSEC signing on, semantic checks on.
  - `unsigned`: explicit unsigned behavior.
  - `forwarded`: forwarding-only zone behavior.
- `zone` definitions cover diverse test cases:
  - `.` root zone (manual DNSSEC setup),
  - `test` (NSEC3 rollover),
  - `signed.test` (transfer/update ACL path),
  - `onlinesign.test` (`mod-onlinesign`),
  - `untrusted.test` (downgrade-related behavior),
  - `unsigned.test`,
  - `forwarded.test`.

### Dependencies
- Knot DNS features/modules: `mod-dnsproxy`, `mod-onlinesign`.
- Writable filesystem paths: `/run/knot`, `/var/lib/knot`, `/var/lib/knot/zones`.
- Network assumptions: bound test addresses reachable in test namespace/environment.
- External test setup implied by comments:
  - pre-generated root ZSK/KSK,
  - trust anchor insertion into `systemd-resolved`,
  - manual DS push for `onlinesign.test`.

### Integration role
Acts as a canonical DNS authority fixture for systemd integration tests, likely validating resolver behavior across:
- signed vs unsigned zones,
- trusted vs untrusted DS chain states,
- NSEC3 handling,
- forwarding delegation,
- transfer/update authorization paths.

### Risks / fragility
- Hard-coded IPs/subnets can fail outside expected test networking.
- Very short timing values (`propagation-delay: 1s`, `zone-max-ttl: 1s`, `check-interval: 2s`) may create race sensitivity on slow CI.
- Module availability/version mismatch (`mod-onlinesign`, `mod-dnsproxy`) can break tests.
- Root/manual DNSSEC path depends on external prep steps; missing keys/trust-anchor setup causes false negatives.
- `signed.test` ACL-based transfer behavior may silently fail if source IP expectations differ.

### Study notes
- This file intentionally combines many DNS behaviors in one fixture; each zone is a targeted scenario.
- Comments are operationally important: they encode required out-of-band setup and known module limitations (`ds-push` unsupported in `mod-onlinesign`).
- Good entry points for deeper tracing: test scripts referenced in comments and any systemd-resolved test harness consuming this config.


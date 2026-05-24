# Research: sources/base-system/systemd/test/test-network/conf/radvd/captive-portal.conf

Source group: `group-009161-2c383b4b3920`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/test-network/conf/radvd/captive-portal.conf`

**Purpose**
- Test `radvd` configuration for advertising an IPv6 captive portal hint via Router Advertisements (RA).
- Validates behavior around RFC 8910-style captive portal signaling in network/systemd test scenarios.

**Important Symbols / Configuration**
- `interface router-captive { ... }`: RA settings scoped to interface `router-captive`.
- `AdvSendAdvert on;`: enables periodic RA transmission.
- `AdvCaptivePortalAPI "http://systemd.io";`: captive portal URI announced to clients.
- `prefix 2002:da8:1:99::/64 { ... };`: advertised on-link prefix.
- `AdvOnLink on;`: marks prefix reachable on local link.
- `AdvAutonomous on;`: allows SLAAC address autoconfiguration from this prefix.

**Dependencies**
- `radvd` daemon/parser support for `AdvCaptivePortalAPI`.
- IPv6-enabled test namespace/interface named `router-captive`.
- Consumers under test (likely systemd-networkd/client stack) must parse RA captive portal option.

**Integration Role**
- Acts as fixture input for network tests under `systemd/test/test-network`.
- Provides deterministic RA behavior to verify client detection/handling of captive portal metadata while still supporting normal SLAAC/on-link prefix semantics.

**Risks / Edge Cases**
- Uses plain HTTP URI (`http://...`), which is common in captive portal discovery but may trigger policy/security concerns outside test scope.
- Hardcoded interface/prefix can fail if test harness naming/addressing differs.
- If `radvd` version lacks captive portal option support, tests may silently degrade or fail unexpectedly.

**Study Notes**
- Compare with other `radvd` test configs in the same tree to isolate what captive-portal signaling changes versus baseline RA.
- Confirm expected client-side assertion: receipt of captive portal URI vs. connectivity/auth flow behavior.
- Check whether tests validate only RA option presence or also URI format/transport expectations.


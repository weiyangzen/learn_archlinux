# Research: sources/base-system/systemd/test/test-network/conf/25-wireguard.netdev.d/private-key.conf

Source group: `group-009158-31f87cb5f0e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/test-network/conf/25-wireguard.netdev.d/peer.conf`
- **Purpose**: Defines one `WireGuardPeer` via file-backed key material for network test coverage (peer public key and PSK read from runtime files).
- **Important symbols/config**:
  - `PublicKeyFile=/run/systemd/network/25-wireguard-public-key.txt`
  - Two `AllowedIPs` entries (one `/128` IPv6 host route and one `/96` IPv6 prefix route).
  - `PresharedKeyFile=/run/systemd/network/25-wireguard-preshared-key.txt`
- **Dependencies**:
  - Runtime files under `/run/systemd/network/` must exist with valid key content.
  - Parsed by `systemd-networkd` WireGuard netdev handling.
- **Integration role**: Exercises drop-in peer loading and multi-`AllowedIPs` behavior plus file-based secret ingestion in the test suite.
- **Risks**:
  - Test fragility if runtime key files are missing or generated late.
  - Duplicate/overlapping `AllowedIPs` semantics can be easy to misread in tests.
- **Study notes**: Good reference for file-based key directives (`*File`) versus inline key directives in sibling files.

### `sources/base-system/systemd/test/test-network/conf/25-wireguard.netdev.d/peer1.conf`
- **Purpose**: Defines a WireGuard peer with inline base64 key and PSK values.
- **Important symbols/config**:
  - `PublicKey=...`
  - `PresharedKey=...`
  - `AllowedIPs=192.168.124.2` (single IPv4 host)
- **Dependencies**:
  - No external key files; depends only on parser acceptance of inline key fields.
- **Integration role**: Covers inline secret/key parsing path and simple IPv4 `AllowedIPs` handling.
- **Risks**:
  - Inline secret material is less safe in real deployments (acceptable in test fixtures).
  - Ambiguity whether bare IPv4 without `/32` is normalized as expected (parser behavior is the test target).
- **Study notes**: Useful contrast case against `peer.conf` and `peer2.conf` for key source variants.

### `sources/base-system/systemd/test/test-network/conf/25-wireguard.netdev.d/peer2.conf`
- **Purpose**: Defines a second inline-public-key peer, but PSK is supplied through credential indirection.
- **Important symbols/config**:
  - `PublicKey=...`
  - `PresharedKey=@network.wireguard.peer2.psk`
  - `AllowedIPs=192.168.124.3`
- **Dependencies**:
  - Credential named `network.wireguard.peer2.psk` must be provided at runtime.
  - Requires systemd credential resolution support in networkd test path.
- **Integration role**: Validates credential-based secret injection (not just literal/base64 or file-based secrets).
- **Risks**:
  - Failure mode depends on credential provisioning; missing credential likely causes peer setup failure.
  - Easy to confuse `@...` credential reference with literal PSK string in quick reviews.
- **Study notes**: Key fixture for understanding systemd’s secret-source precedence and credential integration in WireGuard config.

### `sources/base-system/systemd/test/test-network/conf/25-wireguard.netdev.d/private-key.conf`
- **Purpose**: Supplies interface-level WireGuard private key in a `[WireGuard]` section.
- **Important symbols/config**:
  - `PrivateKey=...`
- **Dependencies**:
  - Consumed alongside peer drop-ins to build a complete WireGuard netdev config.
- **Integration role**: Provides the local interface identity needed for peer configurations to be meaningful in tests.
- **Risks**:
  - Inline private key storage is insecure outside tests.
  - If omitted or malformed, all peer-level config becomes nonfunctional despite being valid.
- **Study notes**: Distinguishes interface scope (`[WireGuard]`) from peer scope (`[WireGuardPeer]`) across this directory.


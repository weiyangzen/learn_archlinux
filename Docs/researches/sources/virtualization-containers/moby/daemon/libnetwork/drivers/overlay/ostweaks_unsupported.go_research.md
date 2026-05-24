# Research: sources/virtualization-containers/moby/daemon/libnetwork/drivers/overlay/ostweaks_unsupported.go

Source group: `group-032539-59cb51e54a52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/overlay/bpf.go`
- **Purpose:** Builds classic BPF bytecode to match VXLAN packets by VNI, then formats it for `iptables -m bpf --bytecode`.
- **Important symbols/config:** `vniMatchBPF(vni)`, `marshalXTBPF(prog)`, `matchVXLAN(port, vni)`.
- **Dependencies:** `golang.org/x/net/bpf`, `strconv`, `strings`, `fmt`.
- **Integration role:** Used by encryption rule programming (`programMangle`/`programInput`) to target only VXLAN traffic for a specific overlay VNI.
- **Risks:** Assumes rule context already restricts to UDP; uses `panic` on assemble failure (intentional, but process-fatal if invariant breaks).
- **Study notes:** Key instruction path is `ExtPayloadOffset` + indirect load at offset `4` + shift right `8` to isolate VXLAN VNI (24-bit field).

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/overlay/bpf_linux_test.go`
- **Purpose:** Kernel-level behavioral test for VNI cBPF filter using raw socket attachment.
- **Important symbols/config:** `TestVNIMatchBPF`, `appendVXLANHeader`, `setBPF`, `readUDPPacketFromRawSocket`, `parseIPv4`, `parseUDP`.
- **Dependencies:** `ipv4.PacketConn`, `unix` (`CAP_NET_RAW`, `EAGAIN`), `golang.org/x/net/bpf`.
- **Integration role:** Validates that packet acceptance matches exact VNI equality across broad test vectors.
- **Risks:** Linux/capability dependent; loopback traffic noise can introduce nondeterminism (mitigated by tuple filtering and deadline).
- **Study notes:** Test logs executable bytecode and packet vectors for manual iptables/ip6tables e2e validation.

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/overlay/bpf_test.go`
- **Purpose:** Fuzz safety test ensuring `vniMatchBPF` never panics for arbitrary `uint32` inputs.
- **Important symbols/config:** `FuzzVNIMatchBPFDoesNotPanic`.
- **Dependencies:** Go fuzzing framework.
- **Integration role:** Guards robustness of BPF assembly path under unexpected VNIs.
- **Risks:** Only panic-safety, not semantic correctness.
- **Study notes:** Seeds include boundary/high values (`0xffffff`, `0xffffffff`).

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/overlay/encryption.go`
- **Purpose:** Implements overlay IPsec control plane via Linux XFRM: SA/SP lifecycle, key rotation, iptables marking/drop rules, MTU adjustment.
- **Important symbols/config:** `mark=0xD0C4E3`, `pktExpansion=26`, `spMark`, `setupEncryption`, `removeEncryption`, `programSA`, `programSP`, `setKeys`, `updateKeys`, `updateNodeKey`, `buildSPI`, `buildAeadAlgo`, `clearEncryptionStates`.
- **Dependencies:** `netlink` XFRM APIs, `iptables` wrapper, `ns.NlHandle`, `overlayutils.VXLANUDPPort`, `discoverapi` key events.
- **Integration role:** Enforces encrypted VXLAN transport per remote peer and per-VNI packet policy; ties into peer add/delete and network init.
- **Risks:** Many failures are logged but not hard-failed, so partial encryption state is possible; global stale-state cleanup may be broad (filtered by mark/reqid); key rotation ordering is subtle and concurrency-sensitive.
- **Study notes:** Lock hierarchy matters (`encrMu` above `mu`); only primary key drives forward SP/SA, others maintained for receive-side rollover.

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/overlay/encryption_test.go`
- **Purpose:** Verifies `buildSPI` compatibility with legacy behavior across IPv4/IPv6/mapped-address forms.
- **Important symbols/config:** `legacyBuildSPI`, `TestBuildSPI`.
- **Dependencies:** `fnv`, `binary`, `net`, `netip`.
- **Integration role:** Protects wire-compat during SPI derivation changes.
- **Risks:** Focused only on deterministic hash output, not collision/system-level effects.
- **Study notes:** Confirms `netip.Addr.Unmap()` still yields legacy-equivalent SPI.

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/overlay/joinleave.go`
- **Purpose:** Endpoint attach/detach flow and overlay peer table event handling.
- **Important symbols/config:** `Join`, `Leave`, `DecodeTableEntry`, `EventNotify`; secure-network checks for keys and `NETLINK_XFRM`.
- **Dependencies:** `driverapi.JoinInfo`, `osl`, `ns`, protobuf `PeerRecord`, OTEL tracing.
- **Integration role:** Creates veth pair, sets MTU/MAC/routes, publishes local peer record, consumes remote peer events to update FDB/neighbors.
- **Risks:** Event unmarshal failures are dropped with logs; join path depends on prior lazy sandbox/network init and key availability.
- **Study notes:** Local-peer events are explicitly ignored in `EventNotify` to avoid redundant FDB operations.

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/overlay/ostweaks_linux.go`
- **Purpose:** Applies Linux sysctl tuning for neighbor GC thresholds.
- **Important symbols/config:** `ovConfig` (`gc_thresh1/2/3`), `checkHigher`, `applyOStweaks`.
- **Dependencies:** `osl/kernel.ApplyOSTweaks`.
- **Integration role:** One-time host tuning invoked by driver `configure()`.
- **Risks:** `checkHigher` ignores parse errors (defaults to zeroed comparisons).
- **Study notes:** Policy is “raise only if current is lower”.

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/overlay/ostweaks_unsupported.go`
- **Purpose:** No-op OS tweak implementation for non-Linux builds.
- **Important symbols/config:** `applyOStweaks()`.
- **Dependencies:** None.
- **Integration role:** Keeps cross-platform compile surface clean.
- **Risks:** None significant.
- **Study notes:** Build-tag split isolates Linux-specific sysctl behavior.

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/overlay/ov_endpoint.go`
- **Purpose:** Endpoint object lifecycle: create metadata, assign MAC/IP, delete link state.
- **Important symbols/config:** `endpoint` struct, `CreateEndpoint`, `DeleteEndpoint`, `EndpointOperInfo`.
- **Dependencies:** `driverapi.InterfaceInfo`, `netiputil`, `netutils.GenerateMACFromIP`, `ns.NlHandle`.
- **Integration role:** Stores endpoint identity for later join/leave network plumbing.
- **Risks:** `GenerateMACFromIP` invariant panic if unexpected size; delete path swallows link lookup/deletion failures as debug-only.
- **Study notes:** Driver uses lazy configure; CreateEndpoint can run before full network sandbox setup.

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/overlay/ov_network.go`
- **Purpose:** Overlay network lifecycle, sandbox/subnet init, VXLAN/bridge creation, stale cleanup, concurrency-safe network lookup.
- **Important symbols/config:** `network`, `subnet`, globals `networkOnce/networkMu/vniTbl`, `CreateNetwork`, `DeleteNetwork`, `joinSandbox`, `initSubnetSandbox`, `setupSubnetSandbox`, `setDefaultVLAN`, `lockNetwork`.
- **Dependencies:** `osl`, `netlink`, `netns`, `overlayutils`, `iptables` paths via driver methods, `countmap`.
- **Integration role:** Core orchestrator linking control-plane metadata to kernel networking constructs and per-subnet VXLAN devices.
- **Risks:** Complex lock choreography and namespace/mount operations; stale namespace cleanup is aggressive and path-pattern based; init errors can become sticky (`n.sboxInit`/`initErr` behavior).
- **Study notes:** `setDefaultVLAN` remounts `sysfs` in private mount namespace due kernel/sysfs namespace visibility quirks.

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/overlay/ov_utils.go`
- **Purpose:** Low-level helpers for ID validation and link create/delete operations.
- **Important symbols/config:** `validateID`, `createVethPair`, `createVxlan`, `deleteInterface`, `deleteVxlanByVNI`, `soTimeout`.
- **Dependencies:** `ns.NlHandle`, `nlwrap.NewHandleAt`, `netlink`, `netns`, `overlayutils.VXLANUDPPort`.
- **Integration role:** Shared primitives used by join/network setup and stale cleanup.
- **Risks:** `deleteVxlanByVNI` deletes first matching interface then returns; may not clear multiple stale matches in one call.
- **Study notes:** VXLAN IPv6 transport support is enabled by setting group to `::` at link creation.

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/overlay/overlay.go`
- **Purpose:** Driver type definition, registration, one-time OS config, discovery event handling.
- **Important symbols/config:** `driver` struct (`encrMu`, `mu`, `secMap`, `keys`, addresses, `networks`), `Register`, `configure`, `isIPv6Transport`, `DiscoverNew`.
- **Dependencies:** `discoverapi`, `driverapi`, `scope`.
- **Integration role:** Entry point connecting swarm/discovery events to overlay runtime state and encryption key management.
- **Risks:** `nodeJoin` ignores parse errors for bind address and only hard-validates advertise address.
- **Study notes:** Lock hierarchy is documented inline and is critical for avoiding deadlocks.

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/overlay/overlay.pb.go`
- **Purpose:** Generated protobuf codec/runtime for `PeerRecord`.
- **Important symbols/config:** `PeerRecord` getters, marshal/unmarshal, size/skip helpers, error constants.
- **Dependencies:** `gogo/protobuf`.
- **Integration role:** Serialization layer used for peer table exchange (`Join` and event decode/unmarshal).
- **Risks:** Generated code should not be edited manually; behavior tied to generator/runtime versions.
- **Study notes:** Treat as derived artifact from `overlay.proto` and regeneration command in `overlay.go`.

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/overlay/overlay.proto`
- **Purpose:** Source schema for overlay peer advertisement record.
- **Important symbols/config:** `message PeerRecord { endpoint_ip, endpoint_mac, tunnel_endpoint_ip }`; gogoproto options enabling custom marshal/string methods.
- **Dependencies:** `gogo.proto`.
- **Integration role:** Defines wire contract for peer dissemination in network DB.
- **Risks:** Field/name changes are compatibility-sensitive across cluster nodes.
- **Study notes:** `customname` options map snake_case fields to Go exported names.

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/overlay/overlay_test.go`
- **Purpose:** Basic unit tests for driver registration and `Type()`.
- **Important symbols/config:** `driverTester` mock registerer, `TestOverlayInit`, `TestOverlayType`.
- **Dependencies:** `driverapi`, `plugingetter`.
- **Integration role:** Guards plugin registration contract and basic identity.
- **Risks:** Narrow scope; does not test runtime behavior.
- **Study notes:** Ensures no unexpected network allocator registration.

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/overlay/peer.go`
- **Purpose:** Converts serialized `PeerRecord` bytes into validated typed `Peer`.
- **Important symbols/config:** `OverlayPeerTable`, `Peer` struct, `UnmarshalPeerRecord`.
- **Dependencies:** protobuf, `netip`, `hashable.ParseMAC`.
- **Integration role:** Shared decode path for table-event processing and validation boundaries.
- **Risks:** Strict parsing means malformed records are dropped with explicit errors.
- **Study notes:** Distinguishes endpoint address prefix vs tunnel endpoint host address.

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/overlay/peerdb.go`
- **Purpose:** In-memory peer database with cardinality tracking, plus kernel neighbor/FDB programming and restoration logic.
- **Important symbols/config:** `peerEntry`, `peerMap` (`SetMatrix`-backed), `peerAdd`, `peerDelete`, `addNeighbor`, `deleteNeighbor`, `initSandboxPeerDB`.
- **Dependencies:** `setmatrix`, `osl` neighbor APIs, `countmap` via `n.fdbCnt`, secure path into encryption setup/removal.
- **Integration role:** Bridges control-plane peer events to dataplane reachability state; handles transient duplicate-IP cases.
- **Risks:** Duplicate-IP transient handling is complex; neighbor-programming errors can leave DB/kernel temporarily divergent; relies on caller-side serialization guarantees for init-vs-update.
- **Study notes:** Local peers use invalid `vtep` sentinel and are persisted in DB but not tunnel-programmed.


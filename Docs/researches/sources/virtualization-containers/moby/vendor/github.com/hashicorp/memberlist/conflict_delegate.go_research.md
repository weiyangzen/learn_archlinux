# Research: sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/conflict_delegate.go

Source group: `group-033494-65e4af27d1f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/.gitignore`
- **Purpose:** Ignore Go build/test artifacts and local tooling dirs for this vendored library.
- **Important patterns:** `*.o/*.a/*.so`, `_obj/_test`, `*.cgo*`, `_testmain.go`, `*.test`, `.vagrant/`.
- **Integration role:** Keeps upstream repo clean; mostly irrelevant at Moby runtime because this is vendored source.
- **Risks/study notes:** If vendored updates regenerate files with new suffixes, ignore rules may lag and create noisy diffs.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/.go-version`
- **Purpose:** Pins Go toolchain expectation to `1.20` for upstream development.
- **Integration role:** Signals compatibility baseline for tests/lint in this vendored copy.
- **Risks/study notes:** Potential mismatch with README’s older minimum-Go claim; verify actual CI/toolchain in parent project.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/.golangci.yml`
- **Purpose:** Linter runtime/issue policy.
- **Important config:** `version: "2"`, no issue caps, `timeout: 10m`, `concurrency: 4`.
- **Integration role:** Upstream quality gate; not directly enforced unless this vendored module is linted separately.
- **Risks/study notes:** No per-linter tuning shown here; likely relies on golangci defaults or additional config elsewhere.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/CHANGELOG.md`
- **Purpose:** Release notes skeleton (`Unreleased` with empty subsections).
- **Integration role:** Metadata only.
- **Risks/study notes:** Empty sections suggest pending updates or stripped changelog context in vendored snapshot.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/LICENSE`
- **Purpose:** MPL-2.0 license text (copyright IBM 2013/2025).
- **Integration role:** Governs redistribution/modification obligations for this vendored code.
- **Risks/study notes:** MPL is file-level copyleft; downstream modifications to covered files require compliant source availability/notices.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/Makefile`
- **Purpose:** Common dev targets for test/lint/coverage/format.
- **Important targets:** `test`, `integ` (`INTEG_TESTS=yes`), `subnet` setup script, `vet`, `cov`, `format`.
- **Dependencies:** Go toolchain, `test/setup_subnet.sh`.
- **Risks/study notes:** `test` depends on subnet setup; can fail in constrained environments.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/README.md`
- **Purpose:** High-level design/use docs for gossip membership and failure detection.
- **Important content:** SWIM + Lifeguard positioning, example API usage (`Create`, `Join`, `Members`), metrics backend migration notes.
- **Integration role:** Primary operator/developer guidance for integrating memberlist.
- **Risks/study notes:** Contains time-sensitive migration statements (e.g., mid/end-2025 defaults); verify against actual code behavior in this snapshot.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/alive_delegate.go`
- **Purpose:** Extension hook for application-level filtering of incoming alive messages.
- **Important symbol:** `AliveDelegate.NotifyAlive(peer *Node) error`.
- **Integration role:** Called during `aliveNode`; non-nil error rejects peer adoption.
- **Risks/study notes:** Delegate must be safe and fast; rejecting valid peers can partition clusters.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/awareness.go`
- **Purpose:** Tracks local “health awareness” score and scales timeouts.
- **Important symbols:** `awareness.score/max`, `ApplyDelta`, `ScaleTimeout`, `GetHealthScore`.
- **Dependencies:** `sync`, `time`, `go-metrics/compat`.
- **Integration role:** Probe cadence/backoff and health telemetry in failure detection loops.
- **Risks/study notes:** Coarse linear timeout scaling (`timeout*(score+1)`); aggressive deltas can reduce responsiveness.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/broadcast.go`
- **Purpose:** Internal broadcast item type and enqueue/collect logic (including user delegate piggyback).
- **Important symbols:** `memberlistBroadcast`, `Invalidates`, `queueBroadcast`, `getBroadcasts`.
- **Dependencies:** `TransmitLimitedQueue`, `Delegate.GetBroadcasts`.
- **Integration role:** Core gossip dissemination path for membership and user messages.
- **Risks/study notes:** Encoding failures are logged then dropped; caller gets no hard failure signal.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/config.go`
- **Purpose:** Central runtime configuration for protocol, transport, gossip, security, delegates, logging.
- **Important config blocks:** timeouts/intervals, retransmit/suspicion multipliers, encryption/keyring, labels, CIDR allowlist, queue sizes.
- **Integration role:** Consumed at memberlist creation and throughout probe/gossip/send/merge behavior.
- **Risks/study notes:** Large surface with interdependent knobs; unsafe settings (e.g., no encryption on public IPs, too small buffers) affect correctness/perf.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/conflict_delegate.go`
- **Purpose:** Hook for name-conflict detection (same node name, different address).
- **Important symbol:** `ConflictDelegate.NotifyConflict(existing, other *Node)`.
- **Integration role:** Triggered in `aliveNode` when conflicting address update is not reclaim-eligible.
- **Risks/study notes:** Observer-only callback; conflict resolution policy is external.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/delegate.go`
- **Purpose:** Main app delegate interface for metadata, user messaging, and push/pull user-state exchange.
- **Important methods:** `NodeMeta`, `NotifyMsg`, `GetBroadcasts`, `LocalState`, `MergeRemoteState`.
- **Integration role:** Thread-safe extension boundary into gossip and anti-entropy data plane.
- **Risks/study notes:** Blocking `NotifyMsg`/`GetBroadcasts` harms UDP receive loop and can degrade cluster health.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/event_delegate.go`
- **Purpose:** Membership event callbacks and channel-based adapter.
- **Important symbols:** `EventDelegate`, `ChannelEventDelegate`, `NodeEventType`, `NodeEvent`.
- **Integration role:** Emits join/leave/update to client code.
- **Risks/study notes:** Channel delegate can block if consumer is slow; code copies `Node` value to reduce mutation risk.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/keyring.go`
- **Purpose:** Manage encryption keys (primary + secondary) for message crypto.
- **Important symbols:** `NewKeyring`, `ValidateKey`, `AddKey`, `UseKey`, `RemoveKey`, `GetKeys`.
- **Integration role:** Used by packet/stream encryption-decryption paths and key rotation flows.
- **Risks/study notes:** `GetKeys` returns internal slice (no copy), so external mutation could violate encapsulation/thread safety expectations.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/label.go`
- **Purpose:** Add/remove label framing on packets/streams for logical cluster separation and auth data binding.
- **Important symbols:** `LabelMaxSize=255`, `Add/RemoveLabelHeaderToPacket/Stream`, `makeLabelHeader`.
- **Dependencies:** `bufio`, `net`, `io`, `peekedConn`.
- **Integration role:** Wrapped transport enforces inbound/outbound label matching.
- **Risks/study notes:** Truncated header handling is strict (drop connection/packet); misconfigured labels isolate nodes.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/logging.go`
- **Purpose:** Small helpers to standardize source-address logging fields.
- **Important symbols:** `LogAddress`, `LogStringAddress`, `LogConn`.
- **Integration role:** Improves diagnostics across networking code.
- **Risks/study notes:** No major risk; nil/empty handled explicitly.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/memberlist.go`
- **Purpose:** Core `Memberlist` type lifecycle: create/join/leave/shutdown, transport setup, advertise resolution, send APIs.
- **Important symbols:** `Memberlist` fields, `Create`, `Join`, `UpdateNode`, `SendBestEffort`, `SendReliable`, `Leave`, `Shutdown`.
- **Dependencies:** config, transport abstractions, DNS (`miekg/dns`), metrics, sockaddr, multierror.
- **Integration role:** Entry point orchestrating background listeners/handlers and cluster membership API.
- **Risks/study notes:** Concurrency-heavy state; mis-sequencing (`Leave` after `Shutdown`) panics; public-bind-without-encryption warning indicates security footgun.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/merge_delegate.go`
- **Purpose:** Optional veto hook for join-time cluster merges.
- **Important symbol:** `MergeDelegate.NotifyMerge(peers []*Node) error`.
- **Integration role:** Invoked during join push/pull, not periodic anti-entropy.
- **Risks/study notes:** Over-strict policy can prevent legitimate joins; does not protect passive merge paths outside join.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/mock_transport.go`
- **Purpose:** In-memory/mock transport network for testing transport/protocol behavior.
- **Important symbols:** `MockNetwork`, `MockTransport`, `MockAddress`, `getPeer`.
- **Dependencies:** `net.Pipe`, channels.
- **Integration role:** Implements `NodeAwareTransport` without real sockets for deterministic tests.
- **Risks/study notes:** No latency/loss simulation by default; may hide real-network failure modes.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/net.go`
- **Purpose:** Protocol message types/structs and core packet/stream handling, encoding pipeline, compression/encryption/CRC flow.
- **Important symbols:** protocol constants (`ProtocolVersion*`), `messageType`, handlers (`handlePing`, `handleAlive`, etc.), send/read helpers.
- **Dependencies:** msgpack codec, crc32, metrics, config security/label settings.
- **Integration role:** Main wire-protocol engine for gossip, probes, push/pull, user messaging.
- **Risks/study notes:** Complex branching around compatibility/encryption/labels; queue overflow drops messages; correctness depends on tight coupling with `state.go`.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/net_transport.go`
- **Purpose:** Real TCP/UDP transport implementation.
- **Important symbols:** `NetTransportConfig`, `NetTransport`, `NewNetTransport`, listeners, `FinalAdvertiseAddr`, `Shutdown`.
- **Dependencies:** stdlib net, go-sockaddr private-IP discovery, metrics.
- **Integration role:** Default transport created when no custom transport supplied.
- **Risks/study notes:** Dynamic bind with multi-socket setup can be racy (handled by retries elsewhere); UDP buffer sizing may fail on restricted systems.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/peeked_conn.go`
- **Purpose:** Wrapper net.Conn that replays bytes already peeked by `bufio.Reader`.
- **Important symbol:** `peekedConn.Read`.
- **Integration role:** Enables label sniffing without losing buffered bytes on stream path.
- **Risks/study notes:** Simple and robust; borrowed Apache-2.0 code provenance is documented.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/ping_delegate.go`
- **Purpose:** Optional RTT/payload hook for direct UDP ping acks.
- **Important methods:** `AckPayload`, `NotifyPingComplete`.
- **Integration role:** Called from probing path when ack received.
- **Risks/study notes:** Not applied to indirect/TCP fallback probes; consumers must interpret metrics accordingly.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/queue.go`
- **Purpose:** Transmit-limited prioritized broadcast queue with invalidation and dedupe semantics.
- **Important symbols:** `TransmitLimitedQueue`, `Broadcast`, `NamedBroadcast`, `UniqueBroadcast`, `GetBroadcasts`.
- **Dependencies:** `google/btree`, mutex.
- **Integration role:** Governs gossip dissemination fairness, ordering, and retransmit limits.
- **Risks/study notes:** Priority by low-transmit then larger messages then newer IDs; unusual ordering can surprise expectations; internal mutation during traversal guarded by panic.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/security.go`
- **Purpose:** Message encryption/decryption utilities (AES-GCM), versioned framing, optional PKCS7 handling for v0.
- **Important symbols:** `encryptPayload`, `decryptPayload`, `encryptOverhead`, `encryptedLength`.
- **Dependencies:** `crypto/aes`, `cipher`, `rand`.
- **Integration role:** Used for UDP payload and stream state protection with authenticated associated data (labels/headers).
- **Risks/study notes:** Supports legacy version 0 padding path; key mismanagement or mismatched auth data causes hard decode failure.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/state.go`
- **Purpose:** Membership state machine and periodic maintenance (probe/gossip/push-pull scheduling).
- **Important symbols:** `Node`, `nodeState`, `probeNode`, `aliveNode`, `suspectNode`, `deadNode`, `mergeState`, ack handler machinery.
- **Dependencies:** metrics, timers, randomization, config/delegates.
- **Integration role:** Heart of failure detection, refutation, dissemination, and event emission.
- **Risks/study notes:** High concurrency and subtle timing logic; false positives possible under severe packet loss/slow handlers despite awareness/indirect checks.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/suspicion.go`
- **Purpose:** Adaptive suspect timeout that accelerates with independent confirmations.
- **Important symbols:** `suspicion`, `newSuspicion`, `Confirm`, `remainingSuspicionTime`.
- **Dependencies:** atomics, timers, logarithmic scaling.
- **Integration role:** Backing timer for suspect->dead transition in `state.go`.
- **Risks/study notes:** Confirmation map is not mutex-protected; expected call pattern should avoid races, but worth validating under concurrent confirms.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/tag.sh`
- **Purpose:** Release tagging helper script.
- **Important behavior:** Requires `VERSION`; creates signed empty commit and signed tag using key `348FFC4C`.
- **Integration role:** Upstream release ops, not runtime.
- **Risks/study notes:** Assumes local git state/signing key availability; hardcoded key/user flow may not match downstream maintainers.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/todo.md`
- **Purpose:** Backlog notes (dynamic RTT and MTU discovery).
- **Integration role:** Signals known future optimization areas.
- **Risks/study notes:** Indicates current probing/packet sizing is static/config-driven, not auto-tuned.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/transport.go`
- **Purpose:** Transport abstraction contracts and wrappers.
- **Important symbols:** `Transport`, `NodeAwareTransport`, `Address`, `shimNodeAwareTransport`, `labelWrappedTransport`.
- **Integration role:** Decouples protocol logic from socket implementation; enables custom transports and label injection.
- **Risks/study notes:** `IngestionAwareTransport` marked deprecated; consumers should avoid new dependencies on it.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/memberlist/util.go`
- **Purpose:** Shared protocol/math/helpers: encoding, scaling formulas, node selection/shuffle, compound/compress utilities, address parsing.
- **Important symbols:** `encode/decode`, `suspicionTimeout`, `retransmitLimit`, `kRandomNodes`, `makeCompoundMessage(s)`, `compressPayload`, `ensurePort`.
- **Dependencies:** msgpack codec, LZW, random seed package.
- **Integration role:** Cross-cutting helpers used by networking, gossip queueing, scheduling.
- **Risks/study notes:** Compression uses LZW (CPU/bandwidth tradeoff); random selection is probabilistic and may be less exhaustive in very small edge cases.


# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/keymanager/keymanager.go

Source group: `group-033805-86d97d4c9d01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/keymanager/keymanager.go`

### Purpose
Implements SwarmKit manager-side symmetric key lifecycle for agent networking security: key allocation, periodic rotation, and persistence/distribution through cluster state (`NetworkBootstrapKeys`). It supports bootstrap material for both gossip control-plane encryption and IPsec overlay data-plane encryption.

### Important Symbols and Configuration
- `Config`
  - `ClusterName`: cluster lookup key in store.
  - `Keylen`: raw key byte length (default `16`).
  - `RotationInterval`: ticker period (default `12h`).
  - `Subsystems`: allowed subsystems (`networking:gossip`, `networking:ipsec`).
- Constants
  - `DefaultKeyLen = 16`
  - `DefaultKeyRotationInterval = 12 * time.Hour`
  - `keyringSize = 3` (per-subsystem retained keys target)
- `subsysToAlgo`
  - Maps both subsystems to `api.AES_128_GCM`.
- `KeyManager`
  - Holds config, memory store, in-memory `keyRing`, run context/cancel, mutex.
- `keyRing`
  - `lClock` Lamport-style monotonic counter persisted to cluster.
  - `keys` slice of `*api.EncryptionKey`.
- Core methods
  - `New`: validates subsystem list, seeds Lamport skew via `genSkew`.
  - `allocateKey`: CSPRNG key generation + Lamport increment.
  - `Run`: initial load/bootstrap + rotation loop.
  - `rotateKey`: trims/extends per-subsystem key sets and writes back.
  - `updateKey`: transactional store update of clock + key list.
  - `Stop`: cancels running loop.
  - `genSkew`: random initial 16-bit offset for Lamport clock.

### Dependencies
- Internal:
  - `github.com/moby/swarmkit/v2/api` (`EncryptionKey`, algorithms, `Cluster`)
  - `github.com/moby/swarmkit/v2/manager/state/store` (cluster read/write transactions)
  - `github.com/moby/swarmkit/v2/log`
- Stdlib:
  - `context`, `sync`, `time`, `crypto/rand`, `encoding/binary`
- External:
  - `github.com/pkg/errors`

### Integration Role
This file is a manager control-loop component that keeps cluster-wide bootstrap encryption keys current and stored in Raft-backed cluster state. Agents consume these keys to maintain secure inter-agent communication across key transitions (old/current overlap). It bridges runtime key generation and persistent cluster config fields:
- `Cluster.EncryptionKeyLamportClock`
- `Cluster.NetworkBootstrapKeys`

### Risks / Edge Cases
- `clusters[0]` access assumes at least one matching cluster exists; no guard for empty result.
- `panic` paths on entropy/read failure and on missing bootstrap keys during rotate; hard-fail behavior may terminate process.
- `Run` ignores returned error from `rotateKey` in ticker loop.
- `Stop` only checks `cancel != nil`; no explicit state reset after stop.
- Rotation trimming logic intends oldest-key removal but index handling (`range keys[1:]` with `min` initialized to `0`) is subtle and worth close verification.
- Comment says “latest and one before” retained, but `keyringSize=3` means potentially two previous + new before next trim cycle.

### Study Notes
- Key continuity strategy: maintain a small per-subsystem ring so agents can decrypt during rollout lag.
- Lamport clock is used as ordering metadata rather than wall-clock timestamps.
- Initial key bootstrap creates `keyringSize` keys per subsystem immediately, then persists.
- Subsystem extensibility is constrained by explicit validation plus `subsysToAlgo` map; adding new subsystem requires changes in both places.


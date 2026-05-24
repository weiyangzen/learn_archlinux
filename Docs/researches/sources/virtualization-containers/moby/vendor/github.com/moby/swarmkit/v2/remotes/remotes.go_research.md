# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/remotes/remotes.go

Source group: `group-033834-b4c19c9c5cd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/remotes/remotes.go`

### Purpose
Implements a thread-safe remote-peer selector for SwarmKit using weighted random choice. It tracks per-peer health/quality via observations, then biases future peer selection accordingly.

### Important Symbols / Configuration
- `Remotes` interface: contract for `Weights`, `Select`, `Observe`, `ObserveIfExists`, `Remove`.
- `NewRemotes(peers ...api.Peer)`: initializes peers with strong positive prior (`DefaultObservationWeight = 10`).
- `remotesWeightedRandom`: concrete implementation with:
  - `remotes map[api.Peer]int` current weights
  - `mu sync.Mutex` for concurrency safety
  - reusable `cdf []float64`, `peers []api.Peer` buffers for selection.
- `Select(excludes ...string)`:
  - Excludes by either `peer.NodeID` or `peer.Addr`.
  - Negative weights are treated as `0` during sampling.
  - Adds `bias = 0.001` so zero-weight peers still get nonzero probability.
  - Returns `errRemotesUnavailable` if nothing selectable.
- Weight update controls:
  - `remoteWeightSmoothingFactor = 0.5` (exponential smoothing)
  - `remoteWeightMax = 1 << 8` (clamp to `[-256, 256]`)
  - `clip()` handles NaN and range clamping.
- `observe(peer, weight)` computes `wn = α*w1 + (1-α)*w0`, then stores `ceil(wn)`.

### Dependencies
- Stdlib: `fmt`, `math`, `math/rand`, `sort`, `sync`.
- SwarmKit API: `github.com/moby/swarmkit/v2/api` for `api.Peer`.

### Integration Role
Likely used by swarm control-plane/client connection logic to pick a remote manager/peer while adapting to success/failure signals over time. `Observe` and `ObserveIfExists` let higher layers feed connection outcomes back into routing preference.

### Risks / Edge Cases
- Uses global `math/rand` source; deterministic seed behavior depends on process-level seeding elsewhere.
- `map[api.Peer]int` keys require exact struct equality; subtle field differences can create duplicate logical peers.
- `ceil` after smoothing can bias small positive values upward.
- Negative observations do not create negative selection probability directly; sampling floors them to zero plus tiny bias, so “bad” peers are deprioritized but not fully excluded.
- Exclusion API is stringly-typed (`NodeID` or `Addr`), making collisions/ambiguity possible if formats overlap.

### Study Notes
- Selection is CDF + binary search weighted sampling (`O(n)` build + `O(log n)` pick).
- Smoothing factor `0.5` means new observation and prior weight contribute equally each update.
- `ObserveIfExists` is a guardrail for stale peers, avoiding accidental insertion during feedback paths.
- Comments mention future alternatives (reservoir/exponential-distribution sampling, forward decay), indicating current algorithm is intentionally pragmatic rather than theoretically finalized.


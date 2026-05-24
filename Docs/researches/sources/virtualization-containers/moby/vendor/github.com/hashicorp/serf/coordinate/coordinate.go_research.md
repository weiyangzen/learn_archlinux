# Research: sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/coordinate/coordinate.go

Source group: `group-033496-f55cfd56a84d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/coordinate/client.go`

**Purpose**
- Implements `Client`, the mutable state machine that learns a node’s network coordinate from peer coordinates + observed RTTs (Vivaldi core + extra adjustment + gravity).

**Important symbols / configuration**
- `Client` fields: `coord`, `origin`, `config`, `adjustmentSamples`, `latencyFilterSamples`, `stats`, `mutex`.
- `NewClient(config)` validates `Dimensionality > 0`, allocates sliding windows/maps.
- `Update(node, other, rtt)` is the main learning path:
  - validates coordinate compatibility/validity (`checkCoordinate`)
  - validates RTT range (`0 <= rtt <= 10s`, with metric for zero RTT)
  - applies `latencyFilter` (median of recent samples per peer)
  - runs `updateVivaldi`, `updateAdjustment`, `updateGravity`
  - resets coordinate on invalid numeric state and increments `stats.Resets`.
- `DistanceTo`, `GetCoordinate`, `SetCoordinate`, `ForgetNode`, `Stats` expose state safely.

**Dependencies**
- Internal: `Coordinate` math (`DistanceTo`, `ApplyForce`, `rawDistanceTo`, validity checks), `Config`.
- Stdlib: `sync`, `sort`, `math`, `time`, `fmt`.
- External: `github.com/hashicorp/go-metrics/compat` for zero-RTT counter.

**Integration role**
- Core runtime API for coordinate convergence; likely called by higher-level Serf membership/gossip flows when RTT probes and peer coordinates are exchanged.

**Risks / edge cases**
- `Update` rejects RTTs above 10s; very slow links are treated as invalid input.
- Median filter keeps per-node history map; long-lived high-churn node IDs can grow memory.
- Reset-on-invalid avoids NaN/Inf propagation but can hide persistent instability/tuning issues.
- Method name typo `updateVivialdi` (spelling) is harmless but easy to miss when grepping.

**Study notes**
- Coordinate updates are fully lock-protected; getters clone state to avoid aliasing.
- Error/weight computation uses local/remote error blending; confidence drives step size.


### FILE: `sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/coordinate/config.go`

**Purpose**
- Defines tunable parameters for the coordinate algorithm and provides a default preset.

**Important symbols / configuration**
- `Config` fields:
  - geometry/initialization: `Dimensionality`, `HeightMin`
  - Vivaldi tuning: `VivaldiErrorMax`, `VivaldiCE`, `VivaldiCC`
  - extensions/stability: `AdjustmentWindowSize`, `LatencyFilterSize`, `GravityRho`
  - observability: `MetricLabels`
- `DefaultConfig()` values: 8D embedding, median filter size 3, adjustment window 20, gravity rho 150, CE/CC 0.25.

**Dependencies**
- External metrics label type from `github.com/hashicorp/go-metrics/compat`.

**Integration role**
- Shared immutable tuning object consumed by `Client` and `Coordinate` creation/updates.

**Risks / edge cases**
- Poor tuning can cause slow convergence, oscillation, or frequent resets.
- `AdjustmentWindowSize == 0` disables adjustment path entirely (intentional behavior).
- Comment says “metricLabels” while field is `MetricLabels` (doc/code naming mismatch).

**Study notes**
- Comments tie settings to cited Vivaldi/network-coordinate literature; defaults are generic, not cluster-specific.


### FILE: `sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/coordinate/coordinate.go`

**Purpose**
- Defines coordinate data model and pure math operations (distance, force application, vector helpers).

**Important symbols / configuration**
- `Coordinate` fields: `Vec`, `Error`, `Adjustment`, `Height` (all serializable/public).
- `NewCoordinate(config)` initializes origin vector, `Error=VivaldiErrorMax`, `Height=HeightMin`.
- `DistanceTo(other)` returns RTT estimate as `time.Duration`, including both sides’ adjustments when positive.
- `ApplyForce(config, force, other)` moves vector toward/away from `other`; updates `Height` with floor at `HeightMin`.
- Compatibility and validity:
  - `IsCompatibleWith` (dimension check)
  - `IsValid` + `componentIsValid` (reject NaN/Inf)
  - incompatible ops panic with `DimensionalityConflictError`.
- `unitVectorAt` handles coincident points via random unit direction fallback.

**Dependencies**
- Stdlib math/time/rand only; no external deps in this file.

**Integration role**
- Computational engine used by `Client` update routines; also supports serialization-friendly coordinate exchange.

**Risks / edge cases**
- Dimension mismatch panics (callers must validate compatibility).
- Random fallback path (`unitVectorAt`) introduces nondeterminism unless RNG seed is controlled.
- Duration conversion from float seconds can lose precision and may overflow only at extremely large values.

**Study notes**
- `rawDistanceTo` = Euclidean vector distance + both heights; `Adjustment` is layered later in `DistanceTo`.
- Height term models non-Euclidean latency effects (access-link component).


### FILE: `sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/coordinate/phantom.go`

**Purpose**
- Provides simulation/test utilities for synthetic topologies, convergence runs, and error evaluation.

**Important symbols / configuration**
- Topology generators:
  - `GenerateLine`, `GenerateGrid`, `GenerateSplit`, `GenerateCircle`, `GenerateRandom`
  - all return symmetric truth RTT matrices.
- `GenerateClients(nodes, config)` creates many `Client` instances.
- `Simulate(clients, truth, cycles)` performs randomized peer observations and calls `Client.Update`.
- `Evaluate(clients, truth)` computes pairwise relative error summary in `Stats{ErrorMax, ErrorAvg}` and prints it.

**Dependencies**
- Internal: `Client`, `Coordinate` API.
- Stdlib: `math`, `math/rand`, `time`, `fmt`.

**Integration role**
- Non-production helper layer for algorithm validation/tuning experiments and deterministic benchmarking scenarios.

**Risks / edge cases**
- Uses global RNG seed (`rand.Seed(1)`) in multiple functions, which affects global randomness state.
- `GenerateSplit` boundary logic uses `<= split`; with odd/even node counts, partition membership may be slightly non-intuitive.
- `Evaluate` divides by `actual`; zero RTT entries (e.g., diagonal) are skipped by loop shape, but malformed truth data with zero off-diagonals would be problematic.
- `Evaluate` has side-effect logging (`fmt.Printf`), which may be undesirable in library-only contexts.

**Study notes**
- Deterministic seeding is intentional for reproducible simulations, including random vector fallback in coordinate math.
- Useful for quick sanity checks of config changes without external cluster deployment.


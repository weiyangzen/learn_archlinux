# Research: sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/client/getentries.go

Source group: `group-033416-aece0bbb56bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/client/getentries.go`

- **Purpose**: Fetches CT log entries from RFC6962 `get-entries` and optionally parses each entry into `ct.LogEntry`.
- **Important symbols/config**:
  - `GetRawEntries(ctx, start, end)` validates range (`end >= 0`, `start <= end`), builds query params, calls `GetAndParse`.
  - `GetEntries(ctx, start, end)` wraps `GetRawEntries`, then converts each leaf via `ct.LogEntryFromLeaf(index, &entry)`.
  - Fatal parse handling is gated by `x509.IsFatal(err)`; fatal parse errors abort entire call.
- **Dependencies**:
  - `ct` package types/paths (`ct.GetEntriesResponse`, `ct.GetEntriesPath`, `ct.LogEntryFromLeaf`).
  - `LogClient.GetAndParse` from embedded JSON client stack.
  - `x509.IsFatal` error classification.
- **Integration role**: Read path for log traversal/auditing. `GetRawEntries` is lower-level and resilient option; `GetEntries` is convenience API with stricter failure behavior.
- **Risks/edge cases**:
  - `GetEntries` may fail whole batch on one fatal cert parse.
  - Non-fatal parse errors are effectively tolerated while still assigning returned `logEntry`; behavior depends on `ct.LogEntryFromLeaf` contract.
  - Large `[start,end]` windows can imply high memory/use due to full slice materialization.
- **Study notes**:
  - Prefer `GetRawEntries` + per-entry handling for robust crawlers.
  - Confirm expected nil/error behavior of `ct.LogEntryFromLeaf` under malformed leaves when building tooling.

---

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/client/logclient.go`

- **Purpose**: Core CT log client implementation for add/read/proof endpoints, with optional signature verification via configured verifier/public key.
- **Important symbols/config**:
  - `type LogClient struct { jsonclient.JSONClient }` embeds transport/parsing/retry behavior.
  - `New(uri, hc, opts)` constructs with `jsonclient.New`; `opts.PublicKeyDER` enables signature verification.
  - `addChainWithRetry(...)` posts add-chain request, parses SCT response signature (`tls.Unmarshal`), decodes extensions (base64), verifies SCT.
  - Read endpoints: `GetSTH`, `GetSTHConsistency`, `GetProofByHash`, `GetAcceptedRoots`, `GetEntryAndProof`.
  - Verification helpers: `VerifySTHSignature`, `VerifySCTSignature` no-op if `Verifier == nil`.
  - `RspError` aliases `jsonclient.RspError` to carry HTTP status/body with parse/verify errors.
- **Dependencies**:
  - CT domain types/constants from `certificate-transparency-go`.
  - `jsonclient` for HTTP + JSON handling and retry.
  - `tls.Unmarshal` for SCT signature structure.
  - `base64` encoding/decoding for hashes, roots, extensions.
- **Integration role**: Primary boundary between callers and RFC6962 endpoints; normalizes request params, converts/validates response structures, and centralizes verification.
- **Risks/edge cases**:
  - If verifier/public key not configured, cryptographic checks are skipped silently (by design).
  - Verification depends on reconstructing `MerkleTreeLeaf`; mismatch in extensions/timestamp/entry-type causes failures.
  - `GetAcceptedRoots` and add-chain parse paths are sensitive to malformed base64 server data.
- **Study notes**:
  - Inspect `jsonclient` retry/backoff semantics to understand reliability characteristics.
  - For security-sensitive consumers, ensure `opts.PublicKeyDER` is set and verifier is active.

---

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/client/multilog.go`

- **Purpose**: Adds temporal-sharding support across multiple CT logs; routes submissions by certificate `NotAfter` and aggregates roots across shards.
- **Important symbols/config**:
  - `TemporalLogConfigFromFile(filename)` loads `configpb.TemporalLogConfig` from text or binary protobuf.
  - `TemporalLogClient{Clients, intervals}` holds shard clients + validated time intervals.
  - `NewTemporalLogClient(cfg, hc)` validates shard contiguity/chronology and builds per-shard `LogClient` with `UserAgent: "ct-go-multilog/1.0"` and shard public key.
  - `IndexByDate(when)` selects shard interval (`lower <= when < upper` semantics via checks).
  - `addChain(...)` parses first cert, uses `cert.NotAfter` to route to shard.
  - `GetAcceptedRoots` fetches roots concurrently and deduplicates by SHA-256 of DER.
- **Dependencies**:
  - Protobuf config (`configpb`), `prototext`/`proto` parsing.
  - `x509.ParseCertificate` for routing metadata.
  - Underlying `LogClient` for actual CT API calls.
- **Integration role**: Abstraction layer for “temporal logs” so caller code can use one client interface (`AddLogClient`) across sharded and non-sharded deployments.
- **Risks/edge cases**:
  - Routing correctness hinges on config interval boundaries and `NotAfter` semantics.
  - Misconfigured/non-contiguous shards are rejected at construction.
  - `GetAcceptedRoots` parallel fetch returns first encountered error; partial results are dropped.
  - Goroutines rely on caller context cancellation behavior in downstream HTTP calls.
- **Study notes**:
  - Verify shard boundary conventions in deployment configs (inclusive start, exclusive limit).
  - Confirm whether routing by `NotAfter` is the intended policy for all certificate profiles in this environment.


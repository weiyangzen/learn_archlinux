# Research: sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/storage/azblob/blob/retry_reader.go

Source group: `group-032876-19c48e62dff3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/storage/azblob/blob/client.go`
- **Purpose:** Primary high-level blob client wrapper over generated Azure Blob REST client, including client construction (AAD/shared key/SAS/connection string), blob operations, SAS generation, and parallel download helpers.
- **Important symbols/config:**
  - `Client` (`base.Client[generated.BlobClient]`) and constructors: `NewClient`, `NewClientWithNoCredential`, `NewClientWithSharedKeyCredential`, `NewClientFromConnectionString`.
  - URL mutators: `WithSnapshot`, `WithVersionID`.
  - Data/control APIs: `Delete`, `Undelete`, `SetTier`, `GetProperties`, `SetHTTPHeaders`, `SetMetadata`, `CreateSnapshot`, copy/tag/immutability/legal-hold/account-info methods.
  - Download path: `downloadBuffer` + `DownloadStream` + `DownloadBuffer` + `DownloadFile`.
  - Defaults rely on `DefaultDownloadBlockSize` and `CountToEnd`.
- **Dependencies:** `azcore` pipeline/runtime, shared auth policies (`shared.NewStorageChallengePolicy`), internal generated REST client, SAS package, `shared.DoBatchTransfer`, `streaming.NewResponseProgress`.
- **Integration role:** This is the package’s operational façade; higher layers call here, while this file delegates wire-level behavior to `internal/generated` and normalization helpers in `models.go`.
- **Risks/edge cases:**
  - `DownloadFile` truncates target file to expected size; destructive if caller points at wrong file/range.
  - Parallel progress callback is mutex-protected and invoked inline; slow callback can throttle throughput.
  - `GetSASURL` only works with shared key credential; runtime error otherwise (`MissingSharedKeyCredential`).
  - Snapshot parsing in `GetSASURL` silently falls back to zero time on parse failure.
- **Study notes:** Follow one end-to-end flow (`DownloadFile` -> `downloadBuffer` -> `DownloadStream` -> retry reader) to understand retry/chunk semantics and where access conditions/CPK are propagated.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/storage/azblob/blob/constants.go`
- **Purpose:** Public constants/type aliases exposing blob enums, defaults, and transfer validation abstractions while mapping to generated/internal types.
- **Important symbols/config:**
  - Core constants: `CountToEnd=0`, `SnapshotTimeFormat`, `DefaultDownloadBlockSize=4MB`, `DefaultConcurrency`.
  - Enum aliases + `Possible*Values()` helpers (`BlobType`, `AccessTier`, `RehydratePriority`, `CopyStatusType`, etc.).
  - Validation abstractions: `TransferValidationType*`, `SourceContentValidationType*` with sealed-style interface (`notPubliclyImplementable`).
- **Dependencies:** `internal/generated`, `internal/exported`, `internal/shared`.
- **Integration role:** Stabilizes API surface for consumers without exposing internal package layout; used across client/options code for typed inputs.
- **Risks/edge cases:**
  - Aliasing generated enums means behavior/value sets track generated code updates.
  - `CountToEnd=0` is semantic, not literal zero-length; misuse can cause logic confusion.
- **Study notes:** Treat this file as compatibility surface; changes here are API-significant even if logic is minimal.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/storage/azblob/blob/models.go`
- **Purpose:** Defines request option models and conversion (`format`) methods from public options into generated request structs/access-condition components.
- **Important symbols/config:**
  - Credential/type aliases: `SharedKeyCredential`, `AccessConditions`, `HTTPRange`, `CPKInfo`, etc.
  - Download option stack: `DownloadStreamOptions`, internal `downloadOptions`, `DownloadBufferOptions`, `DownloadFileOptions`.
  - Per-operation option structs: `DeleteOptions`, `SetTierOptions`, `CreateSnapshotOptions`, copy/tag/immutability/SAS/account-info options.
  - Pattern: `format()` returns generated options + decomposed conditions (lease/modified/CPK/scope).
- **Dependencies:** `internal/exported` formatters (`FormatBlobAccessConditions`, `FormatHTTPRange`), `internal/generated` request types, `internal/shared` tag serialization.
- **Integration role:** Central schema adapter layer between user-facing API and generated REST client signatures.
- **Risks/edge cases:**
  - Many placeholder option types currently `format() -> nil`; future service options may require careful backward compatibility.
  - Several fields are mutually sensitive (`SourceContentMD5`, CPK, access conditions); invalid combos are mostly left for service-side validation.
  - `DeleteOptions.BlobDeleteType` exposes permanent delete semantics; high-impact if set.
- **Study notes:** Reviewing all `format()` methods gives a complete map of which headers/conditions each operation can actually emit.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/storage/azblob/blob/responses.go`
- **Purpose:** Response model surface; mostly type aliases to generated responses plus enriched `DownloadStreamResponse`.
- **Important symbols/config:**
  - `DownloadStreamResponse` embeds generated response and stores retry context (`client`, `getInfo`, `cpkInfo`, `cpkScope`).
  - `NewRetryReader()` reconstructs ranged GETs with `If-Match` ETag to resume safely.
- **Dependencies:** `internal/generated`, local retry reader types (`RetryReader`, `httpGetterInfo`, `DownloadStreamOptions`).
- **Integration role:** Bridges raw response bodies to resilient stream consumption; key reliability entrypoint for large downloads.
- **Risks/edge cases:**
  - Callers should not read `Body` directly after creating retry reader; mixed usage can break assumptions.
  - Resume logic depends on ETag stability; source mutation can fail retries by design (`If-Match` guard).
- **Study notes:** `NewRetryReader` is the contract boundary between network failures and transparent continuation behavior.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/storage/azblob/blob/retry_reader.go`
- **Purpose:** Implements `io.ReadCloser` that retries mid-stream read failures by reissuing ranged GET requests.
- **Important symbols/config:**
  - `RetryReaderOptions`: `MaxRetries`, `OnFailedRead`, `EarlyCloseAsError`.
  - `RetryReader` state: current `HTTPRange`, `countWasBounded`, synchronized `response`.
  - Retry conditions: `net.Error`, `io.ErrUnexpectedEOF`, and optionally “read on closed response body”.
  - Constant `ReadOnClosedBodyMessage` used for string-based detection.
- **Dependencies:** Go `net`/`io`/`sync`, `azcore.ETag`, caller-provided `httpGetter`.
- **Integration role:** Core resilience mechanism used by download APIs to make long reads tolerant of transient network faults.
- **Risks/edge cases:**
  - Early-close retry detection relies on error-message suffix text; brittle if underlying library wording changes.
  - Concurrent `Close`/`Read` is intentionally supported but timing-dependent error classes can vary.
  - Retry budget is finite; persistent faults still surface quickly.
- **Study notes:** Range bookkeeping (`Offset` increment, `Count` decrement) is the critical correctness logic for seamless resume.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/storage/azblob/blob/utils.go`
- **Purpose:** Small utility helpers for object replication header parsing, HTTP header projection, and URL parsing/type aliasing.
- **Important symbols/config:**
  - ORS parsing: `deserializeORSPolicies`.
  - Header mapper: `ParseHTTPHeaders(GetPropertiesResponse)`.
  - URL helpers: `URLParts` alias and `ParseURL`.
- **Dependencies:** `strings`, `sas` package.
- **Integration role:** Supports higher-level response normalization (`DownloadStreamResponse.ObjectReplicationRules`) and URL manipulation in client methods.
- **Risks/edge cases:**
  - `deserializeORSPolicies` assumes key format `or-<policy>_<rule>` and non-nil values; malformed headers could panic (indexing/deref).
  - `ParseHTTPHeaders` is a straight field projection; no validation/normalization.
- **Study notes:** ORS parser is a good candidate for defensive hardening if consuming non-standard/mocked headers.


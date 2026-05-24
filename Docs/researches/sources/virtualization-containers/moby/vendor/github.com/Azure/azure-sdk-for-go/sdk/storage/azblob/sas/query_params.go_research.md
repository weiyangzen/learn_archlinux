# Research: sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/storage/azblob/sas/query_params.go

Source group: `group-032885-40b344e0cec2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `account.go`
**Purpose**
- Implements Account SAS construction/signing for Azure Blob Storage accounts using shared key credentials.
- Normalizes/validates account-level permissions and resource types before signing.

**Important symbols/configuration**
- `AccountSignatureValues`: input model for account SAS (`sv`, `spr`, `st`, `se`, `sp`, `sip`, `srt`, `ses`).
- `SignWithSharedKey(...)`: enforces required fields (`ExpiryTime`, `Permissions`, `ResourceTypes`), defaults `Version`, builds canonical string-to-sign, computes HMAC, returns `QueryParameters`.
- Hardcoded service scope in account SAS signing: `services: "b"` (blob service only in this package path).
- `AccountPermissions` + `String()` / `parseAccountPermissions(...)`: canonical permission order and validation.
- `AccountResourceTypes` + `String()` / `parseAccountResourceTypes(...)`: canonical `s/c/o` resource-type handling.

**Dependencies**
- Internal crypto/helper hooks via `internal/exported` (`ComputeHMACSHA256`, credential accessors).
- Shared SAS primitives from this package: `Protocol`, `IPRange`, `QueryParameters`, `formatTimesForSigning`, `Version`.

**Integration role**
- Produces the SAS query model consumed by URL composition (`QueryParameters.Encode`, `URLParts`).
- Sits at the signer layer between caller intent (permissions/time scope) and wire-format query params.

**Risks**
- Error text mentions `Service` as required, but code checks `ResourceTypes` (message drift).
- Service is fixed to blob (`"b"`), so not suitable for multi-service account SAS needs.
- Signature correctness is sensitive to exact newline/order; any upstream changes can silently break auth.

**Study notes**
- Permission/resource parsers both validate and normalize order; callers can pass unordered strings safely.
- Account SAS format includes a required trailing newline in string-to-sign (explicit empty final element).

---

## `query_params.go`
**Purpose**
- Defines common SAS query parameter container, encode/decode logic, and SAS time/IP parsing utilities.

**Important symbols/configuration**
- `Version = generated.ServiceVersion`: default SAS version tracks generated Azure service version constant.
- Time formats:
- `TimeFormat = "2006-01-02T15:04:05Z"` (default emit format).
- `timeFormats` accepts multiple parse patterns for backward compatibility.
- `QueryParameters`: immutable-style struct (private fields + getters) for all SAS shapes (account/service/user delegation).
- `Encode()`: emits URL query keys in Azure SAS names (`sv`, `sp`, `sig`, etc.), conditionally including user delegation fields (`skoid`, `sktid`, ...).
- `NewQueryParameters(values, deleteFlag)`: parses existing query maps; optional in-place SAS-key stripping.
- `IPRange.String()` and parsing logic support single IP or `start-end`.

**Dependencies**
- `internal/generated` for default service version.
- `internal/exported` for snapshot time format constant.
- Standard `net`, `net/url`, `strings`, `time`.

**Integration role**
- Central interchange format used by all SAS signers and URL parsing/serialization.
- Enables round-tripping SAS tokens from URLs, preserving non-SAS params (`deleteFlag=false` path).

**Risks**
- `parseTime` error message typo (`IOS` vs `ISO`) and generic failure may hide which value failed.
- `NewQueryParameters` ignores parse errors for most fields (best-effort parsing), which can mask malformed SAS.
- `Encode` only writes user delegation block when `signedOID` is non-empty; partial UDK state could be dropped.

**Study notes**
- `stTimeFormat`/`seTimeFormat` preserve original parsed time format to minimize rewrites when re-encoding.
- Struct comments emphasize that changing SAS fields requires recomputing signature; no auto-resign exists here.

---

## `service.go`
**Purpose**
- Implements Service SAS and User Delegation SAS signing for containers/blobs/directories/snapshots/blob versions.

**Important symbols/configuration**
- `BlobSignatureValues`: signer input with resource identity, validity window, permissions, response headers, and advanced AAD/UD fields (`saoid`, `suoid`, `scid`, `ses`).
- Resource resolution in signers:
- `"c"` container (default), `"b"` blob, `"bs"` snapshot, `"bv"` blob version, `"d"` directory (also clears `BlobName`).
- `SignWithSharedKey(...)`: service SAS string-to-sign + HMAC via account key.
- `SignWithUserDelegation(...)`: UDK-based string-to-sign + HMAC via delegation key and signed key metadata.
- Permission helpers:
- `ContainerPermissions` / `BlobPermissions` with strict canonical ordering via `String()` and validation parsers.
- `getCanonicalName(...)`: canonical path `/blob/{account}/{container}/{blob|directory}`; normalizes blob backslashes to `/`.
- `getDirectoryDepth(...)`: emits `sdd` as slash-count + 1.

**Dependencies**
- `internal/exported` for HMAC funcs, account name extraction, user delegation key parameters.
- Shared package primitives: `QueryParameters`, `IPRange`, `Protocol`, `Version`, `formatTimesForSigning`.

**Integration role**
- Main SAS generation path used by blob/container clients before URL assembly.
- Feeds signed output into `QueryParameters` which then serializes through `Encode`/`URLParts`.

**Risks**
- Directory mode mutates semantic inputs (`BlobName` blanked) inside signer copy; callers relying on both fields must understand precedence.
- String-to-sign field order is protocol-critical; any drift from Azure spec breaks auth.
- Permission parsing rejects unknown chars hard; forward-compat chars from newer service versions would fail until SDK update.

**Study notes**
- Shared-key signing allows either policy identifier or explicit expiry/permissions; user delegation requires explicit expiry/permissions.
- UDK signing includes tenant/object/correlation fields in signature, strengthening token binding to identity context.

---

## `url_parts.go`
**Purpose**
- Parses and reconstructs blob/container URLs with SAS, snapshot, and versionId handling.

**Important symbols/configuration**
- `URLParts`: structured URL model (`Scheme`, `Host`, `ContainerName`, `BlobName`, `SAS`, `Snapshot`, `VersionID`, `UnparsedParams`, optional IP-endpoint account).
- `ParseURL(...)`:
- Splits path into account/container/blob, with special IP-endpoint mode (`shared.IsIPEndpointStyle`).
- Extracts `snapshot` and `versionid` case-insensitively.
- Parses SAS block via `NewQueryParameters(..., true)`.
- Preserves unknown query params in `UnparsedParams`.
- `String()`:
- Reassembles path.
- Appends `versionid`, `snapshot`, then encoded SAS.
- If explicit `Snapshot` missing but SAS has `SnapshotTime`, auto-fills snapshot query value.

**Dependencies**
- `internal/shared` for IP endpoint style detection.
- `internal/exported` for snapshot time format.
- `QueryParameters` encode/decode from same package.

**Integration role**
- Boundary utility between raw URLs and typed SAS/query structures.
- Supports read-modify-write URL workflows while keeping non-SAS query params intact.

**Risks**
- Snapshot/version key deletion uses lowercase literals after case-insensitive lookup; unusual mixed-case keys may survive in `UnparsedParams`.
- Query append order may change canonical textual form (functionally valid, but can affect string comparisons/tests).
- Path parsing assumes first segment rules; malformed or encoded paths may produce surprising container/blob splits.

**Study notes**
- `caseInsensitiveValues` is a local helper for lookup only; map mutation still uses exact keys.
- IP-endpoint parsing is emulator-friendly (`https://IP/account/container/blob`) and stores account separately.


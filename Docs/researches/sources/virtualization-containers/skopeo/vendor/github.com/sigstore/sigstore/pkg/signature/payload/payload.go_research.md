# Research: sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/signature/payload/payload.go

Source group: `group-037407-ddb120465eee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/signature/payload/doc.go`

- **Purpose**: Package-level documentation stub for `payload`; states this package provides types/utilities for Cosign signature payload format.
- **Important symbols/config**: No runtime symbols; only `package payload` declaration and license header.
- **Dependencies**: None.
- **Integration role**: Serves Go doc discoverability for vendored Sigstore code used by Skopeo/container-signature handling.
- **Risks**: No functional risk in this file itself; risk is only documentation drift if behavior in `payload.go` changes without doc updates.
- **Study notes**: Treat as package intent marker; actual behavior is fully in `payload.go`.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/signature/payload/payload.go`

- **Purpose**: Defines Cosign container-signature payload model and JSON marshal/unmarshal logic aligned with `containers/image` simple-signing JSON structure.
- **Important symbols/config**:
- `CosignSignatureType`: hardcoded discriminator string (`"cosign container image signature"`) used for payload type validation.
- `SimpleContainerImage`, `Critical`, `Identity`, `Image`: wire-format structs (`critical` + `optional`) matching simple-signing JSON schema.
- `Cosign`: higher-level in-memory model with:
- `Image name.Digest` (repository + digest),
- `ClaimedIdentity string` (explicit signer-claimed ref),
- `Annotations map[string]any` (optional metadata).
- `SimpleContainerImage()`: converts `Cosign` to wire struct; defaults `docker-reference` to `p.Image.Repository.Name()` unless `ClaimedIdentity` is set.
- `MarshalJSON()`: marshals via `SimpleContainerImage()`.
- `UnmarshalJSON()`: validates `critical.type`, reconstructs digest as `docker-reference + "@" + docker-manifest-digest`, parses with `name.NewDigest`, then populates fields.
- **Dependencies**:
- Stdlib: `encoding/json`, `fmt`.
- External: `github.com/google/go-containerregistry/pkg/name` for strict image digest parsing/representation.
- **Integration role**:
- Sits at signature payload boundary: converts between internal `Cosign` object and signed JSON payload bytes.
- Enforces payload type discrimination before accepting data.
- Preserves optional annotations through round-trip.
- **Risks**:
- **Identity trust boundary**: `ClaimedIdentity` is signer-claimed and must be verified by caller against user-intended image reference; comments correctly warn this is critical.
- **Type coupling**: rejects any `critical.type` not exactly `CosignSignatureType`; strictness may break compatibility with variant/legacy producers.
- **Legacy behavior**: comment notes older Cosign may emit repo-only identities; acceptance policy is deferred to consumers.
- **Reference reconstruction sensitivity**: unmarshalling assumes `docker-reference` + `@digest` forms a valid `name.Digest`; malformed or atypical refs fail parse.
- **`null` handling**: JSON `"null"` is treated as no-op, leaving receiver unchanged; callers must avoid stale-field surprises when reusing structs.
- **Study notes**:
- Focus review on how upstream verification logic compares `ClaimedIdentity` to requested image.
- Confirm caller policy for legacy repo-only identities.
- Check whether strict `CosignSignatureType` check is intentionally different from older “atomic container signature” wording in comments.



# Research: sources/virtualization-containers/moby/vendor/github.com/in-toto/attestation/go/v1/resource_descriptor.pb.go

Source group: `group-033500-b64be1786fd2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/in-toto/attestation/go/v1/resource_descriptor.go`

- **Purpose**: Hand-written validation helpers around the generated `ResourceDescriptor` proto, mainly for digest correctness and required-field enforcement.
- **Important symbols/config**:
  - Error vars: `ErrIncorrectDigestLength`, `ErrInvalidDigestEncoding`, `ErrRDRequiredField`.
  - `HashAlgorithm` enum-like string type with constants for SHA/MD5 plus git/dir hash aliases.
  - `HashAlgorithms` map for known algorithm lookup.
  - `HashAlgorithm.HexLength()` returns digest size **in bytes** (despite comment saying hex length).
  - `Validate()` enforces:
    - at least one of `name` / `uri` / `digest`
    - for supported algorithms only: digest must be hex-decodable and exact byte length.
- **Dependencies**: stdlib `encoding/hex`, `errors`, `fmt`; relies on proto getters from `resource_descriptor.pb.go`.
- **Integration role**: Core validation primitive used directly by `Statement.Validate()` for each subject entry.
- **Risks**:
  - Naming/comment ambiguity: `HexLength()` and `isSupportedFixedSizeAlgorithm` describe hex length but operate on decoded byte length.
  - Unknown/custom digest algorithms are accepted without format/length checks by design; permissive behavior may surprise callers expecting strictness.
  - Typo in comment (`does not not`) indicates minor maintenance noise.
- **Study notes**:
  - Git algorithms (`gitBlob`, `gitCommit`, `gitTag`, `gitTree`) treated as SHA-1 length.
  - `dirHash` treated as SHA-256 length.
  - Validation behavior follows in-toto digest set guidance: strict for known fixed-size algorithms, flexible for custom ones.

---

### `sources/virtualization-containers/moby/vendor/github.com/in-toto/attestation/go/v1/resource_descriptor.pb.go`

- **Purpose**: Generated protobuf model + reflection plumbing for in-toto `ResourceDescriptor`.
- **Important symbols/config**:
  - Struct fields: `Name`, `Uri`, `Digest map[string]string`, `Content []byte`, `DownloadLocation`, `MediaType`, `Annotations *structpb.Struct`.
  - Standard generated methods: `Reset`, `String`, `ProtoReflect`, getters.
  - Descriptor metadata (`file_*_rawDesc`, `TypeBuilder`) wires package/type registration.
- **Dependencies**:
  - `google.golang.org/protobuf` runtime (`protoreflect`, `protoimpl`).
  - `google.golang.org/protobuf/types/known/structpb` for JSON-like annotations.
  - `unsafe` used by generated descriptor compression path.
- **Integration role**: Data contract consumed by wrapper validators and any serialization/deserialization path in vendored in-toto usage.
- **Risks**:
  - Generated file: manual edits will be overwritten.
  - Proto comment says validation is caller responsibility, so safe usage depends on explicit calls to wrapper `Validate()`.
- **Study notes**:
  - `Digest` is represented as map entry message internally.
  - `Annotations` intentionally models arbitrary JSON object semantics via protobuf `Struct`.

---

### `sources/virtualization-containers/moby/vendor/github.com/in-toto/attestation/go/v1/statement.go`

- **Purpose**: Hand-written validation logic for in-toto `Statement` wrapper constraints.
- **Important symbols/config**:
  - `StatementTypeUri = "https://in-toto.io/Statement/v1"`.
  - Errors: invalid type, missing subject, missing digest, missing predicate type/object.
  - `Validate()` checks, in order:
    - exact statement type URI,
    - non-empty subject list,
    - each subject `ResourceDescriptor.Validate()`,
    - each subject must include at least one digest,
    - non-empty `predicate_type`,
    - non-nil `predicate`.
- **Dependencies**: stdlib `errors`; generated `Statement`/`ResourceDescriptor` types and `rd.Validate()`.
- **Integration role**: Higher-level gate ensuring statement-level invariants beyond per-resource checks.
- **Risks**:
  - Returns first error only; no aggregated diagnostics.
  - Enforces exact type URI string; any future version URI requires code update.
- **Study notes**:
  - This adds stricter semantics than proto schema alone (proto leaves validation to callers).

---

### `sources/virtualization-containers/moby/vendor/github.com/in-toto/attestation/go/v1/statement.pb.go`

- **Purpose**: Generated protobuf model + reflection plumbing for in-toto `Statement`.
- **Important symbols/config**:
  - Fields: `Type`, `Subject []*ResourceDescriptor`, `PredicateType`, `Predicate *structpb.Struct`.
  - `Type` is documented as expected in-toto statement URI; not schema-enforced.
  - Generated descriptors include dependency on `resource_descriptor.proto`.
- **Dependencies**:
  - Protobuf runtime (`protoreflect`, `protoimpl`), `structpb`.
  - Depends on generated `ResourceDescriptor` type.
- **Integration role**: Canonical wire-format/data structure for statement exchange; paired with `statement.go` for semantic validation.
- **Risks**:
  - Generated code non-editable in practice.
  - Without explicit wrapper validation, invalid-but-well-formed statements can be constructed.
- **Study notes**:
  - `file_in_toto_attestation_v1_statement_proto_init()` explicitly initializes resource descriptor proto first, confirming message linkage order.


# Research: sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/internal/encoding/tag/tag.go

Source group: `group-036005-e7bd57a6b580`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/internal/encoding/tag/tag.go`

**Purpose**
- Implements legacy Go protobuf struct-tag translation:
  - `Unmarshal(tag, goType, evs)` parses old `protobuf:"..."` tag strings into a `protoreflect.FieldDescriptor` (via mutable `filedesc.Field`).
  - `Marshal(fd, enumName)` emits a legacy tag string from a modern `FieldDescriptor`.
- Exists for backward compatibility with historical `protoc-gen-go` tag formats.

**Important symbols / configuration**
- `Unmarshal`:
  - Starts with `f.L0.ParentFile = filedesc.SurrogateProto2`; switches to proto3 only if `proto3` token appears.
  - Infers wire/kind from token + `goType` (`varint`, `zigzag*`, `fixed*`, `bytes`, `group`, `enum=`).
  - Handles `name=`, field number, cardinality (`opt|req|rep`), `json=`, `packed`, `def=...`.
  - `def=` is terminal: consumes the rest of the tag because commas are not escaped in defaults.
  - After parse: copies `EditionFeatures` from parent file; sets packed feature if needed.
  - Group name fix-up: lowercases parsed group name to derive field name.
- `Marshal`:
  - Emits tokens in compatibility-preserving order and semantics.
  - Adds `json=` only under specific historical conditions.
  - Skips `proto3` marker for extension fields intentionally (legacy parity).
  - Appends `def=` last (same comma limitation).
  - Requires caller-supplied `enumName` formatting for enum tags.

**Dependencies**
- `reflect` for kind inference from Go field type.
- `strconv`, `strings` for token parsing/formatting.
- Internal protobuf packages:
  - `defval` for default value parse/format in Go-tag mode.
  - `filedesc` for concrete mutable descriptor and default value wrapper.
  - `strs` for default JSON camelCase comparison.
- Public reflection API: `protoreflect`.

**Integration role**
- Bridge layer between legacy generated struct tags and protobuf reflection descriptors.
- Used in vendorized protobuf runtime paths where old generator/tag compatibility matters (especially mixed-version ecosystems).

**Risks / edge cases**
- `Unmarshal` is explicitly best-effort: parsing errors are ignored; malformed tags may silently degrade descriptor correctness.
- Type inference depends on caller-provided `goType`; wrong type yields wrong `Kind`.
- Historical quirks are preserved even if “suspect” (`jsonName != name` condition), potentially surprising for new code.
- Defaults with commas rely on positional “must be last” contract.

**Study notes**
- This file encodes compatibility contracts, not idealized schema logic.
- Key behavior to remember: proto2 default baseline, late `EditionFeatures` sync, and legacy token ordering/quirks in `Marshal`.


# Research: sources/virtualization-containers/moby/vendor/github.com/gogo/protobuf/plugin/embedcheck/embedcheck.go

Source group: `group-033370-3622b1de022d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/gogo/protobuf/plugin/embedcheck/embedcheck.go`

**Purpose**
- Implements `embedcheck`, a `protoc-gen-gogo` plugin that validates `gogoproto` embed usage during code generation.
- Enforces hard constraints (fatal `ERROR` + `os.Exit(1)`) and emits soft compatibility signals (`WARNING`) when embedded messages enable generated methods that the containing message does not.

**Important symbols / configuration**
- `type plugin struct { *generator.Generator }`: plugin state wrapper.
- `NewPlugin`, `Name`, `Init`: standard plugin lifecycle hooks.
- `overwriters`: list of method-feature groups (`stringer`, `gostring`, `equal`, `verboseequal`, `size/protosizer`, `unmarshaler/unsafe_unmarshaler`, `marshaler/unsafe_marshaler`) mapped to `gogoproto.EnableFunc`.
- `Generate(file *generator.FileDescriptor)`:
  - Runs overwrite checks per message.
  - Validates embedded-name collisions.
  - Rejects `embed` + `customname` on a field.
  - Rejects repeated embedded fields and embedded bytes fields.
  - Rejects embedded extension fields.
- `checkNameSpace`: recursively flattens embedded message fields and detects duplicate effective field names.
- `checkOverwrite`: recursively warns if embedded messages have enabled generator features absent on parent.
- `checkRepeated`: enforces embed constraints on field kind/cardinality.
- `init()`: registers plugin via `generator.RegisterPlugin(NewPlugin())`.

**Dependencies**
- `github.com/gogo/protobuf/gogoproto`: extension predicates/config getters (`IsEmbed`, `IsStringer`, `HasEqual`, etc.).
- `github.com/gogo/protobuf/protoc-gen-gogo/generator`: descriptor model, camel-case helpers, plugin registration.
- Stdlib: `fmt`, `os` for stderr logging and immediate process termination.

**Integration role**
- Runs as part of gogo protobuf codegen pipeline in vendored Moby tree.
- Acts as a pre-flight correctness guard for proto options before generated Go code is emitted/used.
- Protects against ambiguous promoted fields and unsupported embed patterns that would break generated API semantics.

**Risks / edge cases**
- Uses direct `os.Exit(1)` inside checks: one violation aborts the whole generation run.
- Recursion in `checkNameSpace`/`checkOverwrite` assumes valid acyclic message embedding graphs from descriptors.
- Warnings are non-fatal; inconsistent parent/embedded feature flags can still pass generation and may cause downstream behavior surprises.
- Error text references camel-cased names; mapping back to proto source may require extra care.

**Study notes**
- Distinguish policy levels:
  - Fatal: namespace conflicts, `embed+customname`, repeated embed, bytes embed, embedded extensions.
  - Non-fatal: overwrite compatibility mismatches.
- `possible` logic in `Generate` triggers `checkOverwrite` only when parent lacks all enablers in a group; then embedded messages are scanned for conflicting enabled features.
- This plugin is validation-only (`GenerateImports` is empty) and does not emit code.


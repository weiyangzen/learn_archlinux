# Research: sources/virtualization-containers/moby/vendor/github.com/gogo/protobuf/plugin/size/sizetest.go

Source group: `group-033378-284a625803cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/gogo/protobuf/plugin/size/size.go`

### Purpose
Generates protobuf message size methods (`Size` or `ProtoSize`) during `protoc-gen-gogo` codegen, including per-field size accounting for scalar, repeated, packed, map, oneof, custom types, extensions, and unknown fields.

### Important symbols and configuration
- `type size`: plugin state (`Generator`, imports, flags like `atleastOne`, `localName`).
- `NewSize`, `Name`, `Init`: standard plugin lifecycle.
- `Generate(file)`: main entrypoint; emits methods for eligible messages.
- `generateField(...)`: core per-field code emitter; handles almost all protobuf field kinds.
- `sizeVarint` / `sizeZigZag`: emits helper functions `sov<file>` and `soz<file>` used by generated methods.
- `std(...)`: routes supported “std” wrappers (`StdTime`, `StdDuration`, etc.) to `types.SizeOf...` helpers.
- Feature gates via gogoproto options:
  - method generation: `sizer`, `sizer_all`, `protosizer`, `protosizer_all`
  - rejects both `sizer` and `protosizer` on same message (`os.Exit(1)`).
- Skips map-entry synthetic messages (`GetMapEntry()`).

### Dependencies
- `github.com/gogo/protobuf/protoc-gen-gogo/generator`: code emission framework.
- `github.com/gogo/protobuf/gogoproto`: extension/option checks.
- `github.com/gogo/protobuf/proto` or fallback `github.com/golang/protobuf/proto`: wire constants and extension sizing.
- `github.com/gogo/protobuf/types`: std-wrapper size helpers.
- `math/bits`: fast varint-size math (`Len64`).
- `github.com/gogo/protobuf/vanity`: oneof/native nullable adjustment.

### Integration role
This is a protoc plugin module registered by `init()` (`generator.RegisterPlugin(NewSize())`). In vendored Moby builds that use gogo/protobuf codegen, it injects size methods relied on by marshal/benchmark/test plugins and by runtime callers expecting efficient precomputed message sizes.

### Risks / sharp edges
- Hard failure on unsupported/forbidden cases:
  - `TYPE_GROUP` causes panic.
  - conflicting `sizer` + `protosizer` exits process.
- Behavior is tightly coupled to gogoproto options and nullable/proto3 semantics; wrong options can yield surprising generated paths.
- Map sizing logic is complex and type-branch-heavy; easy place for subtle regressions when upgrading protobuf/gogo internals.
- Uses legacy gogo/protobuf stack (vendored), which has ecosystem drift vs modern `google.golang.org/protobuf`.

### Study notes
- Start from `Generate` to understand message selection and method naming.
- Then trace `generateField` by protobuf type category (fixed-width, varint, bytes/string, message, map, sint zigzag).
- Compare generated size logic with marshal plugin output to verify consistency assumptions (`key + len + sov(...)` patterns).
- Oneof sizing is emitted as separate methods on generated oneof wrapper types.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/gogo/protobuf/plugin/size/sizetest.go`

### Purpose
Registers a `testgen` plugin that emits correctness tests and benchmarks for generated `Size`/`ProtoSize` methods when test/bench options are enabled.

### Important symbols and configuration
- `type test`: thin wrapper over `generator.Generator`.
- `NewTest`: factory for `testgen.TestPlugin`.
- `Generate(imports, file) bool`: emits:
  - `Test<Msg><SizeName>` if `HasTestGen(...)`
  - `Benchmark<Msg><SizeName>` if `HasBenchGen(...)`
- Method selection mirrors main plugin:
  - `Size` for `sizer`
  - `ProtoSize` for `protosizer`
- Uses `NewPopulated<Type>` fixture generators and compares:
  - `len(proto.Marshal(p))`
  - `proto.Size(p)` before/after marshal
  - generated method result.

### Dependencies
- `github.com/gogo/protobuf/plugin/testgen`: registration and plugin interface.
- `generator` and `gogoproto`: codegen and option gates.
- Runtime imports in generated tests: `math/rand`, `time`, `testing`, `proto` package (gogo or golang fallback).

### Integration role
Companion to `size.go`: validates generated size methods and provides microbenchmarks. It only emits when message/file options request testgen/benchgen, so it is opt-in and tied to the same proto option model.

### Risks / sharp edges
- Relies on presence/compatibility of `NewPopulated<Type>` generators; if fixture generation changes, tests may fail to compile.
- Randomized test data can expose flaky edge cases if population logic is unstable (seed is logged for repro).
- Benchmarks use fixed workload shape (`1000` prebuilt messages), which may not represent real-world distributions.

### Study notes
- Good file to infer expected invariants of size generation: generated method must match marshal length and `proto.Size`.
- Useful when auditing plugin upgrades: ensure test template still checks pre/post marshal `proto.Size`, which guards mutation side effects.


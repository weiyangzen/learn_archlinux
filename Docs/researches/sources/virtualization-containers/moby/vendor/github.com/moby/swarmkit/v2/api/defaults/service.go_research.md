# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/defaults/service.go

Source group: `group-033780-e19a322e4c80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/defaults/service.go`

**Purpose**
- Defines canonical default values for `swarmkit` `api.ServiceSpec`.
- Provides `InterpolateService(origSpec)` to return a copied spec with missing fields populated from defaults, avoiding in-place mutation of caller input.

**Important symbols / configuration**
- `var Service api.ServiceSpec`: central default template.
- Default task/container values:
  - `StopGracePeriod`: `10s`
  - `PullOptions`: empty struct initialized
  - `DNSConfig`: empty struct initialized
- Default restart policy:
  - `Condition`: `RestartOnAny`
  - `Delay`: `5s`
- Default update + rollback policy:
  - `FailureAction`: `PAUSE`
  - `Monitor`: `5s`
  - `Parallelism`: `1`
  - `Order`: `STOP_FIRST`
- Also defaults empty `Resources` and `Placement`.

**Dependencies**
- `github.com/moby/swarmkit/v2/api`: spec and enum types, plus generated `Copy()` helpers.
- `github.com/moby/swarmkit/v2/api/deepcopy`: used for protobuf duration field copying.
- `github.com/gogo/protobuf/types` (`gogotypes.Duration`, `DurationProto`): protobuf duration representation.
- Go `time` package for literal durations.

**Integration role**
- Acts as defaulting layer between user-provided/incomplete service specs and downstream scheduling/orchestration logic that expects normalized fields.
- Ensures update/rollback/restart/container timing semantics are consistently set even when omitted upstream.

**Risks / edge cases**
- Assumes `origSpec` is non-nil (`origSpec.Copy()` would panic if nil).
- Only fills selected nil fields; does not validate semantic correctness of provided non-nil values.
- Default behavior choices (`PAUSE`, `STOP_FIRST`, restart on any exit) can have operational impact if users rely on implicit defaults without realizing them.
- Uses vendored `gogo/protobuf` types; migration pressure may exist in ecosystems moving away from gogoproto.

**Study notes**
- Pattern: copy-on-read + targeted nil checks + deep copy for pointer protobuf scalars.
- Useful to compare with other default interpolators in swarmkit (`network`, `task`, etc.) to see consistency of defaulting strategy.
- `Monitor` and `Restart.Delay` get special handling when parent structs exist but duration fields are nil, showing partial-struct default support.


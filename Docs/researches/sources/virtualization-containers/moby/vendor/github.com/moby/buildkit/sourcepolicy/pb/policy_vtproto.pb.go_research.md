# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/sourcepolicy/pb/policy_vtproto.pb.go

Source group: `group-033640-bd4daf2d49ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/sourcepolicy/pb/json.go`

- **Purpose:** Adds custom JSON enum encoding/decoding for `PolicyAction`, `AttrMatch`, and `MatchType`, so JSON uses enum names (strings) instead of raw integers.
- **Important symbols/configuration:** `MarshalJSON`/`UnmarshalJSON` methods; enum maps `*_name` and `*_value`; package path indicates vendored BuildKit protobuf package.
- **Dependencies:** `github.com/moby/buildkit/util/gogo/proto` for enum JSON helpers, `github.com/pkg/errors` for formatted validation errors.
- **Integration role:** Bridges protobuf enum types with user-facing/policy JSON input, likely used when policies are loaded from config files or API payloads.
- **Risks:** `MatchType.UnmarshalJSON` validates using `AttrMatch_name` instead of `MatchType_name` (likely a bug). This can reject valid values or mis-validate enums.
- **Study notes:** This file is hand-written glue around generated enums; unlike `*.pb.go`, it is a likely location for behavior fixes.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/sourcepolicy/pb/policy.pb.go`

- **Purpose:** Canonical Go protobuf bindings generated from `policy.proto` (data model + reflection metadata).
- **Important symbols/configuration:** Enums `PolicyAction`, `AttrMatch`, `MatchType`; messages `Rule`, `Update`, `Selector`, `AttrConstraint`, `Policy`; default getters (`Get*`) encode proto3 zero-value behavior.
- **Dependencies:** `google.golang.org/protobuf/reflect/protoreflect`, `google.golang.org/protobuf/runtime/protoimpl`, `reflect`, `sync`, `unsafe`.
- **Integration role:** Defines the shared wire/schema contract for BuildKit source policy evaluation and transformation.
- **Risks:** Generated file (`DO NOT EDIT`); manual edits will be lost. Proto comments show minor wording typos (“litteral”, “due”), useful signal that semantic intent should be verified in engine code, not inferred from comments alone.
- **Study notes:** `Policy.Version` comment says “Currently 1”; version gating likely happens outside this file.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/sourcepolicy/pb/policy.proto`

- **Purpose:** Source-of-truth schema for source policy rules and matching/update behavior.
- **Important symbols/configuration:**  
  - `Rule { action, selector, updates }`  
  - `Selector { identifier, match_type, constraints }`  
  - `Update { identifier, attrs }`  
  - `Policy { version, rules }`  
  - Enums: `PolicyAction` (`ALLOW|DENY|CONVERT`), `AttrMatch` (`EQUAL|NOTEQUAL|MATCHES`), `MatchType` (`WILDCARD|EXACT|REGEX`).
- **Dependencies:** Proto3 syntax; `go_package` set to `github.com/moby/buildkit/sourcepolicy/pb;moby_buildkit_v1_sourcepolicy`.
- **Integration role:** Drives codegen for both standard protobuf runtime and vtprotobuf fast-path code; central contract for any policy producer/consumer.
- **Risks:** Semantics are compact and under-constrained (e.g., when `updates` is required/ignored by action is not encoded at schema level). Validation must exist in higher-level policy engine code.
- **Study notes:** Start architectural tracing from this file, then follow where `Policy` is parsed and executed to understand rule precedence and action semantics.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/sourcepolicy/pb/policy_vtproto.pb.go`

- **Purpose:** Generated vtprotobuf fast-path implementations for cloning, equality, sizing, marshal/unmarshal of policy messages.
- **Important symbols/configuration:** `CloneVT`, `EqualVT`, `MarshalVT`, `MarshalToSizedBufferVT`, `SizeVT`, `UnmarshalVT` on all core messages.
- **Dependencies:** `github.com/planetscale/vtprotobuf/protohelpers`, `google.golang.org/protobuf/proto`, `google.golang.org/protobuf/runtime/protoimpl`, `io`, `fmt`.
- **Integration role:** Performance-oriented alternative path for protobuf operations in hot paths (reduced allocations, manual wire handling).
- **Risks:** Generated low-level wire parsing code is sensitive to malformed input; correctness depends on generator/runtime compatibility. Not intended for manual edits.
- **Study notes:** Behavior should match `policy.pb.go` schema exactly; if mismatches appear, regenerate from the same `policy.proto` and aligned plugin/runtime versions.


# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/sourcepolicy/policysession/policysession_vtproto.pb.go

Source group: `group-033641-17a44fbf73a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/sourcepolicy/policysession/denyerror.go`
- **Purpose:** Adds typed error-detail plumbing for policy deny results, so deny reasons survive gRPC error propagation.
- **Important symbols/configuration:** `DenyMessagesError` (wraps base `error` + `[]*DenyMessage`), `WrapDenyMessages`, `DenyMessages`, `(*DecisionResponse).WrapError`, and `init()` `typeurl.Register(...)` for JSON type URL mapping.
- **Dependencies:** `containerd/typeurl/v2`, BuildKit `sourcepolicy/pb` (`PolicyAction_DENY`), BuildKit `util/grpcerrors`, and `pkg/errors` for `errors.As`.
- **Integration role:** Bridges protobuf `DecisionResponse` and runtime error chains; lets callers recover all deny messages even after multiple wraps.
- **Risks:** `DenyMessages` recursively traverses nested `DenyMessagesError` wrappers and appends messages in outermost-last order; duplicates are not deduped. If upstream wraps repeatedly, message volume can grow.
- **Study notes:** `WrapError` is the hook that satisfies typed-error conversion path; this file is the key for “DENY explanation” observability.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/sourcepolicy/policysession/policysession.pb.go`
- **Purpose:** Generated protobuf model/service descriptor for policy session RPC contract.
- **Important symbols/configuration:** `CheckPolicyRequest` (`Platform`, `Source`, `caps` map), `CheckPolicyResponse` `oneof result` (`decision` or `request`), `DecisionResponse` (`action`, `denyMessages`, `update`), `DenyMessage`, and `PolicyVerifier` service descriptor metadata.
- **Dependencies:** Types imported from BuildKit frontend gateway proto, solver proto (`SourceOp`, `Platform`), and sourcepolicy enum (`PolicyAction`), plus protobuf runtime (`protoimpl`, `protoreflect`).
- **Integration role:** Canonical Go schema used by both client/server and by manual helpers (`provider.go`, `verifier.go`, `denyerror.go`).
- **Risks:** Generated file; manual edits are fragile and will be overwritten. Oneof semantics require consumers to handle mutually exclusive `decision` vs `request`.
- **Study notes:** Raw descriptor and `depIdxs` provide a quick map of cross-package proto dependencies.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/sourcepolicy/policysession/policysession.proto`
- **Purpose:** Source-of-truth RPC/API definition for source policy checks.
- **Important symbols/configuration:** `service PolicyVerifier { CheckPolicy(...) }`; request includes platform/source/capabilities; response oneof enables either final policy decision or follow-up source metadata request; `DecisionResponse.update` allows source operation rewrite.
- **Dependencies:** Imports gateway/source metadata proto, solver ops proto, and source policy enum proto.
- **Integration role:** Defines protocol between policy evaluators and BuildKit components during source resolution/policy enforcement.
- **Risks:** Backward compatibility constraints: field numbers and oneof branches are wire-level contracts; changing them is breaking.
- **Study notes:** `caps` is an extension point for feature gating without schema churn.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/sourcepolicy/policysession/policysession_grpc.pb.go`
- **Purpose:** Generated gRPC client/server bindings for `PolicyVerifier`.
- **Important symbols/configuration:** `PolicyVerifierClient.CheckPolicy`, `PolicyVerifierServer` interface, `RegisterPolicyVerifierServer`, handler trampoline, and full method name constant.
- **Dependencies:** `google.golang.org/grpc` runtime (`ServiceRegistrar`, interceptors, status/codes).
- **Integration role:** Runtime transport layer used by `provider.go` (server registration) and `verifier.go` (client calls).
- **Risks:** Interface evolution follows gRPC codegen rules; implementations should embed `UnimplementedPolicyVerifierServer` by value to avoid nil-pointer panics (explicitly guarded).
- **Study notes:** Unary RPC only; no streaming complexity here.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/sourcepolicy/policysession/policysession_vtproto.pb.go`
- **Purpose:** Generated high-performance VTProto methods (clone/equal/marshal/unmarshal/size) for the same proto messages.
- **Important symbols/configuration:** `CloneVT`, `EqualVT`, `MarshalToSizedBufferVT`, `UnmarshalVT`, `SizeVT` for each message and oneof wrapper.
- **Dependencies:** `planetscale/vtprotobuf/protohelpers`, protobuf runtime, and dependent BuildKit proto types’ VT methods.
- **Integration role:** Performance path for frequent message serialization/deserialization in policy RPC traffic.
- **Risks:** Generated and verbose; edits should not be manual. Map iteration in marshal (`Caps`) is unordered, so byte-level output can vary across runs (wire-valid but not deterministic for hashing/golden-byte tests).
- **Study notes:** Unknown-field preservation is implemented consistently, aiding forward compatibility.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/sourcepolicy/policysession/provider.go`
- **Purpose:** Adapts a local callback into a gRPC `PolicyVerifierServer`.
- **Important symbols/configuration:** `PolicyCallback` signature returns either `*DecisionResponse` or `*ResolveSourceMetaRequest`; `CheckPolicy` enforces exclusivity; `Register` binds to grpc server.
- **Dependencies:** Frontend gateway proto request type, `pkg/errors` for validation error, gRPC server package.
- **Integration role:** Server-side glue for plugging policy logic into BuildKit session gRPC.
- **Risks:** Callback can return neither decision nor request, yielding empty `CheckPolicyResponse` (potential ambiguity unless callers explicitly handle it). Error on both-set is enforced.
- **Study notes:** This file is the behavioral guardrail around proto oneof correctness.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/sourcepolicy/policysession/verifier.go`
- **Purpose:** Creates and uses a policy verifier client tied to a BuildKit session manager/group.
- **Important symbols/configuration:** `NewVerifier(ctx, sm, gid)` obtains session connection via `sm.Get(..., false)` and constructs `PolicyVerifierClient`; `PolicyVerifier.Check` forwards RPC.
- **Dependencies:** BuildKit `session.Manager` and generated gRPC client.
- **Integration role:** Client-side entrypoint for components that need to ask remote policy providers for check decisions.
- **Risks:** No retry/backoff or response-shape validation in wrapper; upstream caller must handle transport errors and interpret empty/invalid responses.
- **Study notes:** Thin wrapper by design; most policy semantics live in callback/provider and proto contract, not here.


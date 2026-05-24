# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/resourceapi/allocator.go

Source group: `group-033821-5b23bf8a0bf0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/resourceapi/allocator.go`

### Purpose
Implements a minimal Swarm manager-side resource allocator API for **manual network attachments**. It creates/deletes special `Task` objects to represent attach/detach lifecycle for a node-scoped network attachment.

### Important Symbols / Configuration
- `ResourceAllocator`
  - Holds `store *store.MemoryStore`; all state operations go through this in-memory/raft-backed store abstraction.
- `New(store *store.MemoryStore) *ResourceAllocator`
  - Simple constructor injection of store dependency.
- `AttachNetwork(ctx, *api.AttachNetworkRequest) (*api.AttachNetworkResponse, error)`
  - Authenticates caller node via `ca.RemoteNode(ctx)`.
  - Resolves network by `request.Config.Target` as ID first, then unique name fallback (`store.FindNetworks` + `store.ByName`).
  - Enforces `network.Spec.Attachable == true`.
  - Synthesizes an attachment `api.Task`:
    - `Runtime`: `TaskSpec_Attachment` with `NetworkAttachmentSpec{ContainerID}`.
    - `Networks`: target network ID + requested addresses.
    - `DesiredState`: `TaskStateRunning`; initial status `NEW`.
  - Persists via `store.CreateTask`.
  - Returns `AttachmentID` = generated task ID.
- `DetachNetwork(ctx, *api.DetachNetworkRequest) (*api.DetachNetworkResponse, error)`
  - Validates non-empty `AttachmentID`.
  - Authenticates node (`ca.RemoteNode`).
  - Loads task by attachment ID; checks ownership (`t.NodeID == nodeInfo.NodeID`).
  - Deletes task via `store.DeleteTask`.
- `errInvalidArgument`
  - Shared error text for gRPC `InvalidArgument`.

### Dependencies
- SwarmKit APIs/types: `api`, `store`, `ca`, `identity`, `ptypes`.
- gRPC status mapping: `codes`, `status`.
- Standard libs: `context`, `errors`, `time`.

### Integration Role
Acts as manager RPC backend for node-driven network attach/detach requests. Instead of directly allocating network resources inline, it uses Swarm’s task model as the integration contract so other control-plane components can reconcile actual attachment state from task objects.

### Risks / Edge Cases
- No explicit nil checks for `request` / `request.Config` before dereference (`request.Config.Target`), so malformed RPC payloads could panic unless upstream validation guarantees shape.
- Name lookup accepts only exactly one network match; ambiguous names silently treated as not found.
- `AttachNetwork` has TODO (“Add Network attachment”), indicating incomplete metadata/behavior.
- Timestamp uses local `time.Now()`; acceptable but can vary across managers if ever compared semantically.
- Authorization is node-scoped only for detach; assumes trust boundary enforced by `ca.RemoteNode`.

### Study Notes
- Track how `TaskSpec_Attachment` is consumed by allocator/orchestrator/agent components to understand full attach workflow.
- Compare with service task lifecycle to see what fields are intentionally omitted here.
- Review upstream RPC protobuf validation to confirm panic risk is practically mitigated.


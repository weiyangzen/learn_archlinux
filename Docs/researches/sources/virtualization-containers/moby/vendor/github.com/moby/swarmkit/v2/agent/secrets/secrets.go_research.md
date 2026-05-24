# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/agent/secrets/secrets.go

Source group: `group-033772-1b8a85f7abbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/agent/secrets/secrets.go`

### Purpose
Implements in-agent secret storage and access control for Swarm tasks:
- A thread-safe in-memory secret manager (`secrets`) keyed by secret ID.
- A task-scoped wrapper (`taskRestrictedSecretsProvider`) that enforces per-task secret authorization and supports task-specific secret materialization.

### Important symbols and behavior
- `type secrets struct { mu sync.RWMutex; m map[string]*api.Secret }`
  - Core mutable store with RW locking for concurrent agent access.
- `NewManager() exec.SecretsManager`
  - Factory returning initialized map-backed manager.
- `(*secrets).Get(secretID string) (*api.Secret, error)`
  - Read-locked lookup; returns error if missing.
- `(*secrets).Add(secrets ...api.Secret)`
  - Write-locked insert/update; stores `secret.Copy()` (defensive copy).
- `(*secrets).Remove(secrets []string)`
  - Write-locked delete; idempotent if IDs absent.
- `(*secrets).Reset()`
  - Replaces entire map with a fresh empty map.
- `type taskRestrictedSecretsProvider`
  - Fields:
    - `secrets exec.SecretGetter` (backing provider),
    - `secretIDs map[string]struct{}` (allowlist),
    - `taskID string`.
- `(*taskRestrictedSecretsProvider).Get(secretID string)`
  - Denies unauthorized IDs.
  - Tries task-specific ID first via `identity.CombineTwoIDs(secretID, taskID)`.
  - Falls back to original secret ID if task-specific lookup fails.
  - If task-specific secret is used, rewrites `secret.ID = secretID` so downstream flow sees canonical ID.
- `Restrict(secrets exec.SecretGetter, t *api.Task) exec.SecretGetter`
  - Builds allowlist from `t.Spec.GetContainer().Secrets[*].SecretID`.
  - Returns restricted getter bound to task ID.

### Dependencies
- Standard:
  - `sync` for locking.
  - `fmt` for errors.
- SwarmKit:
  - `exec` for `SecretsManager`/`SecretGetter` interfaces.
  - `api` for `Secret` and `Task`/container secret refs.
  - `identity` for task-specific secret key composition.

### Integration role
- Sits in agent-side secret handling path.
- Provides lifecycle ops (`Add/Remove/Reset`) for currently available secrets.
- Enforces least-privilege access per task through `Restrict(...)`.
- Supports secret-driver behavior where values may be non-reusable and task-bound (`DoNotReuse == true` comment context), while preserving canonical secret identity for downstream consumers.

### Risks / edge cases
- `taskRestrictedSecretsProvider.Get` mutates returned `secret.ID`; if returned object is shared, this could have side effects unless backing getter returns isolated copies.
- Fallback on any task-specific lookup error (not only “not found”) may mask underlying backend failures and silently use shared secret path.
- Authorization scope only includes container secret refs; non-container task modes are effectively denied (empty allowlist), which is safe but important behavior.

### Study notes
- Confirm `exec.SecretGetter.Get` contract: does it return copies or shared pointers?
- Verify expected error taxonomy for backing `Get` (distinguish not-found vs transient/backend errors).
- Trace call sites of `Restrict` in agent task execution to understand when task-scoped vs global manager getters are used.


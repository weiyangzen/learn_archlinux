# Research: sources/virtualization-containers/moby/daemon/libnetwork/drivers/null/null_test.go

Source group: `group-032538-77a1362b0353`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/null/null.go`

**Purpose**
Implements libnetwork’s built-in `null` network driver: a minimal/no-op driver that permits creating exactly one local-scoped `null` network and otherwise performs no endpoint/sandbox networking actions.

**Important symbols/configuration**
- `const NetworkType = "null"`: exported driver type string used for registration and identity.
- `type driver struct { network string; sync.Mutex }`: stores a single created network ID and guards it with a mutex.
- `Register(r driverapi.Registerer)`: registers driver with capability `DataScope: scope.Local`.
- `CreateNetwork(...)`:
  - Locks driver state.
  - Rejects second network creation via `types.ForbiddenErrorf(...)`.
  - Persists first network ID.
- `DeleteNetwork(...)`: always forbidden (`types.ForbiddenErrorf`), regardless of ID.
- Endpoint/sandbox hooks are intentional no-ops:
  - `CreateEndpoint`, `DeleteEndpoint`, `Join`, `Leave` return `nil`.
  - `EndpointOperInfo` returns empty map.
- `Type()` returns `"null"`, `IsBuiltIn()` returns `true`.

**Dependencies**
- `driverapi`: registration interface, capability, and method signatures for network driver lifecycle.
- `scope`: provides `scope.Local` capability value.
- `types`: error helpers mapping to permission/forbidden semantics.
- `sync`, `context`: state safety and API compatibility.

**Integration role**
Acts as a built-in libnetwork backend participating in the standard driver contract while intentionally avoiding real dataplane work. It enforces a singleton-null-network behavior and signals management restrictions (no deletion) through permission-denied style errors.

**Risks / edge cases**
- State is in-memory (`d.network`), so behavior across daemon restarts depends on higher-level restore flows (not visible here).
- Most methods ignore `nid/eid` validity; callers cannot rely on driver-side existence checks.
- `DeleteNetwork` permanently forbidden can surprise code paths expecting lifecycle symmetry.
- Singleton enforcement is per driver instance; assumptions about global uniqueness depend on how instances are managed by libnetwork.

**Study notes**
- This is a contract-fulfillment driver more than a networking implementation.
- Error typing (`ForbiddenErrorf`) is central: tests/assertions consume semantic error class, not just message text.
- Useful reference for minimal driver behavior and built-in registration pattern.

---

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/null/null_test.go`

**Purpose**
Validates core semantics of the `null` driver: identity, singleton network creation, and unconditional network deletion denial with correct permission error class.

**Important symbols/configuration**
- `TestDriver` covers:
  - `Type()` equals `NetworkType`.
  - First `CreateNetwork` succeeds and stores `d.network`.
  - Second `CreateNetwork` fails.
  - `DeleteNetwork("first")` fails.
  - `DeleteNetwork("unknown")` also fails (ID-independent policy).
- Uses `cerrdefs.IsPermissionDenied(err)` to verify error classification.

**Dependencies**
- `testing`, `context`.
- `github.com/containerd/errdefs` (`cerrdefs`) for portable permission-denied checks.

**Integration role**
Confirms driver-level errors map into expected containerd-style error semantics, protecting callers that branch on permission-denied behavior instead of driver-specific internals.

**Risks / gaps**
- No concurrency test for `CreateNetwork` lock behavior.
- No coverage of no-op methods (`Join`, `Leave`, endpoint APIs).
- No assertion on exact error message text (likely intentional, but reduces specificity).
- Does not test `Register` capability (`scope.Local`) wiring.

**Study notes**
- Test intent is policy validation, not exhaustive interface coverage.
- The permission-denied checks show downstream code likely depends on error class normalization across drivers.


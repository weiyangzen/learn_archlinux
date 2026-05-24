# Research: sources/virtualization-containers/moby/daemon/libnetwork/drivers/host/host_test.go

Source group: `group-032535-d88397ee0ca8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/host/host.go`

**Purpose**
Implements libnetwork’s built-in `host` network driver, representing Docker host networking mode where containers share the host network namespace semantics (no isolated network setup by this driver).

**Important symbols/configuration**
- `const NetworkType = "host"`: canonical driver/network type string.
- `type driver struct { network string; sync.Mutex }`:
  - `network` stores the single allowed network ID.
  - `Mutex` protects create-time singleton enforcement.
- `Register(r driverapi.Registerer)`: registers driver with:
  - `DataScope: scope.Local`
  - `ConnectivityScope: scope.Local`
- `CreateNetwork(...)`:
  - Allows exactly one network instance.
  - Returns `types.ForbiddenErrorf(...)` if a second is requested.
- `DeleteNetwork(...)`: always forbidden (`types.ForbiddenErrorf`), regardless of ID.
- Endpoint/sandbox lifecycle methods (`CreateEndpoint`, `DeleteEndpoint`, `Join`, `Leave`) are no-ops returning `nil`.
- `EndpointOperInfo(...)` returns empty map.
- `Type()` and `IsBuiltIn()` identify driver metadata.

**Dependencies**
- `driverapi`: driver interfaces, registration, method signatures.
- `scope`: scope constants used in capabilities.
- `types`: typed error creation (`ForbiddenErrorf`) mapped to permission-denied semantics.
- `sync`, `context`: concurrency and API compatibility.

**Integration role**
- Participates as a built-in libnetwork backend for `host` mode.
- Enforces daemon-level policy: one immutable host network object, local-only scope.
- Satisfies full driver interface while intentionally avoiding endpoint/network programming.

**Risks / edge cases**
- State is in-memory (`network` string); restart behavior depends on higher-level restore logic not shown here.
- No validation that `nid` in endpoint/join calls matches stored `network`; relies on orchestrating layers.
- Always-forbidden deletion can surprise callers expecting idempotent delete semantics.
- Minimal operational info may limit diagnostics.

**Study notes**
- Compare with bridge/overlay drivers to see what host mode intentionally omits.
- Trace where `types.ForbiddenErrorf` is translated to API error codes (permission denied).
- Inspect libnetwork restore/init flow to confirm singleton persistence expectations.

---

### FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/host/host_test.go`

**Purpose**
Unit-tests core policy/behavior of the `host` driver: type identity, singleton create, and non-deletable network semantics.

**Important symbols/configuration**
- `TestDriver` covers:
  - `Type()` equals `NetworkType`.
  - First `CreateNetwork(..., "first", ...)` succeeds.
  - Internal state `d.network == "first"` after creation.
  - Second create fails and is classified as permission denied.
  - `DeleteNetwork("first")` and `DeleteNetwork("unknown")` both fail as permission denied.
- Uses `cerrdefs.IsPermissionDenied(err)` from containerd errdefs to validate error class, not exact message text.

**Dependencies**
- `testing`, `context`.
- `github.com/containerd/errdefs` alias `cerrdefs` for portable error-category assertions.

**Integration role**
- Guards contract expected by higher layers: only one host network and deletion forbidden universally.
- Ensures `types.ForbiddenErrorf` in implementation maps to expected permission-denied classification.

**Risks / gaps**
- No concurrency test for `CreateNetwork` lock behavior.
- No tests for no-op endpoint/join/leave methods.
- No test for `Register` capability values/scopes.
- Asserts internal field `d.network`, coupling test to implementation detail.

**Study notes**
- Add race/concurrency test to confirm singleton enforcement under parallel creates.
- Add interface compliance tests around endpoint and join paths if behavior contract matters.
- Consider black-box tests that avoid direct field inspection for refactor resilience.


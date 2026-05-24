# Research: sources/virtualization-containers/libvirt/tests/virnetdaemondata/output-data-client-auth-pending-failure.err

Source group: `group-032222-e8fb9431d45a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virnetdaemondata/README`
- **Purpose:** Defines fixture policy for `virnetservertest` state-serialization compatibility tests.
- **Important symbols/config:** `input-data-*.json` are immutable historical formats; `output-data-*.json` are current canonical normalized outputs for each input.
- **Dependencies/integration role:** Drives how libvirt test code validates backward-compatible JSON loading plus forward-format rewriting.
- **Risks:** Editing old input fixtures breaks regression coverage for legacy formats.
- **Study notes:** Treat input files as schema history snapshots; only add new input files for new fields.

### `sources/virtualization-containers/libvirt/tests/virnetdaemondata/input-data-admin-server-names.json`
- **Purpose:** Legacy input using named server map (`servers` object keys like `testServer0`).
- **Important symbols/config:** Worker limits, keepalive knobs, per-service `auth`, client `privateData`; lacks newer fields (`id`, `auth_pending`, `next_client_id`, `max_anonymous_clients`, `unlinkUNIX`).
- **Dependencies/integration role:** Exercises parser path that preserves server names and upgrades old client/service/socket schema.
- **Risks:** Name-keyed object vs array parsing can regress when refactoring collection handling.
- **Study notes:** Compare with `output-data-admin-server-names.json` to see default injection and normalization behavior.

### `sources/virtualization-containers/libvirt/tests/virnetdaemondata/input-data-admin.json`
- **Purpose:** Legacy admin input with `servers` as array (no explicit names).
- **Important symbols/config:** Same core server/service/client fields as above; no client IDs/pending flags.
- **Dependencies/integration role:** Validates array-to-named-server canonicalization (output becomes `testServer0`, `testServer1` map).
- **Risks:** Implicit server naming rules are easy to break if enumeration order changes.
- **Study notes:** This fixture captures structural migration from list-based to map-based server representation.

### `sources/virtualization-containers/libvirt/tests/virnetdaemondata/input-data-anon-clients.json`
- **Purpose:** Input variant introducing `max_anonymous_clients` and explicit `unlinkUNIX` booleans.
- **Important symbols/config:** Single-server top-level format (no `servers` container); socket unlink policy differs for services (`true`) vs clients (`false`).
- **Dependencies/integration role:** Tests older single-server document upgrade into canonical multi-server map.
- **Risks:** Mismatch between expected server count and input shape can raise server-creation errors.
- **Study notes:** Paired with both success JSON and failure `.err` expectations in this dataset.

### `sources/virtualization-containers/libvirt/tests/virnetdaemondata/input-data-client-auth-pending-failure.json`
- **Purpose:** Negative fixture for invalid auth state combination.
- **Important symbols/config:** Client has `auth: 0` and `auth_pending: true`, with explicit `id` and `next_client_id`.
- **Dependencies/integration role:** Exercises validator rejecting inconsistent auth-progress state.
- **Risks:** If validator weakens, invalid connection states may deserialize silently.
- **Study notes:** Expected error text is fixed in paired `.err` file; treat as contract.

### `sources/virtualization-containers/libvirt/tests/virnetdaemondata/input-data-client-auth-pending.json`
- **Purpose:** Positive fixture for mixed pending/non-pending client authentication.
- **Important symbols/config:** One client `auth_pending: false` (`auth:0`), another `auth_pending:true` (`auth:2`), IDs and `next_client_id` present.
- **Dependencies/integration role:** Confirms parser preserves explicit auth transition flags where valid.
- **Risks:** Boolean defaulting bugs could overwrite explicit `false`.
- **Study notes:** Output mainly adds socket defaults (`unlinkUNIX`) and preserves IDs/state.

### `sources/virtualization-containers/libvirt/tests/virnetdaemondata/input-data-client-ids.json`
- **Purpose:** Fixture for explicit client ID persistence and allocation cursor (`next_client_id`).
- **Important symbols/config:** Two clients with IDs 2/3; no `auth_pending` field in input.
- **Dependencies/integration role:** Verifies loader backfills missing per-client pending flag while keeping IDs intact.
- **Risks:** Auto-generated pending defaults may mask semantic distinction between historical and active auth state.
- **Study notes:** Output shows default `auth_pending:true` insertion for legacy clients.

### `sources/virtualization-containers/libvirt/tests/virnetdaemondata/input-data-client-timestamp.json`
- **Purpose:** Fixture adding per-client `conn_time`.
- **Important symbols/config:** `conn_time: 1234567890` on both clients, IDs 1/2, `next_client_id:3`.
- **Dependencies/integration role:** Ensures timestamp field survives read/write normalization unchanged.
- **Risks:** Time type/width conversions can truncate or reinterpret epoch values.
- **Study notes:** Useful sentinel for schema migrations that touch client metadata.

### `sources/virtualization-containers/libvirt/tests/virnetdaemondata/input-data-initial.json`
- **Purpose:** Baseline earliest-format single-server state document.
- **Important symbols/config:** Core worker/keepalive/services/clients only; no IDs, no anonymous limit, no pending flag, no unlink flag.
- **Dependencies/integration role:** Canonical backward-compat starting point for upgrade path.
- **Risks:** Any parser assumptions requiring newer fields would break this fixture first.
- **Study notes:** Output demonstrates full default synthesis for many later-added fields.

### `sources/virtualization-containers/libvirt/tests/virnetdaemondata/input-data-invalid-max-clients-failure.json`
- **Purpose:** Negative fixture for capacity constraint validation.
- **Important symbols/config:** `max_clients:5` with `max_anonymous_clients:10` (invalid relationship).
- **Dependencies/integration role:** Confirms server-level limit checks run during load.
- **Risks:** Missing invariant checks can permit impossible runtime accounting states.
- **Study notes:** Paired error text explicitly references auth-waiting client bound logic.

### `sources/virtualization-containers/libvirt/tests/virnetdaemondata/input-data-no-keepalive-required.json`
- **Purpose:** Legacy fixture where `keepaliveRequired` is absent.
- **Important symbols/config:** Two-server array input, standard services/clients.
- **Dependencies/integration role:** Tests backward compatibility for removed/optional keepalive-required field.
- **Risks:** Loader may incorrectly assume mandatory boolean and reject old documents.
- **Study notes:** Output shows omission is tolerated and normalized structure still produced.

### `sources/virtualization-containers/libvirt/tests/virnetdaemondata/output-data-admin-server-names.json`
- **Purpose:** Expected normalized output for named-server admin legacy input.
- **Important symbols/config:** Added defaults: `max_anonymous_clients:100`, `next_client_id:3`, client `id`, `auth_pending:true`, socket `unlinkUNIX`.
- **Dependencies/integration role:** Golden file for serializer canonical form after reading old schema.
- **Risks:** Any intended schema evolution requires updating this golden file and related parser logic together.
- **Study notes:** Shows deterministic server-name preservation plus default field synthesis.

### `sources/virtualization-containers/libvirt/tests/virnetdaemondata/output-data-admin.json`
- **Purpose:** Canonical output for array-based admin input.
- **Important symbols/config:** Same normalization as previous file, plus generated server names in map form.
- **Dependencies/integration role:** Validates conversion from positional server list to keyed server dictionary.
- **Risks:** Non-deterministic naming/order would cause flaky fixture comparisons.
- **Study notes:** Structural migration behavior is easiest to study here versus its input counterpart.

### `sources/virtualization-containers/libvirt/tests/virnetdaemondata/output-data-anon-clients.err`
- **Purpose:** Expected failure string for anon-clients error path.
- **Important symbols/config:** `internal error: Server testServer1 was not created`.
- **Dependencies/integration role:** Asserts exact diagnostic produced by test harness/libvirt error layer.
- **Risks:** Overly strict full-string matching can fail on harmless wording changes.
- **Study notes:** Indicates a scenario where parser expects additional server creation in this test path.

### `sources/virtualization-containers/libvirt/tests/virnetdaemondata/output-data-anon-clients.json`
- **Purpose:** Success golden output for anon-client-aware legacy input.
- **Important symbols/config:** Preserves explicit `max_anonymous_clients:10`; normalizes remaining defaults (`id`, `auth_pending`, `next_client_id`, `unlinkUNIX`).
- **Dependencies/integration role:** Confirms field-specific upgrade without clobbering provided anonymous limit.
- **Risks:** Defaulting logic might overwrite explicit limits if precedence handling regresses.
- **Study notes:** Single server emitted as `testServer0` map entry.

### `sources/virtualization-containers/libvirt/tests/virnetdaemondata/output-data-client-auth-pending-failure.err`
- **Purpose:** Golden error for invalid auth/auth_pending combination.
- **Important symbols/config:** Exact message about invalid pair in JSON state document.
- **Dependencies/integration role:** Locks behavior of auth-state validation.
- **Risks:** Validation rule changes require coordinated update of both behavior and expected message.
- **Study notes:** Use as oracle when modifying auth-state enums/semantics.

### `sources/virtualization-containers/libvirt/tests/virnetdaemondata/output-data-client-auth-pending.json`
- **Purpose:** Expected normalized output for valid mixed auth-pending input.
- **Important symbols/config:** Retains explicit pending flags; adds `unlinkUNIX` under sockets.
- **Dependencies/integration role:** Ensures serializer is lossless for explicit auth workflow state.
- **Risks:** Accidental normalization to all-true/all-false pending would hide protocol bugs.
- **Study notes:** Helpful regression target for auth handshake state machine refactors.

### `sources/virtualization-containers/libvirt/tests/virnetdaemondata/output-data-client-ids.json`
- **Purpose:** Golden output for explicit client IDs input.
- **Important symbols/config:** IDs preserved; missing legacy `auth_pending` defaulted to `true`.
- **Dependencies/integration role:** Validates interplay of ID persistence and inferred auth state.
- **Risks:** Coupling ID logic with auth defaulting could mis-handle partially upgraded documents.
- **Study notes:** Good fixture to verify `next_client_id` monotonic consistency.

### `sources/virtualization-containers/libvirt/tests/virnetdaemondata/output-data-client-timestamp.json`
- **Purpose:** Canonical output for timestamp-bearing client records.
- **Important symbols/config:** `conn_time` preserved; other normalization fields injected.
- **Dependencies/integration role:** Guards against dropping optional temporal metadata during rewrite.
- **Risks:** Timestamp serialization format changes can break compatibility.
- **Study notes:** Use when touching client struct serialization/deserialization ordering.

### `sources/virtualization-containers/libvirt/tests/virnetdaemondata/output-data-initial.json`
- **Purpose:** Canonical upgraded output for earliest baseline input.
- **Important symbols/config:** Demonstrates full set of inferred defaults for legacy documents.
- **Dependencies/integration role:** Primary regression anchor for oldest supported schema.
- **Risks:** Any backward-incompatible parser change likely detected here first.
- **Study notes:** Compare against `input-data-initial.json` to understand complete migration rules.

### `sources/virtualization-containers/libvirt/tests/virnetdaemondata/output-data-invalid-max-clients-failure.err`
- **Purpose:** Expected validation error for bad max-client relationship.
- **Important symbols/config:** Message: overall max clients cannot be less than clients awaiting auth.
- **Dependencies/integration role:** Confirms capacity invariants enforced at load time.
- **Risks:** Ambiguity between anonymous limit and pending-auth count can cause future rule confusion.
- **Study notes:** Keep wording stable only if tests intentionally check exact strings.

### `sources/virtualization-containers/libvirt/tests/virnetdaemondata/output-data-no-keepalive-required.json`
- **Purpose:** Expected output when old input omits `keepaliveRequired`.
- **Important symbols/config:** Normalized servers map with defaults; no explicit reintroduction of `keepaliveRequired`.
- **Dependencies/integration role:** Verifies omission remains backward-compatible and non-fatal.
- **Risks:** Future schema hardening might inadvertently require deprecated field.
- **Study notes:** Confirms tolerance of optional historical fields across multi-server documents.


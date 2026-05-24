# Research: sources/virtualization-containers/moby/daemon/server/router/image/image_list_response_test.go

Source group: `group-032653-1af44e00ffef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/server/router/image/backend.go`
- **Purpose:** Defines the router-facing contracts for image operations, split into image lifecycle, import/export, and registry actions.
- **Important symbols/config:**
  - `Backend` = composition of `imageBackend`, `importExportBackend`, `registryBackend`.
  - `Searcher` interface handles registry search with filters/auth/headers.
  - Method signatures carry API-shaping options types (`imagebackend.*Opts`, `filters.Args`, `ocispec.Platform`).
- **Dependencies:** `distribution/reference`, Moby API types (`image`, `registry`), daemon internals (`filters`, `internal/image`), OCI platform spec.
- **Integration role:** This is the seam between HTTP route handlers and daemon implementation; router code depends only on interfaces, enabling decoupling/testing.
- **Risks:**
  - Interface growth can cascade across all backend implementations.
  - Platform handling appears in many methods; inconsistent implementation could cause API/version drift.
- **Study notes:** Map each interface method to route handlers in `image_routes.go` to understand full request flow.

### `sources/virtualization-containers/moby/daemon/server/router/image/image.go`
- **Purpose:** Constructs and exposes the image HTTP router and registers all image endpoints.
- **Important symbols/config:**
  - `imageRouter{backend, searcher, routes}`.
  - `NewRouter(...)` initializes and calls `initRoutes()`.
  - Route table includes GET/POST/DELETE endpoints and one minimum API gate (`/images/prune` requires `1.25`).
- **Dependencies:** Generic router package (`daemon/server/router`), local handler methods implemented in `image_routes.go`.
- **Integration role:** Central endpoint wiring; establishes path patterns like `{name:.*}` and method-to-handler mapping.
- **Risks:** Route ordering/pattern specificity matters (`/images/get` vs `/images/{name:.*}/get`); accidental changes can alter dispatch behavior.
- **Study notes:** Use this file as the authoritative endpoint index before diving into handler details.

### `sources/virtualization-containers/moby/daemon/server/router/image/image_list_response_test.go`
- **Purpose:** Verifies backward-compat serialization behavior for image list responses around `VirtualSize`.
- **Important symbols/config:**
  - Uses `compat.Wrap(..., compat.WithExtraFields(...))` to inject legacy fields.
  - Asserts `VirtualSize == Size` for API `<1.44` style output, and absence otherwise.
- **Dependencies:** `api/types/image`, `daemon/internal/compat`, `gotest.tools` assertions.
- **Integration role:** Guards compatibility contract relied on by older Docker API clients.
- **Risks:** Only tests JSON shape/value equality in controlled structs; does not validate full router/version gate path.
- **Study notes:** Pair with `getImagesJSON` implementation in `image_routes.go` where wrapping is conditionally applied.

### `sources/virtualization-containers/moby/daemon/server/router/image/image_routes.go`
- **Purpose:** Implements all image API handlers: create/pull/import, push, get/export, load, delete, inspect, list, history, tag, search, prune.
- **Important symbols/config:**
  - Strong API-version branching via `versions.GreaterThanOrEqualTo` / `LessThan`.
  - Compatibility shims using `compat.Wrap` and extra legacy fields (`VirtualSize`, `ContainerConfig`, legacy `Config`, etc.).
  - Platform parsing gates by endpoint/version (`1.32`, `1.46`, `1.48`, `1.49`, `1.50`, `1.52`, `1.54`).
  - `validateRepoName` blocks reserved `scratch` in pull path.
  - `missingImageError` marks blank-name delete as invalid parameter.
- **Dependencies:** HTTP utilities, auth decoding, filters, progress/stream formatting, backend interfaces, OCI/platform parsing, digest/reference parsing.
- **Integration role:** Main translation layer from HTTP/query/header semantics into backend calls and response serialization contracts.
- **Risks:**
  - High compatibility complexity: many version-specific branches are regression-prone.
  - Error/stream behavior differs depending on whether output already flushed; can affect client-visible failure mode.
  - Mixed parameter names (`platform`, `platforms`) across handlers can confuse clients/maintainers.
  - Intentional tolerance of malformed auth headers may hide client misconfigurations.
- **Study notes:** Build a matrix of endpoint × API version × field/param behavior; this file is effectively protocol-compat policy.

### `sources/virtualization-containers/moby/daemon/server/router/image/inspect_response.go`
- **Purpose:** Centralizes legacy image config field sets used to emulate historical inspect response payloads.
- **Important symbols/config:**
  - `legacyConfigFields` map with keys `"v1.49"` and `"v1.50-v1.51"`.
  - Values are default field maps injected into `Config` for older APIs.
- **Dependencies:** None beyond package scope; consumed by inspect handler/tests.
- **Integration role:** Data-only compatibility table used by `getImagesByName` to preserve old JSON field presence semantics.
- **Risks:** Static map must stay aligned with historical API behavior; accidental edits can silently break older clients.
- **Study notes:** Compare map contents with comments/issues referenced in file for rationale behind each field set.

### `sources/virtualization-containers/moby/daemon/server/router/image/inspect_response_test.go`
- **Purpose:** Tests how legacy config injection merges with real `ImageConfig` during JSON serialization.
- **Important symbols/config:**
  - Table-driven cases: empty config, normal config, `<1.50` legacy set, `1.50-1.51` legacy set.
  - Wraps `image.InspectResponse` using `compat.WithExtraFields({"Config": legacyConfig})`.
  - Verifies exact serialized `Config` JSON string.
- **Dependencies:** Docker/OCI image config types, `compat` wrapper, `gotest.tools`.
- **Integration role:** Ensures compatibility wrapper semantics: explicit config values override legacy defaults while preserving legacy-required keys.
- **Risks:** String-equality JSON assertion is strict but can be brittle if marshal ordering/shape assumptions change.
- **Study notes:** This test complements route-level behavior by validating the low-level merge contract used in inspect responses.


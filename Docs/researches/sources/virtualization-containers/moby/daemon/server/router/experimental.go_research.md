# Research: sources/virtualization-containers/moby/daemon/server/router/experimental.go

Source group: `group-032646-4a1e8bf69e7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/server/router/experimental.go`

**Purpose**
- Adds an opt-in wrapper for API routes that are considered experimental.
- Default behavior is disabled; wrapped routes return a “not implemented” style error until explicitly enabled.

**Important symbols / configuration**
- `ExperimentalRoute` extends `Route` with `Enable()` / `Disable()`.
- `experimentalRoute` stores:
  - `local Route` (original route metadata + handler source)
  - `handler httputils.APIFunc` (current active handler)
- `Experimental(r Route) Route` wraps any route and initializes it as disabled (`experimentalHandler`).
- `notImplementedError` includes `NotImplemented()` marker method, likely used by daemon error-to-HTTP mapping.
- `Enable()` switches handler to `local.Handler()`, `Disable()` restores `experimentalHandler`.

**Dependencies**
- `httputils.APIFunc` function type for route handlers.
- `context`, `net/http` for handler signature.

**Integration role**
- Works as a `RouteWrapper`-style concept (though implemented separately): route metadata (`Method`, `Path`) is always preserved, only handler behavior is switched.
- Lets higher-level daemon startup/runtime logic gate endpoints based on experimental mode.

**Risks**
- `Enable()`/`Disable()` mutate `handler` without synchronization; safe if done during setup, risky if toggled concurrently with live traffic.
- Error text is user-facing and tightly coupled to “experimental mode” wording.

**Study notes**
- This file uses marker-interface-style errors (`NotImplemented()`) instead of explicit status codes.
- Experimental gating is behavior-level (handler swap), not route-registration-level.

---

## `sources/virtualization-containers/moby/daemon/server/router/local.go`

**Purpose**
- Defines the concrete route implementation (`localRoute`) and constructors for HTTP methods.
- Provides route wrapping/extensibility via `RouteWrapper`.
- Implements API version gating with `WithMinimumAPIVersion`.

**Important symbols / configuration**
- `RouteWrapper func(r Route) Route`: composable decorators for routes.
- `NewRoute(method, path, handler, opts...)`:
  - Creates base `localRoute`.
  - Applies wrappers in order (`for _, o := range opts`).
- Convenience constructors: `NewGetRoute`, `NewPostRoute`, `NewPutRoute`, `NewDeleteRoute`, `NewOptionsRoute`, `NewHeadRoute`.
- `WithMinimumAPIVersion(minAPIVersion string)`:
  - Reads client API version from context (`httputils.VersionFromContext`).
  - Rejects if `versions.LessThan(v, minAPIVersion)`.
  - Returns `versionError`, which has `InvalidParameter()` marker method.

**Dependencies**
- `daemon/internal/versions` for semantic-ish version comparison.
- `daemon/server/httputils` for handler type and context version extraction.
- `net/http`, `context`.

**Integration role**
- Core constructor layer used by feature routers to define endpoints uniformly.
- Wrappers allow cross-cutting policy (version gating, experimental gating, etc.) without changing business handlers.

**Risks**
- Wrapper order matters; behavior can change if options are reordered.
- Version check only runs when context version is non-empty (`v != ""`), so unversioned requests bypass this guard.
- Comment notes deliberate `400` instead of ideal `404`; clients may depend on this non-RESTful behavior.

**Study notes**
- Error typing via `InvalidParameter()` likely maps to daemon’s API error taxonomy.
- Pattern is simple decorator composition around `Route`.

---

## `sources/virtualization-containers/moby/daemon/server/router/router.go`

**Purpose**
- Declares the minimal interfaces for the routing subsystem.

**Important symbols / configuration**
- `Router` interface: `Routes() []Route` for route group providers.
- `Route` interface:
  - `Handler() httputils.APIFunc`
  - `Method() string`
  - `Path() string`

**Dependencies**
- Only `httputils.APIFunc`.

**Integration role**
- Serves as the contract between feature-specific route providers and server registration/middleware layers.
- Enables wrappers (`local.go`, `experimental.go`) to remain interchangeable through interface conformance.

**Risks**
- Minimal interface gives flexibility but no compile-time constraints on path normalization, method validity, or conflict detection.

**Study notes**
- This file is the abstraction anchor; concrete behavior lives in `local.go` and wrappers like `experimental.go`.


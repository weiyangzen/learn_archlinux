# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/hooks/monitor.go

Source group: `group-035624-c6cf72a77719`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/hooks/README.md`
- **Purpose**: Explains OCI hook behavior and why Podman/CRI-O use selective hook activation instead of always running all hooks.
- **Important configuration**:
  - Hook config format is documented in `docs/oci-hooks.5.md`.
  - Mentions lifecycle stages (`prestart`, `poststart`, `poststop`) and performance implications.
  - References default runtime flow where OCI config is generated before `runc` execution.
- **Dependencies/links**: OCI runtime spec, `runc`, and external hook projects (e.g., `oci-systemd-hook`).
- **Integration role**: Serves as design rationale for the code in this package: match conditions + stage routing to avoid unnecessary hook executions.
- **Risks/notes**:
  - Performance overhead is explicit: hooks stall container startup/shutdown paths.
  - Doc links point at older runtime-spec version (`v1.0.1`), so stage semantics should be validated against current spec in upstream code.
- **Study notes**: Use this as conceptual context; implementation details are in `hooks.go`, `read.go`, and versioned hook parsers under `hooks/1.0.0` and `hooks/0.1.0`.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/hooks/hooks.go`
- **Purpose**: Core manager for loading hook definitions and injecting matched hooks into an OCI `rspec.Spec`.
- **Important symbols/configuration**:
  - `Version` re-exports current hook schema version.
  - `DefaultDir` = `/usr/share/containers/oci/hooks.d`, `OverrideDir` = `/etc/containers/oci/hooks.d`.
  - `Manager` fields:
    - `hooks map[string]*current.Hook` keyed by filename
    - `directories` ordered low→high precedence
    - `extensionStages` for non-standard or caller-handled stages
    - `lock` for map mutation/read coordination
  - `New(...)`: loads hook files from configured directories using `ReadDir`.
  - `Hooks(...)`: deterministic (case-insensitive filename sort), evaluates `When.Match`, then routes hooks either:
    - into OCI spec stages (`CreateContainer`, `CreateRuntime`, `Poststart`, `Poststop`, `StartContainer`), or
    - into returned `extensionStageHooks` for caller-managed stages.
- **Dependencies**:
  - `github.com/opencontainers/runtime-spec/specs-go` for OCI structs.
  - `go.podman.io/common/pkg/hooks/1.0.0` for hook model and matching.
  - `logrus` for debug logging.
- **Integration role**: Bridge between static hook JSON definitions and runtime OCI spec mutation prior to container execution.
- **Risks/notes**:
  - Unknown stage causes hard error and aborts hook processing.
  - `New` ignores its context parameter (`_ context.Context`), so no cancellation during initial load.
  - Precedence is per filename across directories; same logical hook under different filenames will not override.
- **Study notes**: Verify stage compatibility with runtime-spec version in use; inspect `current.Hook.When.Match` and `Validate()` behavior for exact match semantics.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/hooks/monitor.go`
- **Purpose**: Watches hook directories and hot-reloads `Manager.hooks` when files change.
- **Important symbols/configuration**:
  - `Monitor(ctx, sync chan<- error)`:
    - Sends first sync result after watcher setup (`nil` on success).
    - Sends second result on exit (`ctx.Err()`), then closes `sync`.
  - On each fsnotify event: rebuilds entire hooks map by re-reading all configured directories.
- **Dependencies**:
  - `github.com/fsnotify/fsnotify` for filesystem events.
  - `current.Hook` map type.
- **Integration role**: Enables long-running daemons (CRI-O/libpod paths) to pick up hook config changes without restart.
- **Risks/notes**:
  - Full reload on every event can be expensive under high file churn.
  - `watcher.Errors` channel is not consumed; potential missed diagnostics and possible backpressure issues depending on fsnotify behavior.
  - On cancellation, returning `context.Canceled` via sync may be expected shutdown, but callers must not treat it as operational failure.
- **Study notes**: If reliability issues appear, inspect event storm handling and whether debounce/coalescing or explicit `Errors` handling is needed.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/hooks/read.go`
- **Purpose**: File/directory loader and version-dispatch parser for hook JSON configs.
- **Important symbols/configuration**:
  - `ErrNoJSONSuffix`: non-`.json` files are ignored by callers.
  - `Readers map[string]reader`: version string → parser function.
  - `Read(path, extensionStages)`:
    - Enforces `.json` suffix.
    - Reads file content.
    - Dispatches parser via embedded `version` field.
    - Validates parsed hook with `hook.Validate(extensionStages)`.
  - `ReadDir(...)`:
    - Iterates directory entries.
    - Loads valid hooks into provided map by filename.
    - Aggregates non-fatal per-file errors while continuing.
  - `init()` registers parsers:
    - current `1.0.0`
    - old `0.1.0`
    - empty version fallback to old parser.
- **Dependencies**:
  - `encoding/json`, filesystem/path packages.
  - Versioned hook packages `hooks/0.1.0` and `hooks/1.0.0`.
- **Integration role**: Normalizes mixed-version hook configs and supports override layering by filename.
- **Risks/notes**:
  - `Readers` is package-global and mutable; external mutation could alter parsing behavior.
  - Error aggregation in `ReadDir` preserves progress but may return chained errors that are hard to parse.
  - Empty version maps to old format, which is convenient but may hide missing-version config drift.
- **Study notes**: For debugging parse failures, inspect exact JSON schema differences between old/current parser packages and `Validate` stage constraints.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/hooks/version.go`
- **Purpose**: Minimal struct for first-pass JSON version probing.
- **Important symbols/configuration**:
  - `type version struct { Version string \`json:"version"\` }`
- **Dependencies**: Used by `read()` in `read.go` with `json.Unmarshal`.
- **Integration role**: Enables parser dispatch before full schema decode.
- **Risks/notes**: If `version` field is absent/empty, dispatch falls back to `Readers[""]` (old parser), so behavior depends on that init registration.
- **Study notes**: Keep this tiny type aligned with any future versioning strategy changes (e.g., required vs optional version).


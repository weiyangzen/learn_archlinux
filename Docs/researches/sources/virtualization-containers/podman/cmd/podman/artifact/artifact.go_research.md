# Research: sources/virtualization-containers/podman/cmd/podman/artifact/artifact.go

Source group: `group-034563-f496f6781abb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/cmd/podman/artifact/add.go`
- **Purpose**: Implements `podman artifact add`, ingesting one or more local files as artifact blobs into local OCI artifact storage.
- **Important symbols/config**:
  - `addCmd`: Cobra command (`MinimumNArgs(2)`, artifact ref + paths).
  - `AddOptionsWrapper`: wraps `entities.ArtifactAddOptions` plus CLI-only `AnnotationsCLI`.
  - Flags: `--annotation`, `--type` (artifact MIME), `--append`, `--replace`, `--file-type`.
  - `add()`: validates mutually exclusive `--append/--replace`, parses annotations, maps file paths into `[]entities.ArtifactBlob`, calls `ImageEngine().ArtifactAdd`.
- **Dependencies**:
  - CLI plumbing: `cobra`, `registry`, `common` completion.
  - Domain/API: `entities`, `utils.ParseAnnotations`.
  - Filesystem naming: `filepath.Base`.
- **Integration role**: Frontend translator from CLI flags/args to domain `ArtifactAdd` API call; prints resulting artifact digest.
- **Risks**:
  - No explicit path existence/readability precheck (delegated to backend).
  - Annotation parsing is strict; malformed `key=value` fails command.
- **Study notes**:
  - Wrapper pattern prevents CLI-only fields leaking into API structs.
  - Blob title defaults to basename (`FileName`), which impacts later extraction-by-title flows.

### FILE: `sources/virtualization-containers/podman/cmd/podman/artifact/artifact.go`
- **Purpose**: Defines top-level `podman artifact` command group.
- **Important symbols/config**:
  - `artifactCmd`: `RunE: validate.SubCommandExists` ensures subcommand required.
  - Registered in `registry.Commands` without parent (root-level command).
- **Dependencies**: `cobra`, `registry`, `validate`.
- **Integration role**: Namespace/entrypoint for all artifact lifecycle subcommands.
- **Risks**: Minimal; behavior depends on correct subcommand registration elsewhere.
- **Study notes**: Standard Podman command-group pattern.

### FILE: `sources/virtualization-containers/podman/cmd/podman/artifact/extract.go`
- **Purpose**: Implements `podman artifact extract`, unpacking artifact blobs to local path.
- **Important symbols/config**:
  - `extractCmd`: requires exactly 2 args (`ARTIFACT PATH`).
  - `extractOpts` (`entities.ArtifactExtractOptions`) with flags `--digest`, `--title` for blob filtering.
  - `extract()`: direct call to `ImageEngine().ArtifactExtract`.
- **Dependencies**: `cobra`, completion/common, `registry`, `entities`.
- **Integration role**: Thin CLI wrapper over artifact extraction API.
- **Risks**:
  - `--digest` and `--title` interaction rules are not enforced here (backend must resolve conflicts/precedence).
  - Example uses `Extract` capitalization, likely cosmetic docs inconsistency.
- **Study notes**: Reuses `AutocompleteArtifactAdd` for args completion, which may be semantically loose but functional.

### FILE: `sources/virtualization-containers/podman/cmd/podman/artifact/inspect.go`
- **Purpose**: Implements `podman artifact inspect`, outputting artifact metadata in JSON or templated format.
- **Important symbols/config**:
  - `inspectCmd` with `--format/-f` default `"json"`.
  - `artifactInspect()`: calls `ImageEngine().ArtifactInspect`, then:
    - JSON path via `utils.PrintGenericJSON`.
    - Template path via `report.New(...).Parse(...)` and `rpt.Execute`.
  - Uses `inspect.InspectNormalize` for format normalization.
- **Dependencies**: report/template stack, inspect helpers, registry engine, entities.
- **Integration role**: Bridges inspect domain report to Podman-wide inspect formatting behavior.
- **Risks**:
  - Template execution workaround wraps single object into `[]any`; indicates underlying formatter expectation mismatch.
  - Help text says “Format volume output” (copy/paste wording issue).
- **Study notes**:
  - `inspectOpts.Type` is referenced in normalize path though not set by local flags; inherited struct behavior worth tracing in shared inspect code.

### FILE: `sources/virtualization-containers/podman/cmd/podman/artifact/list.go`
- **Purpose**: Implements `podman artifact ls/list` with table/template output.
- **Important symbols/config**:
  - `listCmd` alias `list`, no args.
  - `listFlagType`: `format`, `noHeading`, `noTrunc`.
  - `artifactListOutput`: render model with computed `Created()` and `CreatedAt()`.
  - Default template: repository, tag, digest, created, size.
  - `outputTemplate()`: maps backend reports, parses reference/tag, truncates digest unless `--no-trunc`, parses created annotation RFC3339Nano, renders headers/report.
- **Dependencies**:
  - Formatting: `report`, `docker/go-units`.
  - OCI annotations: `imgspecv1.AnnotationCreated`.
  - Name parsing: `containers/image` reference parser.
- **Integration role**: Converts low-level artifact/manifests into user-facing list presentation consistent with Podman report engine.
- **Risks**:
  - Hard dependency on parseable reference names; invalid names hard-fail listing.
  - Assumes digest length sufficient for `[0:12]` truncation (normally true for sha256 hex, but assumption is implicit).
  - Created timestamp parse failure aborts full list.
- **Study notes**:
  - `VirtualSize`/`virtualBytes` exist for template extensibility/sorting parity patterns, even if not in default columns.
  - Comment notes current single-manifest assumption (future multi-arch/variant work area).

### FILE: `sources/virtualization-containers/podman/cmd/podman/artifact/pull.go`
- **Purpose**: Implements `podman artifact pull` from registry into local store.
- **Important symbols/config**:
  - `pullOptionsWrapper`: embeds `entities.ArtifactPullOptions` plus CLI-only `TLSVerifyCLI`, raw creds, decryption keys.
  - Flags: `--creds`, `--quiet`, `--tls-verify`, `--authfile`, `--decryption-key`, `--retry`, `--retry-delay`, plus local-only `--cert-dir`.
  - `artifactPull()`: maps CLI booleans to `types.OptionalBool`, validates authfile, parses creds, builds decrypt config via `buildah/cli.DecryptConfig`, sets writer when not quiet, calls `ArtifactPull`.
- **Dependencies**:
  - Auth/credential utilities: `auth`, `util.ParseRegistryCreds`.
  - Transport semantics: `types.OptionalBool`.
  - Decryption config: `buildah/pkg/cli`.
- **Integration role**: Policy/flag normalization layer before invoking domain pull API.
- **Risks**:
  - Remote mode hides decryption key flag, so capability differs by client mode.
  - Retry/retry-delay are string/uint parsed late; malformed values surface at runtime.
- **Study notes**:
  - Uses changed-flag checks to preserve unset/default tri-state semantics (important for compatibility with config defaults).

### FILE: `sources/virtualization-containers/podman/cmd/podman/artifact/push.go`
- **Purpose**: Implements `podman artifact push` from local store to registry.
- **Important symbols/config**:
  - `pushOptionsWrapper`: embeds `entities.ArtifactPushOptions`; adds CLI-only TLS/creds/signing/encryption/digestfile fields.
  - Flags: `--authfile`, `--cert-dir`, `--creds`, `--digestfile`, `--quiet`, `--retry`, `--retry-delay`, signing flags, `--tls-verify`; some encryption/compression flags commented out.
  - Defaults `pushOptions.All = true`.
  - `artifactPush()`: optional-bool TLS mapping, authfile check, creds parse, writer selection, signing prep/cleanup, encryption config creation, retry mapping, calls `ArtifactPush`.
- **Dependencies**:
  - Signing stack: `common.DefineSigningFlags`, `common.PrepareSigning`.
  - Auth/creds: `auth`, `util`.
  - Encryption helpers: `buildah/cli.EncryptConfig`.
- **Integration role**: Main CLI boundary for outbound artifact distribution, including security/signing behaviors.
- **Risks**:
  - `digestfile` flag is defined but not consumed in this function; effect depends on embedded struct wiring elsewhere.
  - Remote mode hides `quiet`, `cert-dir`, and even `compress` (though compress flag is commented out), indicating potential stale hide logic.
  - Command `Use` string ends with `ARTIFACT.` (trailing period typo).
- **Study notes**:
  - Similar tri-state TLS handling as pull.
  - Several TODO/commented sections show in-progress parity decisions with image push features.

### FILE: `sources/virtualization-containers/podman/cmd/podman/artifact/rm.go`
- **Purpose**: Implements `podman artifact rm/remove`, deleting local artifacts by name/digest or all.
- **Important symbols/config**:
  - `rmCmd`: aliases `remove`, args validated by `checkAllAndArgs`.
  - Flags: `--all/-a`, `--ignore/-i`.
  - `rm()`: sets `rmOptions.Artifacts = args`, calls `ImageEngine().ArtifactRm`, prints each removed digest.
  - `checkAllAndArgs()`: enforces `--all` xor explicit artifact args; requires at least one target when not `--all`.
- **Dependencies**: `cobra`, `registry`, `entities`, autocomplete common.
- **Integration role**: Deletion control path with client-side argument safety checks before backend call.
- **Risks**:
  - Global `rmOptions` mutated per invocation; typical CLI lifecycle is single-run, but global-state pattern can complicate tests.
- **Study notes**:
  - Clear local validation prevents ambiguous destructive invocations.
  - `--ignore` semantics delegated to backend implementation.


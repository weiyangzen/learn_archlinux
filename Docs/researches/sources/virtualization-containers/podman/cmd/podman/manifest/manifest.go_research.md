# Research: sources/virtualization-containers/podman/cmd/podman/manifest/manifest.go

Source group: `group-034576-082d4ebdf29f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/cmd/podman/manifest/add.go`
- **Purpose:** Implements `podman manifest add` for adding images or OCI artifacts to a manifest list/index.
- **Important symbols/configuration:** `manifestAddOptsWrapper` separates API options (`entities.ManifestAddOptions`) from CLI-only fields (`tlsVerifyCLI`, `credentialsCLI`, `artifact*`). `--artifact` gates artifact-only flags. `SkipTLSVerify` uses `types.OptionalBool` to preserve “unset vs set”.
- **Dependencies:** `cobra` (command/flags), `registry.ImageEngine()` (backend ops), `auth`/`util.ParseRegistryCreds`, `os.ReadFile` for artifact config payload, image-spec annotation constant.
- **Integration role:** Frontend validation and option normalization before dispatching to either `ManifestAdd` or `ManifestAddArtifact`.
- **Risks:** Global mutable `manifestAddOpts` can retain state across invocations in-process; artifact config file is loaded as raw bytes/string with minimal validation; mutual exclusion of `--insecure` and `--tls-verify` enforced only at runtime.
- **Study notes:** Clear pattern for “CLI wrapper struct + engine call”; good reference for mixed-mode commands (image path vs artifact path).

## `sources/virtualization-containers/podman/cmd/podman/manifest/annotate.go`
- **Purpose:** Implements `podman manifest annotate` to set per-entry or index-level metadata/platform fields.
- **Important symbols/configuration:** `manifestAnnotateOptsWrapper` adds CLI-only `annotations []string` and `index bool`; argument mode is conditional: `LIST --index` vs `LIST IMAGEORARTIFACT`.
- **Dependencies:** `cobra`, `registry.ImageEngine().ManifestAnnotate`, `strings.Cut` for `key=value` parsing.
- **Integration role:** Converts repeated `--annotation` flags into map form and routes to `Annotations` or `IndexAnnotations`.
- **Risks:** Duplicate annotation keys overwrite silently; empty-string checks are present but no deeper key/value validation.
- **Study notes:** Good example of dual target semantics (member vs index) enforced by argument-count and flag combinations.

## `sources/virtualization-containers/podman/cmd/podman/manifest/create.go`
- **Purpose:** Implements `podman manifest create` with optional initial members.
- **Important symbols/configuration:** `manifestCreateOptsWrapper` with CLI-only annotation slice and TLS booleans; supports `--all`, `--amend`, annotation parsing to map.
- **Dependencies:** `cobra`, `registry.ImageEngine().ManifestCreate`, `types.OptionalBool`, `strings.Cut`.
- **Integration role:** Entry point for creating local manifest/index objects and optionally pre-populating them.
- **Risks:** Annotation key collisions overwrite; same global-options state persistence concern; runtime-only conflict check for `--insecure` + `--tls-verify`.
- **Study notes:** Mirrors add/push TLS handling pattern; useful baseline for command construction without auth/cert complexity.

## `sources/virtualization-containers/podman/cmd/podman/manifest/exists.go`
- **Purpose:** Implements existence probe for local manifest lists (`podman manifest exists`).
- **Important symbols/configuration:** `ManifestExists` call result drives process exit code (`1` when not found).
- **Dependencies:** `cobra`, `registry.ImageEngine().ManifestExists`, `registry.SetExitCode`.
- **Integration role:** Script-friendly boolean check command.
- **Risks:** No output by design; automation must rely on exit code, not stdout/stderr content.
- **Study notes:** Minimal command that demonstrates Podman’s explicit exit-code plumbing.

## `sources/virtualization-containers/podman/cmd/podman/manifest/inspect.go`
- **Purpose:** Implements `podman manifest inspect` and pretty-prints JSON descriptor/index content.
- **Important symbols/configuration:** `inspectOptions entities.ManifestInspectOptions`; hidden Docker-compat flags (`--verbose`, `--insecure`), authfile validation, TLS OptionalBool handling.
- **Dependencies:** `auth`, `cobra`, `registry.ImageEngine().ManifestInspect`, `encoding/json`.
- **Integration role:** Read-only introspection surface for local/remote manifest metadata.
- **Risks:** Hidden compat flags can obscure behavior for users; full JSON marshal may be large for huge indexes.
- **Study notes:** Useful reference for command-side JSON output conventions in Podman CLI.

## `sources/virtualization-containers/podman/cmd/podman/manifest/manifest.go`
- **Purpose:** Defines the root `podman manifest` command and registers it.
- **Important symbols/configuration:** `manifestCmd` with `validate.SubCommandExists` guard and examples covering lifecycle (create/add/inspect/push/remove/rm).
- **Dependencies:** `cobra`, `registry.Commands`, `validate` package.
- **Integration role:** Namespace aggregator for all manifest subcommands.
- **Risks:** None significant here; behavior mostly delegated to subcommands.
- **Study notes:** Central registration anchor; good map of supported manifest workflows.

## `sources/virtualization-containers/podman/cmd/podman/manifest/push.go`
- **Purpose:** Implements `podman manifest push` to publish lists/indexes to remote registries.
- **Important symbols/configuration:** `manifestPushOptsWrapper` embeds `entities.ImagePushOptions` plus CLI-only fields (`TLSVerifyCLI`, `CredentialsCLI`, signing opts, digest file). Handles compression knobs (`add-compression`, `compression-format`, `compression-level`, `force-compression`) and signing prep/cleanup.
- **Dependencies:** `auth`, `util.ParseRegistryCreds`, `common.DefineSigningFlags`/`PrepareSigning`, `registry.ImageEngine().ManifestPush`, `os.WriteFile` for digest output.
- **Integration role:** Most feature-rich manifest command; bridges auth, transport security, signing, compression policy, and optional cleanup (`--rm`/`--purge`).
- **Risks:** Optional args design (`RangeArgs(1,2)` with `destSpec := args[len(args)-1]`) may blur source/destination intent for single-arg use; global mutable opts; writing digest file can fail post-push and surface as command error.
- **Study notes:** Key file for understanding Podman push-path policy decisions and CLI compatibility aliases.

## `sources/virtualization-containers/podman/cmd/podman/manifest/remove.go`
- **Purpose:** Implements `podman manifest remove` to drop one digest/member from a manifest list.
- **Important symbols/configuration:** Strict `LIST DIGEST` arity; outputs updated list ID.
- **Dependencies:** `cobra`, `registry.ImageEngine().ManifestRemoveDigest`.
- **Integration role:** Surgical mutation command between annotate/add and full rm.
- **Risks:** Error wraps list name but not digest, slightly reducing failure specificity.
- **Study notes:** Thin wrapper; useful for tracing member-removal call path.

## `sources/virtualization-containers/podman/cmd/podman/manifest/rm.go`
- **Purpose:** Implements `podman manifest rm` for deleting local manifest objects (possibly multiple).
- **Important symbols/configuration:** Uses `entities.ImageRemoveOptions` with `--ignore`; reports `Untagged` and `Deleted` entries; sets exit code from backend report.
- **Dependencies:** `registry.ImageEngine().ManifestRm`, `errorhandling.JoinErrors`, `context.Background`.
- **Integration role:** Bulk/local cleanup endpoint complementing `push --rm` and `remove`.
- **Risks:** Partial-success scenarios rely on combined report + joined errors, so callers must handle both output and exit status carefully.
- **Study notes:** Demonstrates Podman’s multi-result removal reporting model and accumulated error return pattern.


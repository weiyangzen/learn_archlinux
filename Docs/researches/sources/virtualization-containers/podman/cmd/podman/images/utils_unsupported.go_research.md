# Research: sources/virtualization-containers/podman/cmd/podman/images/utils_unsupported.go

Source group: `group-034571-d82d435fd992`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/cmd/podman/images/build.go`
- **Purpose:** Implements `podman build`, `podman image build`, and `podman buildx build` command wiring and execution.
- **Important symbols/config:** `buildCmd`, `imageBuildCmd`, `buildxBuildCmd`, global `buildOpts`, `common.DefineBuildFlags`, `common.ParseBuildOpts`.
- **Dependencies:** `registry.ImageEngine().Build`, Buildah CLI exit-code constants, `utils.ExitCodeFromBuildError`, `os.RemoveAll`, `os.WriteFile`.
- **Integration role:** Main image-build CLI entrypoint; bridges Cobra flags to engine API and normalizes exit-code behavior across local/remote.
- **Risks:** Shared global `buildOpts` across command aliases; deferred cleanup mutates outer `err`; remote exit-code parsing depends on error-string format.
- **Study notes:** Trace `common.ParseBuildOpts` and `entities` build options for full flag-to-API mapping.

### `sources/virtualization-containers/podman/cmd/podman/images/buildx.go`
- **Purpose:** Adds hidden Docker-compat `buildx` top-level command.
- **Important symbols/config:** `buildxCmd` (`Aliases: ["builder"]`, `Hidden: true`, `RunE: validate.SubCommandExists`).
- **Dependencies:** Cobra, registry command registration, validate package.
- **Integration role:** Namespace container for `buildx` subcommands; currently mostly compatibility shim.
- **Risks:** Users may assume full Docker buildx feature parity.
- **Study notes:** Compare subcommands registered under `buildxCmd` (`build`, `inspect`, `version`, `prune`).

### `sources/virtualization-containers/podman/cmd/podman/images/buildx_inspect.go`
- **Purpose:** Implements `podman buildx inspect` compatibility output.
- **Important symbols/config:** `buildNode`, `buildxInspectOutput`, `--bootstrap` (declared no-op), `runBuildxInspect`.
- **Dependencies:** `registry.ContainerEngine().Info`, host OS/Arch and `EmulatedArchitectures`.
- **Integration role:** Formats podman host info into Docker buildx-like textual layout.
- **Risks:** Hard-coded defaults (`builderName=default`, `BuildkitVersion=N/A`) may diverge from user expectations.
- **Study notes:** Output is manually printed (not report/template system), so formatting drift is possible.

### `sources/virtualization-containers/podman/cmd/podman/images/diff.go`
- **Purpose:** Implements `podman image diff`.
- **Important symbols/config:** `diffCmd`, `diffOpts *entities.DiffOptions`, `--format`.
- **Dependencies:** shared `cmd/podman/diff` package, `define.DiffImage`.
- **Integration role:** Thin adapter that sets type to image mode and forwards to generic diff implementation.
- **Risks:** Global `diffOpts` state; behavior details live outside this file.
- **Study notes:** Inspect `cmd/podman/diff` for output semantics and formatter behavior.

### `sources/virtualization-containers/podman/cmd/podman/images/exists.go`
- **Purpose:** Implements `podman image exists`.
- **Important symbols/config:** `existsCmd`, `exists()`.
- **Dependencies:** `registry.ImageEngine().Exists`, `registry.SetExitCode`.
- **Integration role:** Script-friendly existence check via exit code without stdout payload.
- **Risks:** Non-found returns success-path `nil` plus exit code 1; callers must check process status.
- **Study notes:** Useful for shell pipelines (`&& podman pull ...`).

### `sources/virtualization-containers/podman/cmd/podman/images/history.go`
- **Purpose:** Implements `podman history` and `podman image history`.
- **Important symbols/config:** global `opts` (`human`, `noTrunc`, `quiet`, `format`), `historyReporter` methods.
- **Dependencies:** `registry.ImageEngine().History`, `report` package, `docker/go-units`, package-level `json` variable.
- **Integration role:** Converts engine history layers into human/table/template/JSON output modes.
- **Risks:** Global mutable `opts` shared by aliases; manual JSON layer wrapper alters `Created` type; truncation logic hard-coded (45 chars).
- **Study notes:** `CreatedAt/CreatedSince` methods support template compatibility with Docker-style fields.

### `sources/virtualization-containers/podman/cmd/podman/images/image.go`
- **Purpose:** Defines `podman image` parent command and package-level JSON library handle.
- **Important symbols/config:** `imageCmd`, `json = registry.JSONLibrary()`.
- **Dependencies:** Cobra, registry, validate.
- **Integration role:** Root namespace for all image subcommands; shared `json` object reused across files.
- **Risks:** Implicit cross-file dependency on package-global `json`.
- **Study notes:** Central registration point; subcommands append into `registry.Commands` during init.

### `sources/virtualization-containers/podman/cmd/podman/images/import.go`
- **Purpose:** Implements `podman import` and `podman image import`.
- **Important symbols/config:** `importOpts entities.ImageImportOptions`, flags for `--change`, `--message`, `--os`, `--arch`, `--variant`, `--quiet`.
- **Dependencies:** parse validators (`ValidateFileName`, `ValidWebURL`), `multierror`, `io.Copy` stdin temp-file path.
- **Integration role:** Transforms tarball/URL/stdin source into engine `Import` request.
- **Risks:** Global `importOpts`; stdin path uses temp file copy (I/O overhead); mixed file/URL validation can produce multierror complexity.
- **Study notes:** TODO comment indicates unresolved reference normalization behavior (docker.io vs localhost naming).

### `sources/virtualization-containers/podman/cmd/podman/images/inspect.go`
- **Purpose:** Implements `podman image inspect`.
- **Important symbols/config:** `inspectOpts *entities.InspectOptions`, default `--format json`.
- **Dependencies:** generic `inspect.Inspect` command helper; inspect type schema for completion.
- **Integration role:** Sets `inspectOpts.Type = common.ImageType` and delegates.
- **Risks:** Behavior mainly external; this file is mostly command wiring.
- **Study notes:** Completion uses `inspectTypes.ImageData{}` template fields.

### `sources/virtualization-containers/podman/cmd/podman/images/list.go`
- **Purpose:** Implements `podman image list` and `podman images`.
- **Important symbols/config:** `listOptions entities.ImageListOptions`, `listFlag` presentation options, sorting via `sortImages`.
- **Dependencies:** `registry.ImageEngine().List`, `report`, `reference.Parse`, Go `cmp/slices`, units formatting.
- **Integration role:** Major formatter/transformer layer from engine summaries to table/json/quiet output.
- **Risks:** Global mutable `listOptions/listFlag`; `listFlag.readOnly` set per-loop using last image (affects format selection globally); ID presentation differs with `--no-trunc` (`sha256:` prefix).
- **Study notes:** `tokenRepoTag` handles `<none>` edge cases and docker reference parsing; verify read-only column behavior carefully.

### `sources/virtualization-containers/podman/cmd/podman/images/load.go`
- **Purpose:** Implements `podman load` and `podman image load`.
- **Important symbols/config:** `loadOpts entities.ImageLoadOptions`, `--input`, `--quiet`.
- **Dependencies:** URL download helper, file existence checks, terminal detection, temp-file stdin buffering.
- **Integration role:** Normalizes local/URL/stdin archive inputs then invokes engine `Load`.
- **Risks:** Global `loadOpts`; full stdin buffering to temp file may be costly for large images.
- **Study notes:** Refuses direct terminal stdin to prevent hanging misuse.

### `sources/virtualization-containers/podman/cmd/podman/images/mount.go`
- **Purpose:** Implements `podman image mount`.
- **Important symbols/config:** `mountOpts entities.ImageMountOptions`, `--all`, `--format`.
- **Dependencies:** `registry.ImageEngine().Mount`, `report`, package JSON helper.
- **Integration role:** Executes mount and supports single-path convenience output, table output, or custom JSON wrapper.
- **Risks:** JSON output schema differs from raw engine struct (`Names`, `Repositories`, `mountpoint`), potential compatibility assumptions.
- **Study notes:** ABI/unshare annotations indicate namespace/runtime prerequisites.

### `sources/virtualization-containers/podman/cmd/podman/images/prune.go`
- **Purpose:** Implements `podman image prune` and also registers under `buildx prune`.
- **Important symbols/config:** `pruneOpts entities.ImagePruneOptions`, `--all`, `--build-cache`, `--external`, `--force`, `--filter`.
- **Dependencies:** interactive stdin prompt, filter parser, `utils.PrintImagePruneResults`.
- **Integration role:** Interactive safety gate + filter translation before engine prune.
- **Risks:** Prompt handling uses first byte of lowercased answer; empty input safely defaults no-op but logic is simplistic.
- **Study notes:** Same command object registered under two parents; check Cobra behavior for shared flags/help text expectations.

### `sources/virtualization-containers/podman/cmd/podman/images/pull.go`
- **Purpose:** Implements `podman pull` and `podman image pull`.
- **Important symbols/config:** `pullOptionsWrapper` separates CLI-only fields; platform/arch/os resolution; policy parsing; retry controls.
- **Dependencies:** auth validation, pull policy parser, decryption config (Buildah), engine `Pull`, `utils.OutputErrors`.
- **Integration role:** Converts CLI semantics to `entities.ImagePullOptions`, then loops over multiple images.
- **Risks:** Global `pullOptions`; `--platform` split is permissive (partial specs possible); multiple pulls aggregate errors late.
- **Study notes:** Optional-bool TLS pattern is important across Podman CLI (`types.OptionalBool`).

### `sources/virtualization-containers/podman/cmd/podman/images/push.go`
- **Purpose:** Implements `podman push` and `podman image push`.
- **Important symbols/config:** `pushOptionsWrapper` with CLI-only signing/encryption/digest fields; compression flags; retry; TLS optional-bool.
- **Dependencies:** auth, signing prep/cleanup, Buildah encryption config, engine `Push`.
- **Integration role:** Rich CLI-to-engine option adapter for transport, signing, encryption, compression, retries.
- **Risks:** Global `pushOptions`; default `All=true` can surprise; hidden flags differ remote/local; side-effect file write (`--digestfile`).
- **Study notes:** `compression-format` implicitly toggles `force-compression` unless explicitly set.

### `sources/virtualization-containers/podman/cmd/podman/images/rm.go`
- **Purpose:** Implements `podman image rm` and `podman rmi`.
- **Important symbols/config:** `imageOpts entities.ImageRemoveOptions`, flags `--all/--ignore/--force/--no-prune`.
- **Dependencies:** engine `Remove` returns report + error slice; `errorhandling.JoinErrors`.
- **Integration role:** Validates argument combinations, prints untagged/deleted results, propagates partial-failure exit code.
- **Risks:** Global mutable `imageOpts`; mixed success/failure semantics require careful script handling.
- **Study notes:** `--force` implies `--ignore` to soften missing-image errors.

### `sources/virtualization-containers/podman/cmd/podman/images/save.go`
- **Purpose:** Implements `podman save` and `podman image save`.
- **Important symbols/config:** `saveOpts entities.ImageSaveOptions`; format validation against `common.ValidSaveFormats`; `--multi-image-archive`.
- **Dependencies:** `setupPipe` workaround, terminal detection, filename validation, engine `Save`.
- **Integration role:** Prepares output target (file/stdout pipe) and invokes save with optional extra tags.
- **Risks:** Global `saveOpts`; pipe cleanup deferred and conditional error propagation complexity; `--compress` restricted to `docker-dir`.
- **Study notes:** Linux named-pipe workaround avoids `/dev/stdout` symlink issues in containers/image.

### `sources/virtualization-containers/podman/cmd/podman/images/scp.go`
- **Purpose:** Implements `podman image scp` for host-to-host image transfer.
- **Important symbols/config:** global `parentFlags`, `quiet`, `format`; collects parent CLI args from `os.Args`.
- **Dependencies:** SSH mode resolution, engine `Scp`, autocomplete helpers.
- **Integration role:** CLI shim building `entities.ImageScpOptions` and forwarding source/destination.
- **Risks:** `parentFlags` is package-global and appended each run (state retention risk); parsing raw `os.Args` is brittle.
- **Study notes:** CIRRUS flag skip indicates test-suite-specific argument noise handling.

### `sources/virtualization-containers/podman/cmd/podman/images/search.go`
- **Purpose:** Implements `podman search` and `podman image search`.
- **Important symbols/config:** `searchOptionsWrapper` (CLI-only format/compat/no-trunc creds); `--list-tags`, `--compatible`.
- **Dependencies:** auth, TLS optional-bool, engine `Search`, `report` templating.
- **Integration role:** Handles registry search and multiple output modes (table/template/json/list-tags aggregation).
- **Risks:** Global mutable options; truncation mutates report descriptions in-place; filters incompatible with `--list-tags` checked twice.
- **Study notes:** `buildListTagsJSON` groups tag rows by image name for JSON mode.

### `sources/virtualization-containers/podman/cmd/podman/images/sign.go`
- **Purpose:** Implements `podman image sign`.
- **Important symbols/config:** `signOptions entities.SignOptions`, required `--sign-by`, optional `--directory`, `--all`.
- **Dependencies:** authfile validation, local directory existence checks, engine `Sign`.
- **Integration role:** ABI-only signing command wrapper.
- **Risks:** `sigStoreDir` variable assigned but otherwise unused locally (only validation side-effect).
- **Study notes:** Command is local-engine scoped via annotation (`registry.ABIMode`).

### `sources/virtualization-containers/podman/cmd/podman/images/tag.go`
- **Purpose:** Implements `podman tag` and `podman image tag`.
- **Important symbols/config:** `tagCommand`, `imageTagCommand`, `tag()` delegates with `entities.ImageTagOptions{}`.
- **Dependencies:** engine `Tag`.
- **Integration role:** Minimal CLI aliasing for retag operation.
- **Risks:** No pre-validation beyond arg count; all semantics delegated.
- **Study notes:** Supports multiple target names in one call.

### `sources/virtualization-containers/podman/cmd/podman/images/tree.go`
- **Purpose:** Implements `podman image tree`.
- **Important symbols/config:** `treeOpts.WhatRequires` (`--whatrequires`).
- **Dependencies:** engine `Tree`.
- **Integration role:** Read-only visualization of layer/image dependency tree.
- **Risks:** Output is plain text from engine; format stability depends on backend.
- **Study notes:** Useful for dependency impact analysis before prune/rm.

### `sources/virtualization-containers/podman/cmd/podman/images/trust.go`
- **Purpose:** Defines `podman image trust` parent command.
- **Important symbols/config:** `trustCmd` with ABI-only annotation and `validate.SubCommandExists`.
- **Dependencies:** Cobra, registry, validate.
- **Integration role:** Namespace for trust policy subcommands (`set`, `show`, etc.).
- **Risks:** None in logic; purely structural.
- **Study notes:** Trust workflow lives in child files.

### `sources/virtualization-containers/podman/cmd/podman/images/trust_set.go`
- **Purpose:** Implements `podman image trust set`.
- **Important symbols/config:** `setOptions entities.SetTrustOptions`; `--type`, `--pubkeysfile`, `--signature-policy`; `isValidImageURI`.
- **Dependencies:** URL parsing, regex validation, engine `SetTrust`.
- **Integration role:** Validates target/choice then persists trust policy changes.
- **Risks:** Regex-based URI validation may reject valid edge cases or allow unintended forms; error message list omits `insecureAcceptAnything` though accepted internally.
- **Study notes:** Trust type list includes `sigstoreSigned` and `signedBy` paths for key-backed policies.

### `sources/virtualization-containers/podman/cmd/podman/images/trust_show.go`
- **Purpose:** Implements `podman image trust show`.
- **Important symbols/config:** `showTrustOptions` (`--json`, `--raw`, `--signature-policy`, hidden `--registrypath`, `--noheading`).
- **Dependencies:** engine `ShowTrust`, report formatter, package JSON helper.
- **Integration role:** Renders policy in raw, JSON, or tabular formats.
- **Risks:** Header map built from `imageReporter{}` while rendering trust policies (works via explicit map but confusing coupling).
- **Study notes:** `--raw` bypasses structured parsing and prints policy bytes directly.

### `sources/virtualization-containers/podman/cmd/podman/images/unmount.go`
- **Purpose:** Implements `podman image unmount` (`umount` alias).
- **Important symbols/config:** `unmountOpts` (`--all`, `--force`), ABI mode annotation.
- **Dependencies:** engine `Unmount`, aggregated `utils.OutputErrors`.
- **Integration role:** Validates argument modes, prints successfully unmounted IDs, aggregates per-image errors.
- **Risks:** Mixed partial failures require checking returned aggregate error.
- **Study notes:** Counter semantics explained in long help; force can drop full mount count.

### `sources/virtualization-containers/podman/cmd/podman/images/untag.go`
- **Purpose:** Implements `podman untag` and `podman image untag`.
- **Important symbols/config:** `untagCmd`, `imageUntagCmd`, delegation to engine `Untag`.
- **Dependencies:** engine `Untag`, common image autocomplete.
- **Integration role:** Removes one or more names from image without deletion.
- **Risks:** No local validation of tag semantics.
- **Study notes:** First arg is source image, remaining args are names to remove.

### `sources/virtualization-containers/podman/cmd/podman/images/utils_linux.go`
- **Purpose:** Linux-specific stdout pipe workaround for `save`.
- **Important symbols/config:** `setupPipe()` creates temp dir + FIFO, goroutine copies FIFO to `os.Stdout`.
- **Dependencies:** `unix.Mkfifo`, `io.Copy`, `logrus` for cleanup errors.
- **Integration role:** Avoids `/dev/stdout` symlink/eval issues in underlying image library.
- **Risks:** Goroutine/channel lifecycle complexity; potential blocking if writer side never opens/writes.
- **Study notes:** Cleanup callback returns error channel so caller can synchronize write completion.

### `sources/virtualization-containers/podman/cmd/podman/images/utils_unsupported.go`
- **Purpose:** Non-Linux fallback for `setupPipe`.
- **Important symbols/config:** returns `"/dev/stdout", nil, nil`.
- **Dependencies:** none beyond build tags.
- **Integration role:** Simplifies save output path where Linux FIFO workaround is not compiled.
- **Risks:** Assumes `/dev/stdout` behavior is acceptable on non-Linux targets.
- **Study notes:** Selected by `//go:build !linux`.

### `sources/virtualization-containers/podman/cmd/podman/images/version.go`
- **Purpose:** Implements `podman buildx version`.
- **Important symbols/config:** `versionCmd` under `buildxCmd`; prints `define.Package` and `define.Version`.
- **Dependencies:** Buildah `define` package.
- **Integration role:** Docker buildx compatibility endpoint for version queries.
- **Risks:** Reports Buildah package/version, which may not match user expectation of standalone buildx branding.
- **Study notes:** No args, plain text output for scripting.


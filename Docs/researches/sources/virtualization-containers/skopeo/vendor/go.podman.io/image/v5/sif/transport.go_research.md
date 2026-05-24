# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/sif/transport.go

Source group: `group-037527-1cd45b323cc1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/sif/load.go`

- **Purpose:** Converts a SIF image’s primary system partition into a tar rootfs, and derives container startup command/script from SIF `%environment` / `%runscript`.
- **Important symbols/config:**
  - `injectedScriptTargetPath = "/podman/runscript"`: where synthesized runscript is placed in extracted rootfs.
  - `parseDefFile`: section-state parser for `%environment` and `%runscript`.
  - `processDefFile`: decides runtime command (`bash` fallback vs injected script).
  - `createTarFromSIFInputs`: runs `unsquashfs` + `tar` under `fakeroot`.
  - `convertSIFToElements`: main pipeline returning `(tarPath, []string{command})`.
- **Dependencies:** `github.com/sylabs/sif/v2/pkg/sif`, `logrus`, external tools `unsquashfs`, `tar`, `fakeroot`, filesystem temp paths.
- **Integration role:** Backend conversion helper used by SIF image source construction to produce OCI-compatible layer input and default `Cmd`.
- **Risks/limitations:**
  - Heavy disk usage: keeps multiple compressed/uncompressed copies at once (explicitly noted in comments).
  - Cancellation gaps: `io.CopyN` and some long operations are not `ctx`-cancellable.
  - External runtime dependency failures (`unsquashfs`/`fakeroot`) surface late.
  - `GetDescriptor(sif.DataDeffile)` errors are effectively ignored unless parse succeeds; non-“not found” failures may be masked.
  - Command string for shell script is unquoted path interpolation; unusual temp paths with spaces could break shell execution.
- **Study notes:** This file is the core “SIF -> rootfs tar + startup command” bridge; trace `convertSIFToElements` first, then inspect helper parsing/injection logic.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/sif/src.go`

- **Purpose:** Implements read-only `ImageSource` for `sif:` transport by materializing a synthetic OCI manifest/config + one layer tar generated from SIF.
- **Important symbols/config:**
  - `sifImageSource` struct caches `layerDigest`, `layerSize`, `layerFile`, `config`, `manifest`.
  - `newImageSource`: loads SIF, creates temp workdir, calls `convertSIFToElements`, computes blob digest/size, builds OCI config+manifest.
  - `getBlobInfo`: computes canonical digest by reading the generated layer tar.
  - `GetBlob`: serves either config JSON or layer file by digest.
  - `GetManifest`: returns only single-image manifest; rejects manifest-list requests.
- **Dependencies:** OpenContainers digest/spec packages, Podman internal image-source helpers (`impl`, `stubs`, `private`, `tmpdir`), Sylabs SIF library.
- **Integration role:** Adapts converted SIF contents into containers/image interfaces, enabling copy/pull-style workflows from `sif:` as a source.
- **Risks/limitations:**
  - Conversion is eager in `newImageSource` (high startup latency and temp disk pressure).
  - Digesting re-reads full tar after writing (extra I/O).
  - `HasThreadSafeGetBlob: true` depends on stable temp files; concurrent `Close` vs `GetBlob` can still race at caller level.
  - History metadata hardcodes a `CMD ["bash"]` line even when `%runscript` produced a different command path.
  - No signature support, no manifest lists, no random-access blob API (`NoGetBlobAt`).
- **Study notes:** Focus on lifecycle: `newImageSource` precomputes everything, then runtime methods are thin lookups/opens.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/sif/transport.go`

- **Purpose:** Registers and defines `sif:` transport/reference behavior within containers/image transport framework.
- **Important symbols/config:**
  - `Transport` / `sifTransport`: name, parse, policy-scope validation.
  - `sifReference{file,resolvedFile}`: preserves user-intent path plus canonical resolved path.
  - `PolicyConfigurationIdentity` and `PolicyConfigurationNamespaces`: policy lookup hierarchy from resolved absolute path upward.
  - `NewImageSource` delegates to `newImageSource`; destination/delete are explicitly unsupported.
- **Dependencies:** `transports`, `types`, `internal/image`, `directory/explicitfilepath`, Docker reference interface.
- **Integration role:** Entry-point wiring so `sif:/path/to/file.sif` can be parsed and used as a read-only image source under standard copy/image APIs.
- **Risks/limitations:**
  - Read-only transport only; cannot push/write/delete via `sif:`.
  - Filesystem TOCTOU/symlink race concerns are acknowledged; resolution is best-effort, not hostile-FS safe.
  - Policy scopes require absolute canonical paths and reject `/`; misconfigured scopes fail validation.
- **Study notes:** This file is mostly transport contract glue; behavior-critical logic is in `src.go` and `load.go`.


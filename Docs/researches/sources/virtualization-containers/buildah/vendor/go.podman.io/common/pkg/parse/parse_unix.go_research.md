# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/parse/parse_unix.go

Source group: `group-027924-60235179b510`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/parse/parse.go`
- **Purpose**: Core parsing/validation helpers for container CLI input, focused on volume option syntax, device mapping strings, and mount path validity.
- **Important symbols/configuration**:
  - `ValidateVolumeOpts(options []string) ([]string, error)`: validates mount option tokens, enforces mutual exclusivity/count limits, drops Docker macOS-only `cached`/`delegated`, preserves accepted options in `finalOpts`.
  - Option classes with single-occurrence constraints: exec/noexec, dev/nodev, suid/nosuid, rw/ro, label flags (`z`,`Z`,`O`), `U`, propagation flags, bind/rbind, copy/nocopy, `no-dereference`.
  - Special pass-through handling: `upperdir*`, `workdir*`, `idmap*`; `nocreate` accepted for later handling.
  - `Device(device string)`: parses `src[:dest[:mode]]` / `src:mode` forms, default permissions `rwm`, validates mode via `isValidDeviceMode`.
  - `isValidDeviceMode(mode string)`: allows only unique `r`,`w`,`m` chars; rejects empty/duplicates/unknown chars.
  - `ValidateVolumeHostDir`: rejects empty source; if absolute path, requires existence; non-absolute treated as named volume (deferred creation logic).
  - `ValidateVolumeCtrDir`: destination must be non-empty absolute container path.
- **Dependencies**:
  - Stdlib: `errors`, `fmt`, `path`, `filepath`, `strings`.
  - External: `go.podman.io/storage/pkg/fileutils` for existence checks.
- **Integration role**: front-line sanitization before mount/device specs flow into lower-level runtime/storage logic; prevents ambiguous/conflicting options from propagating.
- **Risks/edge cases**:
  - `strings.Contains(opt, "upperdir")` / `"workdir"` is broad and may match unexpected tokens.
  - Unknown option handling is strict (`invalid option type`), so forward compatibility depends on callers updating this list.
  - Absolute host path must already exist here; behavior differs from named volumes (intentional but easy to mis-assume).
- **Study notes**:
  - Track where `nocreate` and named-volume semantics are consumed later.
  - Compare accepted options with Podman/Buildah CLI docs to detect drift.
  - Confirm how `idmap` option format is validated elsewhere (only prefix-accepted here).

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/parse/parse_unix.go`
- **Purpose**: Unix-specific translation from a device CLI spec into OCI/runc-compatible device entries.
- **Important symbols/configuration**:
  - Build tag: `linux || darwin || freebsd`.
  - `DeviceFromPath(device string) ([]config.Device, error)`:
    - Reuses `Device(...)` parsing from `parse.go`.
    - Rootless restriction: disallows device renaming (`src != dst`) via `unshare.IsRootless()`.
    - If `src` is file: `devices.DeviceFromPath(src, permissions)`, then rewrites resulting `Path` to `dst`.
    - If `src` is directory: enumerates with `devices.GetDevices(src)`, maps each basename into `dst`, sets each permission set.
- **Dependencies**:
  - Stdlib: `fmt`, `os`, `filepath`.
  - External: `github.com/opencontainers/cgroups/devices/config`, `github.com/opencontainers/runc/libcontainer/devices`, `go.podman.io/storage/pkg/unshare`.
- **Integration role**: bridges high-level `--device` user input to low-level runtime device allowlist structures consumed by OCI/cgroup stack.
- **Risks/edge cases**:
  - Directory source imports all detected devices under that directory; broad exposure risk if source path is too permissive.
  - Rootless mode behavior differs from rootful (rename disallowed), which can surprise callers expecting uniform semantics.
  - Path rewriting (`dst` + basename) assumes destination directory semantics; malformed `dst` handling depends on upstream validation.
- **Study notes**:
  - Verify caller flow ensures `dst` is valid/absolute before runtime application.
  - Check how resulting `config.Device` entries are merged with cgroup device rules in the container creation path.



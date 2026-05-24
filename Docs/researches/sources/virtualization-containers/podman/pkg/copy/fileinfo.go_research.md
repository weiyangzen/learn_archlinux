# Research: sources/virtualization-containers/podman/pkg/copy/fileinfo.go

Source group: `group-034697-86e280613e28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/podman/pkg/copy/fileinfo.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/pkg/copy/fileinfo.go)

- Purpose: utility layer for `podman cp`-style path stat metadata exchange and local path normalization. Handles Docker-compatible header encoding/decoding and host-path stat resolution.
- Important symbols/configuration:
  - `XDockerContainerPathStatHeader`: HTTP header key (`X-Docker-Container-Path-Stat`) for base64 JSON file stat payload.
  - `ErrENOENT`: custom sentinel error preserving user-facing “no such file or directory”.
  - `FileInfo`: type alias to `define.FileInfo` from libpod.
  - `EncodeFileInfo(*FileInfo)`: JSON marshal then `base64.URLEncoding`.
  - `ExtractFileInfoFromHeader(*http.Header)`: reverse operation; missing header returns `nil, nil`.
  - `ResolveHostPath(path)`: `filepath.Abs` + `PreserveBasePath` + `os.Stat`; maps `os.IsNotExist` to `ErrENOENT`.
  - `PreserveBasePath(original, resolved)`: preserves trailing `/` and `/.` semantics lost by path cleaning.
  - `hasTrailingPathSeparator(path)`: separator check via `os.IsPathSeparator`.
- Dependencies:
  - Stdlib: `encoding/base64`, `encoding/json`, `net/http`, `os`, `filepath`, `strings`, `fmt`, `errors`.
  - Internal: `go.podman.io/podman/v6/libpod/define` (`FileInfo` schema contract).
- Integration role:
  - Bridges copy/stat behavior between Podman internals and Docker-compatible API clients.
  - Ensures path intent (`./`, trailing separator) survives normalization, which affects copy behavior and target interpretation.
- Risks:
  - `ExtractFileInfoFromHeader` propagates decode errors directly; callers must wrap for user clarity.
  - `ErrENOENT` is message-compatible but not `os.ErrNotExist`; equality checks must use this sentinel explicitly.
  - Path semantics are platform-sensitive; `FromSlash` and separator handling are critical for Windows correctness.
- Study notes:
  - Confirm where `ErrENOENT` is matched downstream.
  - Cross-check `define.FileInfo` fields to ensure wire compatibility with Docker clients.
  - Validate edge cases: root paths, `./`, trailing slash preservation, Windows drive-letter inputs.

### [sources/virtualization-containers/podman/pkg/copy/parse.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/pkg/copy/parse.go)

- Purpose: parses `podman cp` operands in `[nameOrID:]path` form into `(container, path)` pairs for source and destination.
- Important symbols/configuration:
  - `ParseSourceAndDestination(source, destination)`: parses both sides and validates non-empty paths; returns `(srcCtr, srcPath, dstCtr, dstPath, err)`.
  - `parseUserInput(input)`: parsing heuristic:
    - Empty input => empty container/path.
    - Leading `.` or `/` => definitely host path.
    - `filepath.IsAbs(input)` => definitely host path (important on Windows where `C:\...` includes `:`).
    - Otherwise split once on first `:` via `strings.Cut`.
- Dependencies:
  - Stdlib: `fmt`, `filepath`, `strings`.
- Integration role:
  - Front-door argument normalization for copy flows; establishes whether each endpoint is container or host before deeper validation/execution.
- Risks:
  - This file does not enforce “exactly one container must be specified” despite comment; that invariant is expected to be checked later.
  - Relative paths containing `:` (not starting with `.` or `/`) may be interpreted as container syntax by design.
  - Empty segment after colon (e.g. `ctr:`) yields empty path and is rejected only at outer validation.
- Study notes:
  - Trace callers to find where one-container-only rule is enforced.
  - Add/verify tests for Windows absolute paths, `./a:b`, `/a:b`, and `name:/abs/path` parsing behavior.


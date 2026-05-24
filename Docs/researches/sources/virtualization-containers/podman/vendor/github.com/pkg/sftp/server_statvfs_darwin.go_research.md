# Research: sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/server_statvfs_darwin.go

Source group: `group-035445-78b12e90d083`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/.gitignore`
- Purpose: Excludes editor swap files, generated test/profiling artifacts, built standalone server binary, and example SSH keys.
- Key config: `server_standalone/server_standalone`, `examples/*/id_rsa*`, `memprofile.out/.svg`.
- Integration role: Keeps vendor tree clean when running package-local tooling.
- Risks/study notes: Example key patterns imply local test keys are expected and should never be committed.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/CONTRIBUTORS`
- Purpose: Maintainer/contributor attribution list.
- Integration role: Metadata only; no runtime impact.
- Risks/study notes: Useful for provenance/audit in vendored dependency updates.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/LICENSE`
- Purpose: 2-clause BSD-style license text for `github.com/pkg/sftp`.
- Integration role: Governs redistribution in Podman vendor bundle.
- Risks/study notes: Retention of copyright + disclaimer text is required in source/binary distributions.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/Makefile`
- Purpose: Defines integration, race, and benchmark targets.
- Key config: `COUNT`, `BENCHMARK_PATTERN`, allocator/testserver/integration flag combinations.
- Integration role: Exercising package behavior and memory profiling (`pprof` SVG).
- Risks/study notes: Bench/profile outputs match `.gitignore`; race runs are expensive but valuable for channel-heavy code.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/README.md`
- Purpose: High-level package overview (client + server), usage pointer, contribution policy.
- Key symbols/config: Mirrors `os` API style; references `fs.Walker`.
- Integration role: Primary user-facing entrypoint for API expectations.
- Risks/study notes: Notes known client-method duplication debt in roadmap.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/SECURITY.md`
- Purpose: Vulnerability reporting policy.
- Key config: Security issues should be reported via GitHub private advisory flow.
- Integration role: Process documentation only.
- Risks/study notes: States support focus on latest release.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/allocator.go`
- Purpose: Reuses large packet buffers to reduce allocations.
- Key symbols/config: `allocator{available, used}`, keyed by request order ID; page size `maxMsgLength`.
- Dependencies/integration: Used by `conn.recvPacket`, server/request packet managers.
- Risks/study notes: Correct `ReleasePages` calls are critical; missing release can retain large buffers and grow memory.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/attrs.go`
- Purpose: SFTP attribute model and conversions to/from `os.FileInfo`.
- Key symbols/config: `FileStat`, attr flags (`sshFileXferAttr*`), `fileStatFromInfo`.
- Dependencies/integration: Used across packet marshal/unmarshal and stat/setstat paths.
- Risks/study notes: Time fields are `uint32` epoch seconds (year-2106 boundary behavior).

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/attrs_stubs.go`
- Purpose: OS stub for `plan9/windows/android` UID/GID extraction.
- Key symbols/config: `fileStatFromInfoOs` no-op TODO.
- Integration role: Build-target compatibility fallback.
- Risks/study notes: UID/GID flags won’t be auto-populated on these targets unless provided via `FileInfoUidGid`.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/attrs_unix.go`
- Purpose: Unix implementation to extract UID/GID from `syscall.Stat_t`.
- Key symbols/config: sets `sshFileXferAttrUIDGID`.
- Integration role: Enables richer stat responses on Unix-like systems.
- Risks/study notes: Depends on `fi.Sys()` concrete type correctness.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/client.go`
- Purpose: Core SFTP client implementation (session setup, file ops, concurrency pipelines).
- Key symbols/config: `ClientOption`s (`MaxPacket*`, `UseConcurrentReads/Writes`, `UseFstat`), `Client`, `File`, `normaliseError`.
- Dependencies/integration: Uses `x/crypto/ssh`, protocol packet types, `conn` multiplexing, extension handling (`fsync`, `statvfs`, `posix-rename`).
- Risks/study notes: Concurrent writes can leave sparse/holey files on partial failure; goroutine/channel orchestration is complex and correctness-sensitive.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/conn.go`
- Purpose: Packet transport/multiplexing layer for client/server connections.
- Key symbols/config: `conn`, `clientConn.inflight`, `sendPacket`, `recv`, `broadcastErr`.
- Dependencies/integration: Backbone for request-response correlation by packet ID.
- Risks/study notes: `sid` mismatches trigger global failure; shutdown/error propagation semantics are central to stability.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/debug.go`
- Purpose: Debug logger implementation under `debug` build tag.
- Key symbols/config: `debug()` -> `log.Printf`.
- Integration role: Enables verbose internal tracing without runtime overhead in release builds.
- Risks/study notes: Build-tag controlled observability.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/errno_plan9.go`
- Purpose: Plan9-specific error wrapping/translation to SFTP status codes.
- Key symbols/config: `translateErrno(syscall.ErrorString)`, `EBADF`.
- Integration role: Feeds `statusFromError` mapping path.
- Risks/study notes: Limited mapping set defaults many errors to generic failure.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/errno_posix.go`
- Purpose: Non-Plan9 errno mapping to SFTP status codes.
- Key symbols/config: maps `ENOENT`, `EACCES`, `EPERM`; `EBADF` constant.
- Integration role: Primary server-side status translation on Unix/Windows builds.
- Risks/study notes: Unmapped errno collapses to generic failure (`sshFxFailure`).

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/fuzz.go`
- Purpose: Go-fuzz entrypoint for parser/session robustness.
- Key symbols/config: `Fuzz(data []byte)` creates `NewClientPipe` over fuzz bytes.
- Integration role: Optional fuzz-only build (`gofuzz` tag).
- Risks/study notes: Targets packet parsing/handshake safety, not semantic correctness.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/ls_formatting.go`
- Purpose: Generates `longname` field (`ls -l` style) for directory entries.
- Key symbols/config: `runLs`, `NameLookupFileLister`, OS user/group lookup fallback.
- Dependencies/integration: Used in server/request listing responses (`SSH_FXP_NAME`).
- Risks/study notes: Formatting/time-window heuristics are approximate; identity lookups may fail and fall back to numeric IDs.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/ls_plan9.go`
- Purpose: Plan9 link/UID/GID extraction for `runLs`.
- Key symbols/config: `lsLinksUIDGID` using `*syscall.Dir`.
- Integration role: Platform adapter.
- Risks/study notes: Defaults links to `1`; limited metadata fidelity.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/ls_stub.go`
- Purpose: Windows/Android stub for link/UID/GID fields.
- Key symbols/config: returns `(1,"0","0")`.
- Integration role: Keeps cross-platform `runLs` compiling.
- Risks/study notes: Metadata is placeholder-like on these targets.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/ls_unix.go`
- Purpose: Unix link/UID/GID extraction for `runLs`.
- Key symbols/config: reads `*syscall.Stat_t` (`Nlink`, `Uid`, `Gid`).
- Integration role: Better POSIX-like listing output.
- Risks/study notes: Falls back to defaults if `Sys()` isn’t `Stat_t`.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/match.go`
- Purpose: Client-side glob/match helpers and path alias wrappers.
- Key symbols/config: `Client.Glob`, `Match`, `Split`, `Join`, `hasMeta`.
- Dependencies/integration: Uses remote `Stat`, `ReadDir`, `Lstat` to emulate glob semantics.
- Risks/study notes: Directory results are not explicitly sorted; behavior may differ from local `filepath.Glob` expectations.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/packet-manager.go`
- Purpose: Preserves response order while allowing parallel request processing.
- Key symbols/config: `packetManager`, `orderID`, incoming/outgoing ordered queues, `workerChan`.
- Dependencies/integration: Used by both `Server` and `RequestServer`; optional allocator page release hooks.
- Risks/study notes: `sendPacket` return is ignored in ordering loop; ordering invariants are critical for protocol compliance.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/packet-typing.go`
- Purpose: Packet interface taxonomy and raw packet-type dispatch (`makePacket`).
- Key symbols/config: `requestPacket`, `responsePacket`, `hasPath`, `hasHandle`, `notReadOnly`.
- Integration role: Central dynamic typing bridge from wire type to concrete packet struct.
- Risks/study notes: Missing/unknown type handling returns errors; interface markers influence read-only enforcement logic.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/packet.go`
- Purpose: Wire-format encode/decode primitives and concrete packet structs.
- Key symbols/config: `maxMsgLength=256KiB`, marshal/unmarshal helpers, packet structs for core + OpenSSH extensions.
- Dependencies/integration: Core protocol engine used by client, server, request server, allocator paths.
- Risks/study notes: Defensive short/long packet checks exist; multiple manual marshal paths optimize allocations but increase maintenance complexity.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/pool.go`
- Purpose: Lightweight pools for byte buffers and result channels.
- Key symbols/config: `bufPool`, `resChanPool`, capacity bounds for reuse.
- Integration role: Reduces allocation churn in concurrent read/write paths.
- Risks/study notes: Over-capacity buffers are intentionally dropped to avoid memory retention.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/release.go`
- Purpose: No-op debug function for non-debug builds.
- Integration role: Complements `debug.go` build-tag split.
- Risks/study notes: Removes debug logging overhead in normal builds.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/request-attrs.go`
- Purpose: Convenience decoding of request open flags and setstat attribute flags.
- Key symbols/config: `FileOpenFlags`, `FileAttrFlags`, `Request.Pflags/AttrFlags/Attributes`.
- Integration role: Helper layer for request-handler implementations.
- Risks/study notes: `Attributes()` ignores unmarshal errors (`fs,_,_`), so handlers should validate assumptions.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/request-errors.go`
- Purpose: Exposes SFTP status codes as Go `error` values (`fxerr`).
- Key symbols/config: `ErrSSHFx*` constants + deprecated aliases.
- Integration role: Allows handlers to explicitly control status codes returned to clients.
- Risks/study notes: Default `Error()` string for unknown codes is generic `"failure"`.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/request-example.go`
- Purpose: In-memory example backend implementing request-handler interfaces.
- Key symbols/config: `InMemHandler`, `root`, `memFile`, symlink resolution limits, POSIX-like rename/remove semantics.
- Dependencies/integration: Reference implementation and test utility for RequestServer API.
- Risks/study notes: Flat map FS model is intentionally simplified; includes timing delay in `WriteAt` and mocked error injection for tests.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/request-interfaces.go`
- Purpose: Defines request-based server extension interfaces.
- Key symbols/config: `FileReader/FileWriter/FileCmder/FileLister` plus optional `Lstat`, `RealPath`, `Readlink`, `StatVFS`, `TransferError`.
- Integration role: Contract layer for custom backend implementations.
- Risks/study notes: Interface selection affects protocol behavior (e.g., specialized `Readlink`/`RealPath` overrides).

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/request-plan9.go`
- Purpose: Plan9 test/system stubs for request API.
- Key symbols/config: `fakeFileInfoSys`, `testOsSys`.
- Integration role: Cross-platform test compatibility.
- Risks/study notes: Minimal validation on this target.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/request-readme.md`
- Purpose: Documentation for request-based API model.
- Key symbols/config: Describes request fields (`Method/Filepath/Flags/Attrs/Target`) and handler responsibilities.
- Integration role: Developer guide for custom backends.
- Risks/study notes: Some signatures/descriptions are legacy/outdated versus current interfaces (`ReaderAt/WriterAt/ListerAt`).

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/request-server.go`
- Purpose: Request-oriented SFTP server orchestrator over protocol packets.
- Key symbols/config: `RequestServer`, options (`WithRSAllocator`, `WithStartDirectory`, `WithRSMaxTxPacket`), `openRequests` handle map.
- Dependencies/integration: Uses `packetManager`, `Request.call`, handlers, path normalization.
- Risks/study notes: Handle lifecycle and cleanup on disconnect are critical; per-packet worker concurrency plus ordering logic is complex.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/request-unix.go`
- Purpose: Unix/Non-Windows test helper values for request API.
- Key symbols/config: fake `Stat_t` UID/GID `65534`.
- Integration role: Used in tests validating sys metadata conversions.
- Risks/study notes: Assumes specific expected UID/GID constants.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/request.go`
- Purpose: Core request object/state machine and handler dispatch for RequestServer.
- Key symbols/config: `Request`, embedded `state`, `requestFromPacket`, `call`, `open/opendir`, file operation wrappers.
- Dependencies/integration: Bridges packet layer to handler interfaces; manages per-handle context/lifecycle.
- Risks/study notes: Correct state transitions (`Get/Put/Open/List/...`) are essential; unexpected packet/method combinations return status errors.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/request_windows.go`
- Purpose: Windows test/system stubs for request API.
- Key symbols/config: fake `Win32FileAttributeData`.
- Integration role: Cross-platform test compatibility.
- Risks/study notes: `testOsSys` is a no-op on Windows.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/server.go`
- Purpose: Full filesystem-backed SFTP server implementation.
- Key symbols/config: `Server`, options (`ReadOnly`, `WithAllocator`, `WithServerWorkingDirectory`, `WithMaxTxPacket`, `WindowsRootEnumeratesDrives`), worker count `SftpServerWorkerCount=8`.
- Dependencies/integration: Uses packet parsing/dispatch, packet manager ordering, OS filesystem calls, extension support.
- Risks/study notes: Read-only enforcement depends on packet read/write classification; open handle cleanup and error mapping are high-impact correctness areas.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/server_plan9.go`
- Purpose: Plan9 path translation to local filesystem semantics.
- Key symbols/config: `toLocalPath` handling prefixed absolute encodings.
- Integration role: OS adapter for server file operations.
- Risks/study notes: Path canonicalization edge cases are platform-specific.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/server_posix.go`
- Purpose: Non-Windows filesystem adapters (`openfile`, `lstat`, `stat`).
- Integration role: Thin abstraction over `os` package for server core.
- Risks/study notes: Minimal logic; behavior mainly delegated to OS/syscalls.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/server_statvfs_darwin.go`
- Purpose: Darwin conversion from `syscall.Statfs_t` to protocol `StatVFS`.
- Key symbols/config: field mapping including `Fsid`, fixed `Namemax=1024`.
- Integration role: Backend for `statvfs@openssh.com` extension on macOS.
- Risks/study notes: Comments indicate uncertainty in some mappings (`Favail`, FSID interpretation).

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/server_statvfs_impl.go`
- Purpose: Shared `statvfs` responder for Darwin/Linux builds.
- Key symbols/config: `getStatVFSForPath` via `syscall.Statfs`.
- Integration role: Hooks extended packet handling into OS statfs call.
- Risks/study notes: Only built on Darwin/Linux; others use stubs.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/server_statvfs_linux.go`
- Purpose: Linux-specific `Statfs_t` to `StatVFS` mapping.
- Key symbols/config: uses `Frsize`, `Namelen`, `Flags`.
- Integration role: Linux implementation details for `statvfs` extension.
- Risks/study notes: `Favail` currently mirrors `Ffree` (approximation).

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/server_statvfs_plan9.go`
- Purpose: Plan9 `statvfs` unsupported behavior.
- Key symbols/config: returns `syscall.EPLAN9`.
- Integration role: Explicit negative capability for extension.
- Risks/study notes: Clients must handle unsupported status gracefully.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/server_statvfs_stubs.go`
- Purpose: Non-darwin/linux/plan9 `statvfs` stubs.
- Key symbols/config: returns `ENOTSUP`.
- Integration role: Cross-platform compile support with explicit unsupported result.
- Risks/study notes: Extension advertised behavior should stay consistent with this capability.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/server_unix.go`
- Purpose: Non-Windows/Plan9 path handling.
- Key symbols/config: joins relative paths with configured `workDir`.
- Integration role: Default path adapter for Unix servers.
- Risks/study notes: No extra sanitization beyond path-join behavior.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/server_windows.go`
- Purpose: Windows-specific path translation and optional virtual root drive listing.
- Key symbols/config: `toLocalPath`, `winRoot`, `bitsToDrives`, `GetLogicalDrives`, root sentinel `\\.\`.
- Dependencies/integration: Enables POSIX-like client paths to map to Windows drives; supports `WindowsRootEnumeratesDrives`.
- Risks/study notes: Complex path conversion rules are easy to regress; virtual root is read-only-like and special-cased in `stat/lstat/openfile`.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/sftp.go`
- Purpose: Protocol constants, error/status types, extension registry.
- Key symbols/config: packet IDs (`sshFxp*`), status codes (`sshFx*`), open flags (`sshFxf*`), `StatusError`, `SetSFTPExtensions`.
- Integration role: Canonical shared definitions used across all modules.
- Risks/study notes: Extension customization is global mutable state (`sftpExtensions`), which can affect server behavior process-wide.

## `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/stat.go`
- Purpose: Mode conversion utilities between SFTP bitmasks and Go `os.FileMode`.
- Key symbols/config: `toFileMode`, `fromFileMode`, `isRegular`, sticky/setuid/setgid constants.
- Dependencies/integration: Used in stat/setstat marshalling and file-type checks for concurrency choices.
- Risks/study notes: Legacy exported `S_IFMT` retained for compatibility; should generally be avoided in new code.


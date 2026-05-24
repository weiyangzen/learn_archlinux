# Research: sources/virtualization-containers/moby/daemon/builder/remotecontext/mimetype_test.go

Source group: `group-032392-07f7dcc79ee2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/builder/remotecontext/archive.go`
- **Purpose:** Builds a `builder.Source` from a tar stream by extracting into a temp directory and precomputing per-file tarsums.
- **Key symbols/config:** `archiveContext{root,sums}`, `FromArchive`, `Hash`, `Remove`, `normalize`, `convertPathError`.
- **Dependencies:** `compression.DecompressStream`, `tarsum.NewTarSum`, `chrootarchive.Untar`, `symlink.FollowSymlinkInScope`.
- **Integration role:** Core path for archive-based build contexts (local stream, URL tarball, git tar pipeline).
- **Risks:** `Hash` falls back to returning input `path` when sum missing (legacy behavior); `sums` are snapshot-at-extract and not updated after removals.
- **Study notes:** Security boundary is `normalize` + scoped symlink resolution; cleanup is caller-owned except error-path defer.

### `sources/virtualization-containers/moby/daemon/builder/remotecontext/detect.go`
- **Purpose:** Detects context source type (archive/git/url) and resolves/parses Dockerfile from it.
- **Key symbols/config:** `Detect`, `ClientSessionRemote`, `newArchiveRemote`, `newGitRemote`, `newURLRemote`, `withDockerfileFromContext`, `removeDockerfile`, `FullPath`.
- **Dependencies:** `buildbackend.BuildConfig`, Dockerfile parser, `ignorefile` + `patternmatcher`, `errdefs`, scoped symlink resolution.
- **Integration role:** Main entrypoint used before classic builder execution; normalizes input source behavior across transport types.
- **Risks:** Dockerfile removal depends on `.dockerignore` matches (intentional but subtle); platform-specific error text in `FullPath` can affect tests/UX; closes context on several failure paths.
- **Study notes:** Includes backward-compat error strings and lowercase Dockerfile fallback (`Dockerfile` -> `dockerfile`) for default name only.

### `sources/virtualization-containers/moby/daemon/builder/remotecontext/detect_test.go`
- **Purpose:** Verifies `.dockerignore`-driven Dockerfile/.dockerignore removal behavior.
- **Key symbols/config:** `TestProcessShouldRemoveDockerfileDockerignore`, `TestProcessNoDockerignore`, `TestProcessShouldLeaveAllFiles`, `stubRemote`.
- **Dependencies:** filesystem temp dirs/files, `builder.DefaultDockerfileName`.
- **Integration role:** Locks behavior of `removeDockerfile` policy for context sanitization.
- **Risks:** `checkDirectory` uses `log.Fatalf` on count mismatch (process-level exit, harsher than `t.Fatalf`).
- **Study notes:** `stubRemote` only implements minimal `modifiableContext` surface needed by tests.

### `sources/virtualization-containers/moby/daemon/builder/remotecontext/filehash.go`
- **Purpose:** Creates cache-key hashers that combine tar-style metadata and file content hashing.
- **Key symbols/config:** `NewFileHash`, `tarsumHash.Reset`, `sha256`, `tarsum.WriteV1Header`.
- **Dependencies:** `archive.FileInfoHeader`, security xattr import, internal `tarsum`.
- **Integration role:** Used by lazy context hashing path to produce deterministic builder cache keys.
- **Risks:** xattr read failures propagate; symlink readlink failure aborts hashing.
- **Study notes:** Hash state is initialized with normalized tar header before any content bytes, so metadata changes invalidate cache.

### `sources/virtualization-containers/moby/daemon/builder/remotecontext/git.go`
- **Purpose:** Materializes a git URL into a builder context by clone -> tar -> `FromArchive`.
- **Key symbols/config:** `MakeGitContext`, `git.Clone(...WithIsolatedConfig(true))`.
- **Dependencies:** internal `remotecontext/git` clone logic, `archive.Tar`, `FromArchive`, structured logging.
- **Integration role:** Git transport adapter feeding into same archive-based context pipeline as other sources.
- **Risks:** Double I/O (clone then tar then untar) is expensive; cleanup failures are only logged.
- **Study notes:** Clone uses isolated git config to reduce host-config side effects.

### `sources/virtualization-containers/moby/daemon/builder/remotecontext/lazycontext.go`
- **Purpose:** Provides on-demand file hashing for local directory contexts.
- **Key symbols/config:** `NewLazySource`, `lazySource.sums` cache, `Hash`, `prepareHash`.
- **Dependencies:** `normalize`, `NewFileHash`, `pools.Copy`, filesystem `Lstat/Open`.
- **Integration role:** Alternative to eager tar-sum contexts when hashing can be deferred.
- **Risks:** Not concurrency-safe by design; cache becomes stale if files mutate after first hash; missing path returns relative path for compatibility.
- **Study notes:** Uses `Lstat` and includes symlink metadata semantics from `NewFileHash`.

### `sources/virtualization-containers/moby/daemon/builder/remotecontext/mimetype.go`
- **Purpose:** Normalizes MIME detection from byte preamble.
- **Key symbols/config:** `detectContentType`, constants `mimeTypeTextPlain`, `mimeTypeOctetStream`.
- **Dependencies:** `http.DetectContentType`, `mime.ParseMediaType`.
- **Integration role:** Supports remote response inspection when server Content-Type is absent/generic.
- **Risks:** Detection quality depends on small preamble used upstream.
- **Study notes:** `ParseMediaType` strips parameters, returning canonical type string.

### `sources/virtualization-containers/moby/daemon/builder/remotecontext/mimetype_test.go`
- **Purpose:** Basic correctness test for plain-text MIME detection.
- **Key symbols/config:** `TestDetectContentType`.
- **Dependencies:** `gotest.tools/assert`.
- **Integration role:** Guards simplest expected branch used by remote Dockerfile download.
- **Risks:** Minimal coverage (single text case only).
- **Study notes:** Good starter for extending to binary/compressed signatures.

### `sources/virtualization-containers/moby/daemon/builder/remotecontext/remote.go`
- **Purpose:** Downloads remote context, validates HTTP status/errors, inspects and validates acceptable content type.
- **Key symbols/config:** `downloadRemote`, `GetWithStatusError`, `inspectResponse`, `maxPreambleLength=100`, MIME regex `acceptableRemoteMIME`.
- **Dependencies:** `http.Get`, `errdefs`, `lazyregexp`, `ioutils.NewReadCloserWrapper`.
- **Integration role:** URL transport gatekeeper before parser/archive handling in `detect.go`.
- **Risks:** Uses default `http.Get` client (no explicit timeout here); MIME allowlist regex-based and may be brittle; empty-body handling returns error.
- **Study notes:** `inspectResponse` preserves full stream via `io.MultiReader` after peeking preamble, avoiding body corruption.

### `sources/virtualization-containers/moby/daemon/builder/remotecontext/remote_test.go`
- **Purpose:** Tests MIME allowlist, response inspection/body preservation, remote download path, and HTTP status error mapping.
- **Key symbols/config:** `TestSelectAcceptableMIME`, `TestInspect*`, `TestDownloadRemote`, `TestGetWithStatusError`.
- **Dependencies:** `httptest`, `http.FileServer`, shared test constants.
- **Integration role:** Regression net for remote URL behavior and backward-compatible error expectations.
- **Risks:** Does not cover all status mappings (e.g., 401/403/404 branches) or DNS classification path.
- **Study notes:** Validates that preamble probing does not consume bytes irreversibly.

### `sources/virtualization-containers/moby/daemon/builder/remotecontext/tarsum_test.go`
- **Purpose:** Verifies archive context lifecycle, deterministic hash outputs, and directory removal behavior.
- **Key symbols/config:** `TestCloseRootDirectory`, `TestHashFile`, `TestHashSubdir`, `TestRemoveDirectory`, `makeTestArchiveContext`.
- **Dependencies:** `archive.Tar`, `FromArchive`, `reexec.Init`, `skip.If(uid!=0)`.
- **Integration role:** Ensures tar-extraction + tarsum pipeline behavior remains stable.
- **Risks:** Most tests require root and may be skipped in unprivileged CI, reducing signal.
- **Study notes:** Fixed expected digest strings make this a strong compatibility check for hashing semantics.

### `sources/virtualization-containers/moby/daemon/builder/remotecontext/utils_test.go`
- **Purpose:** Test helper to create files with desired contents and permissions.
- **Key symbols/config:** `createTestTempFile`.
- **Dependencies:** `os.WriteFile`, `filepath.Join`.
- **Integration role:** Shared fixture setup across remotecontext tests.
- **Risks:** Helper writes directly and fails hard via `t.Fatalf`; no atomic write concerns needed for tests.
- **Study notes:** Permissions are caller-controlled, useful for mode-sensitive hash tests.


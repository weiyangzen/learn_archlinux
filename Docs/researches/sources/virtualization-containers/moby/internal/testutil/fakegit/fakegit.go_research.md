# Research: sources/virtualization-containers/moby/internal/testutil/fakegit/fakegit.go

Source group: `group-032769-13594dea2aee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/internal/testutil/fakegit/fakegit.go`

**Purpose**
- Provides a test helper (`FakeGit`) that builds a temporary Git repository from in-memory file fixtures, converts it to a bare repo, serves it over HTTP, and returns a cloneable repo URL for integration tests.

**Important symbols / configuration**
- `type FakeGit`: lifecycle holder with:
  - `root`: temp directory containing served bare repo
  - `server`: abstracted HTTP server (`gitServer`)
  - `RepoURL`: URL used by tests (format: `"{server.URL()}/{name}.git"`)
- `func New(c testing.TB, name string, files map[string]string, enforceLocalServer bool) *FakeGit`:
  - Creates fixture files via `fakecontext.New(..., fakecontext.WithFiles(files))`
  - Runs Git command sequence:
    1. `git init`
    2. set `user.name`, `user.email`
    3. `git add "*"`
    4. `git commit -a -m "Initial commit"`
    5. `git clone --bare`
    6. `git update-server-info` (for dumb HTTP serving)
  - Server selection:
    - `enforceLocalServer=false`: `fakestorage.New(c, root)` (may run local or test-daemon-side)
    - `true`: local `httptest.NewServer(http.FileServer(...))`
- `func (g *FakeGit) Close()`: closes server and deletes temp root.

**Dependencies**
- Stdlib: `net/http`, `net/http/httptest`, `os`, `os/exec`, `path/filepath`, `testing`, `fmt`
- Internal test utilities:
  - `fakecontext` for temporary file context
  - `fakestorage` for storage-backed HTTP serving

**Integration role**
- Used by tests that need deterministic Git-URL inputs without external network/Git hosting.
- Bridges test fixture content into a real Git transport surface (HTTP) so higher-level code can exercise actual clone/fetch paths.

**Risks / caveats**
- Global process state mutation via `os.Chdir`; fragile under parallel tests if shared process behavior matters.
- Hard dependency on system `git` executable and command behavior.
- `git add "*"` depends on shell-style pathspec semantics; may not include some edge-case paths as expected.
- `FakeGit.Close()` ignores `server.Close()` error result.
- Cleanup relies on explicit `Close()` call by tests to avoid temp-dir leaks.

**Study notes**
- `git update-server-info` indicates this helper serves “dumb HTTP” Git access rather than smart Git protocol.
- The `gitServer` interface decouples serving backend, enabling the same test fixture to run either fully local (`httptest`) or through `fakestorage` (useful for daemon/remote test topology).


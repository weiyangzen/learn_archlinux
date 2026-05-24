# Research: sources/virtualization-containers/buildah/pkg/sshagent/sshagent_test.go

Source group: `group-027300-22adad91fcfa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/pkg/sshagent/sshagent.go`

**Purpose**
- Implements SSH agent forwarding support for Buildah by creating an `AgentServer` that can either:
- Serve keys loaded from private key files (`agent.NewKeyring`), or
- Proxy an existing host SSH agent socket in read-only mode.

**Important Symbols / Configuration**
- `type AgentServer`: lifecycle wrapper with `Serve()`, `Shutdown()`, `ServePath()`.
- `NewAgentServer(source *Source)`: chooses keyring-backed vs socket-backed mode.
- `Serve(processLabel string)`: creates temp Unix socket (`tmpdir.GetTempDir()`), applies SELinux socket label (`selinux.SetSocketLabel`), accepts connections, serves via `agent.ServeAgent`.
- `Shutdown()`: signals accept loop, closes listener/upstream conn, waits for goroutines, removes temp dir.
- `type readOnlyAgent`: wraps `agent.ExtendedAgent`; blocks mutating ops (`Add`, `Remove`, `RemoveAll`, `Lock`, `Extension`) to protect host agent.
- `type Source` + `NewSource(paths []string)`: parses CLI/user paths into either one socket or multiple parsed private keys; defaults to `SSH_AUTH_SOCK` when no paths provided.

**Dependencies**
- `golang.org/x/crypto/ssh/agent` and `ssh` for agent protocol and key parsing.
- `github.com/opencontainers/selinux/go-selinux` for socket labeling.
- `go.podman.io/buildah/internal/tmpdir` for temp directory policy.
- `logrus` for async error logging.
- Go stdlib: `net`, `os`, `filepath`, `sync`, `runtime`, `time`, `io`.

**Integration Role**
- This package is a boundary adapter between Buildah execution context and SSH auth material.
- Enables build-time SSH access without copying long-term keys into build containers, and restricts forwarded agent mutation when using host socket.

**Risks / Edge Cases**
- `Serve()` spawns per-connection goroutine plus a forced close after 2s; long-running SSH operations may be cut off unexpectedly.
- In `NewSource`, opened key files are never explicitly closed; repeated use could leak FDs.
- Error paths in key reading/parsing return early without cleanup of opened file handle.
- `NewSource` socket path from explicit `paths` is not normalized to absolute path (env path is).
- SELinux thread-locking logic is careful, but failures around label reset can leave unusual runtime thread behavior (intentional per comment).

**Study Notes**
- The forced `time.Sleep(2000ms); c.Close()` is a design compromise called out by TODO; worth tracing upstream callers to confirm expected request duration.
- `readOnlyAgent` pattern is borrowed from BuildKit SSH forwarder; behavior parity likely intentional.
- Source parsing enforces a strict either/or model: one socket OR keys, never mixed.

---

### `sources/virtualization-containers/buildah/pkg/sshagent/sshagent_test.go`

**Purpose**
- Validates basic `AgentServer` lifecycle in keyring-backed mode.

**Important Symbols / Test Flow**
- `testNewKeySource()`: generates ephemeral RSA key and returns `Source{Keys: ...}`.
- `testClient(path)`: dials Unix socket and lists keys from agent client.
- `TestAgentServer`:
- Creates source and server.
- Calls `Serve("")`.
- Asserts one key exists and type is `ssh-rsa`.
- Calls `Shutdown()`.
- Verifies subsequent dial/list fails.

**Dependencies**
- `testing`, `net`, `crypto/rsa`, `crypto/rand`.
- `stretchr/testify/require` for assertions.
- `x/crypto/ssh/agent` for client operations.

**Integration Role**
- Serves as smoke test for creation, serving, key visibility, and teardown behavior.
- Confirms the package exports a usable socket endpoint for consumers.

**Risks / Gaps**
- No coverage for socket-proxy (`newAgentServerSocket`) path or read-only mutation rejections.
- No coverage for `NewSource(paths)` parsing rules (mixed inputs, env fallback, socket detection, parse errors).
- No SELinux-label-specific behavior tests.
- No concurrency/load tests for accept loop and goroutine shutdown interactions.

**Study Notes**
- Test is intentionally minimal and fast (`t.Parallel()`), focused on happy path.
- Key type assertion to `ssh-rsa` may become brittle if key generation defaults change in future crypto/tooling behavior.


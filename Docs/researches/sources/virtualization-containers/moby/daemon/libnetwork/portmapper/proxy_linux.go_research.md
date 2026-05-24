# Research: sources/virtualization-containers/moby/daemon/libnetwork/portmapper/proxy_linux.go

Source group: `group-032594-2e8bfcb92612`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/libnetwork/portmapper/proxy_linux.go`

**Purpose**
- Implements `StartProxy(...)` for Linux: starts `docker-proxy`/userland proxy for a `types.PortBinding`, validates startup handshake, and returns a `stop` closure to terminate it.
- Handles rootless networking edge case by optionally entering a detached netns via `nsenter`.

**Important Symbols / Configuration**
- `StartProxy(pb, proxyPath, listenSock)`:
  - Builds proxy CLI args from `pb` (`proto`, host/container IP+port).
  - Uses `ExtraFiles` pipe (`w`) for startup status handshake (`"0\n"` means success).
  - Optional `listenSock` adds `-use-listen-fd` and passes fd to child.
- `syscall.SysProcAttr{Pdeathsig: SIGTERM}`:
  - Ensures child receives SIGTERM if creating OS thread dies.
- `runtime.LockOSThread()` in goroutine running `cmd.Start()/cmd.Wait()`:
  - Critical workaround for Go issue around `Pdeathsig` + thread reuse.
- Rootless branch:
  - `rootless.DetachedNetNS()` + `exec.LookPath("nsenter")`.
  - Rewrites command to `nsenter -n<ns> -F -- <proxy cmd>`.
- Startup timeout:
  - `select` with `time.After(16 * time.Second)` to fail hung proxy starts.
- Returned `stopFn`:
  - Marks `stopped` (`atomic.Bool`), sends `os.Interrupt`, waits on `cmd.Wait()` result via `wait` channel.

**Dependencies**
- Internal:
  - `github.com/moby/moby/v2/daemon/internal/rootless`
  - `github.com/moby/moby/v2/daemon/libnetwork/types`
- External/system:
  - `os/exec`, `syscall`, `runtime`, `io`, `time`, `sync/atomic`
  - `github.com/containerd/log`
  - `nsenter` binary availability when detached netns is used.

**Integration Role**
- This is the Linux process-management layer for libnetwork port mapping when userland proxying is enabled.
- Bridges daemon port-binding state (`types.PortBinding`) to an external helper process lifecycle.
- Provides higher layers a uniform `stop` function for cleanup.

**Risks / Edge Cases**
- Hard dependency on correct proxy binary path/version (`-use-listen-fd` compatibility check hints PATH/version mismatch risk).
- Startup protocol is string-based and minimal; malformed/partial pipe output can produce generic errors.
- Uses fixed 16s timeout; may fail in slow/stressed environments.
- Requires `nsenter` for some rootless modes; missing binary causes startup failure.
- `stopFn` sends `SIGINT`; behavior depends on child signal handling.
- Log message on unexpected early exit is informational and may mask repeated flapping if not monitored upstream.

**Study Notes**
- The `Pdeathsig` + `LockOSThread` pattern is the key subtlety; understand Go scheduler/thread lifetime interaction (referenced Go issue 27505).
- File-descriptor passing (`ExtraFiles`) is used both for control handshake and optional pre-bound listener handoff.
- Handshake semantics:
  - `"0\n"` => successful startup.
  - Empty/zero response with `listenSock` implies likely old proxy binary.


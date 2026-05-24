# Research: sources/security/libcap/goapps/web/README.md

Source group: `group-026766-907bd69f9185`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/libcap/goapps/web/README.md`
- **Purpose:** Minimal usage guide for building/running a Go sample that demonstrates privileged port binding via Linux capabilities instead of root.
- **Important configuration:** Requires Go `1.16+`; build steps are `go mod tidy` and `go build web.go`.
- **Dependencies surfaced:** Points to `libcap` bug tracker and an external “Fully Capable” walkthrough for deeper explanation.
- **Integration role:** Human-facing entry point for this sample app; defines expected toolchain floor and support boundary.
- **Risks/limitations:** README explicitly says pre-1.16 compilers are unsupported; operational details are delegated to external docs, so local understanding depends on following those links.
- **Study notes:** Treat this file as orientation only; real behavior and privilege transitions are implemented in `web.go`.

## `sources/security/libcap/goapps/web/go.mod`
- **Purpose:** Declares module and dependency pinning for the sample web app.
- **Important configuration:** `module web`, `go 1.16`, and `require kernel.org/pub/linux/libs/security/libcap/cap v1.2.78`.
- **Dependencies:** Hard dependency on the Go `libcap` package for capability inspection/manipulation.
- **Integration role:** Reproducible dependency baseline for compiling capability-aware server logic.
- **Risks/limitations:** Old Go baseline (`1.16`) may diverge from modern toolchains; pinned libcap API version can constrain behavior/fixes until updated.
- **Study notes:** Any capability API behavior should be checked against version `v1.2.78` specifically.

## `sources/security/libcap/goapps/web/web.go`
- **Purpose:** Demonstrates a capability-aware HTTP server that can bind low ports by briefly raising `NET_BIND_SERVICE` effective privilege, then dropping privilege before serving.
- **Important symbols/configuration:**
- `port` flag (`--port`) is mandatory; process exits if missing.
- `skipPriv` flag (`--skip`) bypasses capability-raising path (useful for non-privileged ports or failure demonstrations).
- `ensureNotEUID()` rejects setuid/setgid mismatch and rejects running as root.
- `listen(network,address)` duplicates process capabilities, checks permitted `cap.NET_BIND_SERVICE`, enables it in effective set, applies, then binds.
- `cap.ModeNoPriv.Set()` in `main` drops all privilege after listener creation.
- `Handler.ServeHTTP()` locks OS thread, reads pid/tid and current caps, logs and returns them.
- **Dependencies:** Standard library (`flag`, `net`, `net/http`, `runtime`, `syscall`, etc.) plus `kernel.org/.../libcap/cap`.
- **Integration role:** Concrete executable example of least-privilege sequencing: acquire minimal capability for bind, then run request handling without capability elevation.
- **Risks/limitations:**
- Linux-specific behavior (`syscall.Gettid`, Linux capabilities); portability is limited.
- Capability state is process/thread sensitive; thread locking is used for observation, but capability semantics can be subtle in concurrent runtimes.
- Startup fails without proper file capabilities (`setcap`) for low ports.
- Error paths are fatal, so this is demo-grade operational handling.
- **Study notes:**
- The deferred `orig.SetProc()` in `listen()` restores original caps on function exit; then `ModeNoPriv.Set()` enforces no-priv mode for serving.
- Logging of `caps` in handler is the key runtime proof that serving occurs after privilege drop.


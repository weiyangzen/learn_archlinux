# Research: sources/base-system/systemd/test/integration-tests/TEST-74-AUX-UTILS/TEST-74-AUX-UTILS.units/fake-report-server.py

Source group: `group-009017-a93d1aa9371b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `fake-imds.py`
**Purpose**
- Minimal fake IMDS-like HTTP service for integration tests, serving deterministic metadata-style endpoints.

**Important Symbols / Configuration**
- `sd_notify(state: str) -> bool`: sends readiness status to `NOTIFY_SOCKET` (supports abstract UNIX socket when path starts with `@`).
- `Handler.do_GET()`:
  - `GET /userdata` → returns JSON bytes with `systemd.credentials` containing `{"name":"acredtest","text":"avalue"}`.
  - `GET /hostname` → returns plain text `piff`.
  - other paths → `404`.
- `PORT = 8088`.
- `HTTPServer(('', PORT), Handler)` binds all interfaces on port 8088.

**Dependencies**
- Standard library only: `os`, `socket`, `http.server`.

**Integration Role**
- Acts as a controlled metadata source for TEST-74 flows that consume user-data/hostname and systemd credential injection behavior.
- Uses `sd_notify('READY=1')` so systemd test units can synchronize startup.

**Risks / Limitations**
- No auth/TLS; intentionally insecure test-only service.
- Single-threaded `HTTPServer`; concurrent heavy requests could block.
- Hardcoded port may conflict if reused outside isolated test namespace.

**Study Notes**
- Endpoint payload is tightly coupled to test expectations (`acredtest` / `avalue`, hostname `piff`).
- `Content-Type` is `text/plain` even for JSON body; tests may validate tolerant parsing rather than strict MIME handling.

---

## `fake-report-server.py`
**Purpose**
- Test report receiver endpoint that accepts POSTed JSON metrics, optionally over TLS, and returns a simple success response.

**Important Symbols / Configuration**
- `sd_notify(state: str) -> bool`: same readiness signaling pattern as above.
- CLI args:
  - `--port` (default `8089`)
  - `--cert`, `--key` to enable TLS.
- `Handler.do_POST()`:
  - Reads `Content-Length` bytes.
  - Logs optional `Authorization` header.
  - Parses JSON; returns `400` on invalid JSON.
  - Requires top-level `'metrics'` field; returns `400` if missing.
  - Returns `200` with `{"status":"ok"}` JSON on success.
- TLS path: `ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)` + `load_cert_chain()` + `wrap_socket()`.

**Dependencies**
- Standard library only: `argparse`, `json`, `os`, `socket`, `ssl`, `http.server`.

**Integration Role**
- Provides a deterministic sink for AUX utility/reporting integration tests (including auth-header presence, JSON shape checks, and optional HTTPS transport).
- Systemd-ready signaling enables service dependency ordering in test units.

**Risks / Limitations**
- Validation is intentionally shallow (`'metrics'` existence only); malformed metric contents still pass.
- Logs auth headers/body summaries to stdout (acceptable in tests, sensitive in real deployments).
- Single-threaded server; long requests can block others.

**Study Notes**
- Body log truncation (`<80` full else middle ellipsis) is useful for debugging without very large output.
- TLS is opt-in and requires both cert and key; partial TLS config silently falls back to HTTP.

---

## `proxy-echo.py`
**Purpose**
- Simple stdin→TCP→stdout proxy used to verify echo-path behavior against a local service.

**Important Symbols / Configuration**
- Reads all stdin bytes: `data = sys.stdin.buffer.read()`.
- Connects to `('localhost', 12345)` with 15s connect/read timeouts.
- Sends full payload via `sendall(data)`.
- Receives until either:
  - accumulated bytes length equals input length, or
  - peer closes connection.
- Writes received bytes to stdout, then closes socket.

**Dependencies**
- Standard library only: `socket`, `sys`.

**Integration Role**
- Test helper to exercise an echo server/process in pipeline-friendly form (stdin/stdout), useful in service/socket activation and forwarding tests.

**Risks / Limitations**
- Assumes echoed response length should match request length; protocol variants that transform payloads will appear “short”.
- No explicit error handling; socket errors/timeouts will raise and fail test step directly.
- Fixed destination/port (`localhost:12345`) couples script to test environment wiring.

**Study Notes**
- Behavior is deterministic and binary-safe (`buffer` streams), making it suitable for strict round-trip assertions.


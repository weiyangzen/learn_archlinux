# Research: sources/desktop/qtbase/util/wasm/qtwasmserver/requirements.txt

Source group: `group-017504-6c64776f60a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/util/wasm/qtwasmserver/qtwasmserver.py`

- **Purpose**
  - Local development server for Qt WebAssembly outputs, serving a directory over HTTP and (optionally) HTTPS, with optional cross-origin isolation headers and Brotli compression tuned for `.wasm`/binary payloads.

- **Important symbols / configuration**
  - `generate_mkcert_certificate(addresses)`: invokes `mkcert` to create temp cert/key for `localhost` + bound addresses; returns `(has_certificate, cert_file, cert_key_file)`.
  - `send_cross_origin_isolation_headers(...)`: sets `COOP`, `COEP`, `CORP` headers required for WASM threads/shared memory scenarios.
  - `HttpRequestHandler` / `CompressionHttpRequesthandler`: `HTTP/1.1` handlers, both inject COI headers when enabled.
  - `CompressionHttpRequesthandler.brotli_producer`: streaming Brotli compressor (`quality=2`) with explicit `flush()` workaround for known `brotlicffi` crash.
  - `CompressionMode` + `select_http_handler_class(...)`: `AUTO` disables compression on `127.0.0.1`, enables elsewhere; `ALWAYS`/`NEVER` override.
  - `serve_on_thread(...)`: starts one `ThreadingHTTPServer` per `(address, port)` in a new thread; wraps socket in TLS when `secure=True`.
  - CLI options:
    - Port/addressing: `--port`, `--address`, `--all-interfaces`
    - Security/runtime: `--cross-origin-isolation`
    - Compression: `--compress-auto`, `--compress-always`, `--compress-never`
    - Positional `path` defaults to `cwd`.

- **Dependencies**
  - Stdlib: `argparse`, `http.server`, `threading`, `ssl`, `tempfile`, `subprocess`, `functools.partial`.
  - Third-party: `brotli`, `netifaces`, `httpcompressionserver`.
  - External tool dependency: `mkcert` executable + local CA bootstrap.

- **Integration role**
  - Developer utility in Qt’s WebAssembly toolchain area: quickly hosts build artifacts with browser-compatible headers/compression and optional trusted local HTTPS for feature testing.

- **Risks / caveats**
  - `subprocess.run(..., shell=True)` with interpolated address string is injection-prone if untrusted `--address` input is passed.
  - `--compress-auto` is effectively redundant in current logic (`AUTO` is default regardless); flag state is not directly consulted.
  - `send_empty_favicon(handle)` appears broken (`self` used but not defined) and is unused; likely dead/incorrect helper.
  - `--all-interfaces` broadens exposure to LAN interfaces; easy to unintentionally serve beyond localhost.
  - Server threads are started without explicit shutdown/join lifecycle handling.

- **Study notes**
  - Confirm where this script is invoked/documented in Qt WASM workflows (build tools, docs, examples).
  - Check whether command-injection hardening is addressed upstream (switch to argv list, `shell=False`).
  - Validate whether dead/unused helpers and `--compress-auto` behavior are intentional or technical debt.

### FILE: `sources/desktop/qtbase/util/wasm/qtwasmserver/requirements.txt`

- **Purpose**
  - Pins Python runtime dependencies for `qtwasmserver.py`.

- **Important symbols / configuration**
  - `Brotli==1.1.0`: compression backend used for `br` encoding.
  - `httpcompressionserver==0.5`: request handler base adding content compression support.
  - `netifaces==0.11.0`: interface/address discovery for `--all-interfaces`.

- **Dependencies / integration role**
  - Minimal, tightly pinned set to make server behavior reproducible across dev environments.

- **Risks / caveats**
  - Strict version pins can age quickly (security/compatibility lag if not maintained).
  - Runtime still depends on `mkcert`, which is not represented in `requirements.txt` (non-Python prerequisite).

- **Study notes**
  - Track if these pins align with Qt’s supported Python matrix and current CI images.
  - Consider documenting/install-checking `mkcert` alongside Python deps for smoother setup.


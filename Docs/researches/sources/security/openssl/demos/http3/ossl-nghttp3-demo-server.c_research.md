# Research: sources/security/openssl/demos/http3/ossl-nghttp3-demo-server.c

Source group: `group-026954-227cfe825244`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/demos/http3/Makefile`
- **Purpose:** Standalone Unix build script for HTTP/3 demo client/server binaries against OpenSSL + nghttp3.
- **Important symbols/config:** `CFLAGS += -I../../include -g -Wall -Wsign-compare`, `LDFLAGS += -L../..`, `LDLIBS = -lcrypto -lssl -lnghttp3`; targets `ossl-nghttp3-demo`, `ossl-nghttp3-demo-server`.
- **Dependencies:** Local OpenSSL build outputs (`../..`) and system/available `nghttp3` library.
- **Integration role:** Alternate build path outside OpenSSL’s internal `build.info` system; useful for quick local demo compilation.
- **Risks:** Hardcoded relative paths; no platform abstraction; assumes runtime loader can find shared OpenSSL libs (`LD_LIBRARY_PATH`).
- **Study notes:** Compare behavior with `build.info` to understand differences between ad-hoc demo build and OpenSSL integrated build.

### FILE: `sources/security/openssl/demos/http3/README.md`
- **Purpose:** Explains demo architecture and basic run instructions.
- **Important content:** Two-layer design (`ossl-nghttp3.c` adapter + `ossl-nghttp3-demo.c` app); requires `nghttp3` headers/libs.
- **Dependencies:** Mentions `libnghttp3-dev` (Ubuntu), trust store env (`SSL_CERT_FILE`, `SSL_CERT_DIR`), runtime `LD_LIBRARY_PATH`.
- **Integration role:** Entry point documentation for this demo directory.
- **Risks:** Docs show single-request usage, but current client code appears oriented to request-file batch mode; possible drift between docs and implementation.
- **Study notes:** Validate README command path against current `ossl-nghttp3-demo.c` behavior before relying on it for reproducible testing.

### FILE: `sources/security/openssl/demos/http3/build.info`
- **Purpose:** OpenSSL build-system metadata for demo binaries and generated nghttp3 artifacts.
- **Important symbols/config:** `PROGRAMS{noinst}`, `GENERATE[...] = gen_nghttp3.pl`, `INCLUDE[...]`, `SOURCE[...]`, `DEPEND[...]`.
- **Dependencies:** OpenSSL libs (`../../libcrypto`, `../../libssl`) plus generated local `libnghttp3*`.
- **Integration role:** Hooks this demo into OpenSSL’s unified build graph and bootstraps nghttp3 at build time.
- **Risks:** Build reproducibility depends on network/git availability and external repo state.
- **Study notes:** Trace `GENERATE` + `DEPEND` edges to see when `gen_nghttp3.pl` is triggered and why object files depend on all lib variants.

### FILE: `sources/security/openssl/demos/http3/gen_nghttp3.pl`
- **Purpose:** Fetches and builds nghttp3 from source, then copies produced libraries into demo directory.
- **Important symbols/config:** `flock` on `build.info`; `git clone https://github.com/ngtcp2/nghttp3.git`; `cmake -DENABLE_LIB_ONLY=1`; glob copy `./build/lib/libnghttp*`.
- **Dependencies:** `git`, `cmake`, compiler toolchain, network access, writable repo tree.
- **Integration role:** Build-time vendor bootstrap invoked by `build.info` `GENERATE`.
- **Risks:** No pinned revision; no strict error checking of `system(...)` return values; destructive `rmtree("./nghttp3")`; brittle `chdir` assumptions.
- **Study notes:** For deterministic builds, pin commit/tag and fail hard on each external command result.

### FILE: `sources/security/openssl/demos/http3/ossl-nghttp3-demo-server.c`
- **Purpose:** Single-threaded QUIC HTTP/3 demo server using OpenSSL QUIC APIs and raw nghttp3 server API.
- **Important symbols/config:** `struct h3ssl` connection/session state; `ssl_id` table with status flags (`CLIENTUNIOPEN`, `SERVERCLOSED`, etc.); callbacks (`on_recv_header`, `on_end_headers`, `step_read_data`); ALPN list includes `h3-29` and `h3`.
- **Dependencies:** OpenSSL QUIC (`SSL_new_listener`, `SSL_accept_connection`, `SSL_accept_stream`, `SSL_poll`), nghttp3 (`nghttp3_conn_server_new`, `*_bind_*`, `*_read_stream`, `*_writev_stream`), POSIX sockets/files.
- **Integration role:** Demonstrates full server-side stream lifecycle and manual event loop bridging QUIC transport and nghttp3 framing.
- **Risks:** Complex state machine with manual status bits; fixed `MAXSSL_IDS`; known workaround for nghttp3 `-607`; limited path sanitization and file-serving safety; many `printf`/`assert`/`exit` paths unsuitable for production robustness.
- **Study notes:** Read in this order: stream table helpers -> `read_from_ssl_ids` event handling -> response submission loop in `run_quic_server`; map each poll event to stream/HTTP state transitions.

### FILE: `sources/security/openssl/demos/http3/ossl-nghttp3-demo.c`
- **Purpose:** Demo HTTP/3 client app using adapter API (`OSSL_DEMO_H3_CONN_*`) with optional multi-request download mode.
- **Important symbols/config:** `done` completion flag; `dlpath`; `stream_user_data` for per-request output file; callbacks for headers/data/end-stream; `try_conn` builds `:method/:scheme/:authority/:path`.
- **Dependencies:** Adapter layer (`ossl-nghttp3.h`), OpenSSL DNS/address helpers (`BIO_parse_hostserv`, `BIO_lookup_ex`), nghttp3 callback types.
- **Integration role:** App-level example consuming the abstraction in `ossl-nghttp3.c`.
- **Risks:** `SSL_CTX_set_verify(..., SSL_VERIFY_NONE, ...)` disables cert verification; request loop only runs when request file is provided (`req_count > 0`), potentially conflicting with README’s single-URL flow; path handling for downloaded files is minimal.
- **Study notes:** Focus on how stream user data is passed through nghttp3 callbacks via `OSSL_DEMO_H3_STREAM_get_user_data`; verify intended CLI contract versus actual control flow.

### FILE: `sources/security/openssl/demos/http3/ossl-nghttp3.c`
- **Purpose:** Core adapter binding OpenSSL QUIC streams to nghttp3 client state machine.
- **Important symbols/config:** `OSSL_DEMO_H3_CONN` and `OSSL_DEMO_H3_STREAM` internals; per-stream hash map (`LHASH`); wrapper callbacks (`h3_conn_recv_data`, `h3_conn_stream_close`, etc.); explicit control/QPACK stream creation and binding.
- **Dependencies:** OpenSSL QUIC stream APIs (`SSL_new_stream`, `SSL_accept_stream`, `SSL_write_ex2`, `SSL_poll`), nghttp3 read/write/offset APIs.
- **Integration role:** Reusable glue layer used by client demo; encapsulates transport/event pump and request submission semantics.
- **Risks:** Incoming streams accepted in `OSSL_DEMO_H3_CONN_handle_events` are not obviously stored/managed; limited allocation failure checks (e.g., `pollist`); manual flow-control accounting is subtle and error-prone.
- **Study notes:** Key concept is bidirectional pumping:
  - nghttp3 -> QUIC via `nghttp3_conn_writev_stream` + `SSL_write_ex2`
  - QUIC -> nghttp3 via `SSL_read_ex` + `nghttp3_conn_read_stream`
  Understand write/add-ack/add-write offset sequencing carefully.

### FILE: `sources/security/openssl/demos/http3/ossl-nghttp3.h`
- **Purpose:** Public demo API for the adapter layer.
- **Important symbols/config:** Opaque types `OSSL_DEMO_H3_CONN`, `OSSL_DEMO_H3_STREAM`; constructors (`_new_for_conn`, `_new_for_addr`), event pump, submit request, user-data accessors.
- **Dependencies:** OpenSSL (`bio.h`, `ssl.h`) and nghttp3 headers.
- **Integration role:** Contract boundary between application code (`ossl-nghttp3-demo.c`) and adapter implementation (`ossl-nghttp3.c`).
- **Risks:** Declares `OSSL_DEMO_H3_CONN_connect` but implementation is not present in provided source chunk; API/documentation drift risk.
- **Study notes:** Treat this header as the intended abstraction surface; cross-check each declaration against implementation for completeness and behavior guarantees.


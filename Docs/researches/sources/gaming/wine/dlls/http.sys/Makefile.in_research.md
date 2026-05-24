# Research: sources/gaming/wine/dlls/http.sys/Makefile.in

Source group: `group-018882-712a9e1b05a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/http.sys/Makefile.in`

**Purpose**
Build script for Wine’s `http.sys` driver module (native-subsystem DLL/driver style target).

**Important symbols/configuration**
- `MODULE = http.sys`: names the produced module.
- `IMPORTS = ntoskrnl ws2_32`: links kernel-style Wine NT layer + Winsock.
- `EXTRADLLFLAGS = -Wl,--subsystem,native`: marks it as native subsystem (not regular Win32 GUI/console).
- `SOURCES = http.c`: single translation unit for driver logic.

**Dependencies**
- Build-time coupling to Wine kernel emulation (`ntoskrnl`) and socket stack (`ws2_32`).

**Integration role**
- Defines packaging/link identity so HTTP server driver entrypoints in `http.c` are loadable by Wine’s driver infrastructure.

**Risks**
- Single-source module: large surface in one TU increases maintenance/regression risk.
- Native subsystem flag means runtime assumptions differ from regular user DLLs.

**Study notes**
- Start here to confirm binary type and imported runtime before tracing IRP/network behavior in `http.c`.

---

### FILE: `sources/gaming/wine/dlls/http.sys/http.c`

**Purpose**
Implements a Wine-side `http.sys`-like kernel driver: manages URL registrations, accepts TCP HTTP traffic, maps requests to request queues, and services IOCTLs for receive/send/body operations.

**Important symbols/configuration**
- Global state:
  - `directory_obj`, `device_obj` for `\Device\Http` and `\Device\Http\ReqQueue`.
  - `http_cs` critical section guarding shared lists/state.
  - `request_event`, `request_thread` for event-driven socket polling/accept/read.
  - Lists: `connections`, `listening_sockets`, `request_queues`.
- Core structs:
  - `connection`: socket buffer, parse state, queue binding, request metadata.
  - `request_queue`: pending IRP list + registered URLs.
  - `url`: registration entry with context and bound listening socket.
- Driver entrypoints:
  - `DriverEntry()`, `unload()`.
  - Dispatchers: `dispatch_create`, `dispatch_close`, `dispatch_ioctl`.
- IOCTL handlers:
  - `http_add_url`, `http_remove_url`, `http_receive_request`, `http_send_response`, `http_receive_body`.
- Request processing:
  - `parse_request()` parses request-line/headers/body length, picks best URL match.
  - `try_complete_irp()` and `complete_irp()` bridge parsed request to user buffer layout logic in `request.h`.
- 32/64 marshalling inclusion trick:
  - Includes `request.h` twice with `POINTER` as `ULONG` and `ULONGLONG` to produce `complete_irp_32`/`complete_irp_64`.

**Dependencies**
- Wine/NT headers: `winternl.h`, `ddk/wdm.h`, `wine/http.h`, list/debug helpers.
- Winsock APIs: `socket/bind/listen/accept/recv/send`, `WSAEventSelect`, `WSAEnumNetworkEvents`, `ioctlsocket`.
- NT I/O manager APIs: IRP queueing/completion/cancel routines.

**Integration role**
- Acts as transport + request demux layer between raw HTTP clients and Wine HTTP API consumers (via request queues and IOCTL contract).
- Supplies `HTTP_REQUEST_ID` lifecycle and context routing for higher-level `httpapi`-style usage.

**Risks**
- Protocol limitations: no HTTPS; `Transfer-Encoding` unsupported (`FIXME`), so chunked requests are not really handled.
- Parsing strictness/case sensitivity:
  - Header-name matching uses `strncmp` and appears case-sensitive in key spots (`Host`, `Content-Length`), unlike RFC case-insensitive semantics.
- Potential robustness issues:
  - `parse_number()` uses `int`, may overflow on very large numeric headers.
  - `parse_token()`/header scanning assume printable-byte model; unusual bytes may behave poorly.
- Concurrency/cancellation complexity:
  - IRP cancellation + queue manipulation is delicate; relies on correct lock/cancel-routine ordering.
- Lifecycle behavior:
  - `close_queue()` tears down all listening sockets globally, not only queue-owned ones (important design coupling across queues).

**Study notes**
- For behavior tracing, follow: `request_thread_proc()` -> `receive_data()` -> `parse_request()` -> `try_complete_irp()` -> IOCTL response path.
- URL routing priority uses longest slash-depth path match (`compare_paths`/`url_matches`), plus host matching rules for `+/*` forms.
- Keep an eye on `conn->available`, `conn->req_id`, and `conn->content_len`; these flags drive most state transitions.

---

### FILE: `sources/gaming/wine/dlls/http.sys/request.h`

**Purpose**
Defines wire-compatible internal `HTTP_REQUEST`-like layout and implements request IRP completion/marshalling into caller-provided output buffers, including pointer-size-sensitive packing.

**Important symbols/configuration**
- Structs parameterized by `POINTER`:
  - `http_unknown_header`
  - `http_data_chunk`
  - `http_request`
- Inlined `complete_irp()`:
  - Computes required buffer size (`irp_size`), reports via `IoStatus.Information`.
  - Returns `STATUS_BUFFER_OVERFLOW` with key IDs set when output is too small.
  - Fills raw URL, cooked URL (wide-char), addresses, known/unknown headers.
  - Optionally copies entity body into `HttpDataChunkFromMemory` when `HTTP_RECEIVE_REQUEST_FLAG_COPY_BODY`.
  - Sets `HTTP_REQUEST_FLAG_MORE_ENTITY_BODY_EXISTS` when body remains.
  - Advances/compacts connection buffer and updates `content_len`/`len`.

**Dependencies**
- Relies on symbols/functions from `http.c` context:
  - `struct connection`, `parse_header`, `parse_header_name`.
- Uses socket address APIs (`getpeername`, `getsockname`) and Win32 conversion (`MultiByteToWideChar`).

**Integration role**
- This is the ABI-critical bridge between parsed internal request state and what user-mode HTTP consumers read from `IOCTL_HTTP_RECEIVE_REQUEST`.
- Dual inclusion in `http.c` generates 32-bit and 64-bit compatible marshaling paths from one source.

**Risks**
- ABI fragility: any struct/layout mistake breaks consumers immediately.
- Pointer arithmetic correctness depends on `params.addr` and exact `offset` accounting; assertions help but only in debug builds.
- Encoding/path assumptions:
  - Uses `CP_ACP` for URL/host conversion, which may not match expected UTF handling.
- Header parsing relies on scanning with `strstr("\r\n")`; malformed buffers could stress assumptions.

**Study notes**
- Treat this file as serialization logic, not protocol parsing logic.
- Key invariant: `offset == IoStatus.Information` at end; useful when validating regressions.
- Understand partial-body semantics (`COPY_BODY` + `MORE_ENTITY_BODY_EXISTS`) to reason about multi-call receive behavior.


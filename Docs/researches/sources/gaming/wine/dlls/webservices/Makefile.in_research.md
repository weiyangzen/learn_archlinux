# Research: sources/gaming/wine/dlls/webservices/Makefile.in

Source group: `group-019615-84877dacac3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/webservices/Makefile.in`
- **Purpose:** Build definition for `webservices.dll` (Wine’s Web Services stack shim).
- **Important symbols/configuration:** `MODULE=webservices.dll`, `IMPORTLIB=webservices`, imports `winhttp rpcrt4 user32 ws2_32`, product/version metadata (`10,0,14393,0`), and source compilation list (`channel.c`, `error.c`, `heap.c`, `listener.c`, `msg.c`, `proxy.c`, etc.).
- **Dependencies:** Links transport/network (`winhttp`, `ws2_32`), RPC (`rpcrt4`), and Win32 base/UI pieces.
- **Integration role:** Declares the internal module composition; confirms this DLL is split by responsibility (channel/message/error/heap/proxy/listener).
- **Risks:** None in logic, but source list is the coupling point for module completeness (missing file entry silently drops functionality).
- **Study notes:** Use this file first to map subsystem boundaries and external DLL surface expectations.

### `sources/gaming/wine/dlls/webservices/channel.c`
- **Purpose:** Core `WS_CHANNEL` implementation: lifecycle, open/close/reset/abort, async task queues, transport I/O (HTTP/TCP/UDP), session framing, send/receive/request-reply APIs.
- **Important symbols/configuration:** `channel_props[]`; `struct channel`; `CHANNEL_MAGIC`; per-direction task queues (`send_q`, `recv_q`); session state machine (`SESSION_STATE_*`); framing enums (`FRAME_RECORD_TYPE_*`); exported APIs (`WsCreateChannel`, `WsOpenChannel`, `WsSendMessage`, `WsReceiveMessage`, `WsRequestReply`, etc.).
- **Dependencies:** WinHTTP (`WinHttp*`) for HTTP transport; Winsock (`socket/connect/send/recv`) via `winsock_init()` and `sock.h`; message layer helpers (`message_set_action`, `message_insert_http_headers`, `message_read_fault`); dictionary/prop utilities from `webservices_private.h`.
- **Integration role:** Transport/runtime hub that bridges `WS_MESSAGE` serialization with concrete network protocols and listener accept paths (`channel_accept_tcp/udp` used by listener).
- **Risks:**  
  - Async tasks mutate channel state without explicit channel lock inside worker procs, creating race potential with concurrent API calls.  
  - Several API parameters are acknowledged but ignored (`WS_ERROR *error` frequently, some feature props/security).  
  - Session/framing implementation is partial; many `FIXME`/`E_NOTIMPL` paths for unsupported bindings/options.  
  - Potential correctness hazards in edge code paths (e.g., `dup_message_mapping()` failure cleanup path quality, dictionary rebuild parsing complexity).
- **Study notes:** Trace the send path as `WsSendMessage -> queue_send_message -> send_message -> init_writer/write_message -> send_message_bytes`; receive path similarly through `receive_message_bytes -> init_reader -> WsRead*`. This file defines most operational behavior.

### `sources/gaming/wine/dlls/webservices/error.c`
- **Purpose:** `WS_ERROR` object model with property storage, string stack, fault payload capture/extraction, and fault action management.
- **Important symbols/configuration:** `error_props[]`; `struct error`; `ERROR_MAGIC`; `grow_strs_array`; fault clone/free helpers (`dup_fault`, `free_fault_fields`); APIs like `WsAddErrorString`, `WsSetFaultErrorProperty`, `WsGetFaultErrorDetail`.
- **Dependencies:** Internal heap allocator (`ws_alloc/ws_free/ws_realloc_zero`), XML buffer helpers, reader APIs for parsing `<detail>`, and prop framework.
- **Integration role:** Used by message/channel/proxy operations to surface endpoint faults and richer error context to callers.
- **Risks:**  
  - Feature coverage is incomplete (`WS_FAULT_ERROR_PROPERTY_HEADER` not implemented; language matching noted `FIXME`).  
  - Error-string storage order is reverse-indexed by design; callers can misinterpret if assuming insertion order.
- **Study notes:** The key behavioral path is `message_read_fault()` populating this object via `WsSetFaultErrorProperty`; `WsGetFaultErrorDetail` then decodes typed detail payload.

### `sources/gaming/wine/dlls/webservices/heap.c`
- **Purpose:** `WS_HEAP` implementation and internal allocator wrappers (`ws_alloc*`, `ws_realloc*`, `ws_free`), plus XML buffer allocation utilities.
- **Important symbols/configuration:** `heap_props[]`; `struct heap`; `HEAP_MAGIC`; lazy heap creation (`ensure_heap`); exported APIs (`WsCreateHeap`, `WsAlloc`, `WsResetHeap`, `WsCreateXmlBuffer`).
- **Dependencies:** Win32 heap APIs (`HeapCreate/Alloc/ReAlloc/Free/Destroy`), prop framework, xmlbuf struct from private header.
- **Integration role:** Shared allocation substrate for message/error/fault/xml operations; enforces quota-like max-size behavior.
- **Risks:**  
  - `WsGetHeapProperty` validates size against `sizeof(heap_size)` (pointer size) instead of `sizeof(SIZE_T)`, which is a likely ABI/validation bug.  
  - Allocation accounting relies on caller-provided old/new sizes for realloc/free wrappers; misuse can desync `allocated`.
- **Study notes:** Understand this as a controlled arena abstraction, not a full GC heap; lifetime/reset semantics are explicit and widely relied upon.

### `sources/gaming/wine/dlls/webservices/listener.c`
- **Purpose:** `WS_LISTENER` implementation, DLL process init/teardown, Winsock one-time startup, URL parsing, bind/listen/open/accept/close/reset for TCP/UDP listeners.
- **Important symbols/configuration:** `listener_props[]`; `struct listener`; `LISTENER_MAGIC`; `DllMain`; `winsock_init`; `parse_url`; `open_listener_tcp/udp`; `WsAcceptChannel`.
- **Dependencies:** Winsock/addrinfo APIs, channel-side accept helpers (`channel_accept_tcp/udp`), URL decode via `WsDecodeUrl`, property helpers.
- **Integration role:** Server-side ingress entrypoint that hands accepted sockets/datagrams into channel objects.
- **Risks:**  
  - Async `ctx` is mostly ignored in listener APIs.  
  - `resolve_hostname()` is IPv4-only (`AF_INET`), despite listener/channel property surface suggesting broader IP configurability.  
  - Several listener properties (e.g., backlog/ip version knobs) are present but not materially enforced in socket setup.
- **Study notes:** Main control flow is `WsOpenListener` (bind/open) then blocking `WsAcceptChannel` transferring transport ownership/state into a channel.

### `sources/gaming/wine/dlls/webservices/msg.c`
- **Purpose:** `WS_MESSAGE` core: envelope/header/body read-write state machine, standard/custom/mapped header handling, HTTP header projection, callback contexts, and fault extraction hooks.
- **Important symbols/configuration:** `msg_props[]`; `struct msg`; `MSG_MAGIC`; `WS_MESSAGE_STATE_*` transitions; header model (`struct header` with mapped/custom/standard variants); namespace/header-name mapping helpers; APIs (`WsInitializeMessage`, `WsWriteEnvelopeStart/End`, `WsReadEnvelopeStart/End`, `WsSetHeader`, `WsGetHeader`, `WsAddMappedHeader`, etc.).
- **Dependencies:** XML reader/writer APIs, heap/xml-buffer layer, channel and proxy helpers (`message_insert_http_headers`, callbacks), GUID parsing utilities.
- **Integration role:** Serialization/deserialization center used by channel transport logic and proxy call orchestration.
- **Risks:**  
  - Many feature gaps are explicit (`FIXME`/`E_NOTIMPL` for repeated headers, some types/options/callback variants).  
  - Header parsing/writing depends on strict namespace/state assumptions; malformed or variant SOAP envelopes can fault state quickly.
- **Study notes:** Treat this file as protocol-shape logic: envelope namespaces, WS-Addressing headers, and how HTTP headers are derived from message metadata/action.

### `sources/gaming/wine/dlls/webservices/proxy.c`
- **Purpose:** `WS_SERVICE_PROXY` abstraction wrapping channel creation/open/close and high-level `WsCall` request/response orchestration.
- **Important symbols/configuration:** `proxy_props[]`; `struct proxy`; `PROXY_MAGIC`; template-based constructor (`WsCreateServiceProxyFromTemplate`); `WsCall` path with send/receive message callback contexts.
- **Dependencies:** Channel APIs (`WsCreateChannel`, `WsOpenChannel`, `channel_send_message`, `channel_receive_message`), message APIs, parameter marshaling helpers (`write_input_params`, `read_output_params` from private layer).
- **Integration role:** Client-facing RPC facade that composes message+channel pieces into one operation-level API.
- **Risks:**  
  - `WsAbortServiceProxy` unimplemented.  
  - Async call parameter (`ctx`) is ignored for key operations including `WsCall`.  
  - Lock held over full call path can serialize/block concurrent usage on one proxy instance.
- **Study notes:** Follow `WsCall` end-to-end to understand intended developer-facing abstraction: create input message, serialize/send, create output message, receive/deserialize, propagate fault via `WS_ERROR`.


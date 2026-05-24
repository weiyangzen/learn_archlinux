# Research: sources/security/openssl/crypto/bio/bf_readbuff.c

Source group: `group-026824-6c50103dd85a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/bio/bf_buff.c`
- **Purpose**: Classic buffered BIO filter (`BIO_f_buffer`) adding separate read/write staging buffers over `next_bio`.
- **Important symbols/config**: `BIO_F_BUFFER_CTX` (`ibuf/obuf`, `*_len`, `*_off`), `DEFAULT_BUFFER_SIZE=4096`, ctrl handlers like `BIO_C_SET_BUFF_SIZE`, `BIO_CTRL_FLUSH`, `BIO_CTRL_PEEK`.
- **Dependencies**: Core BIO API (`BIO_read/write/ctrl`, retry flag propagation), OpenSSL allocators.
- **Integration role**: Used in BIO chains to reduce syscall frequency, support peeking, pending counts, and buffered line reads (`buffer_gets`).
- **Risks**: Complex partial-write/read loops; behavior of `BIO_C_SET_BUFF_SIZE` only reallocates for sizes above default (size changes below default may not do what callers expect).
- **Study notes**: Trace `buffer_write`/`buffer_read` with retry paths; understand how `BIO_copy_next_retry()` preserves nonblocking semantics.

### `sources/security/openssl/crypto/bio/bf_lbuf.c`
- **Purpose**: Line-buffering write filter (`BIO_f_linebuffer`) that tends to flush at newline boundaries.
- **Important symbols/config**: `BIO_LINEBUFFER_CTX` with only output buffer; `DEFAULT_LINEBUFFER_SIZE` (10 KiB).
- **Dependencies**: BIO write/read pass-through and retry propagation; OpenSSL memory APIs.
- **Integration role**: Good for text-oriented output streams where line-at-a-time emission is desired.
- **Risks**: Large newline-free streams force incremental flushing/memmove; potential throughput cost from repeated buffer shifts.
- **Study notes**: Newer tail loop explicitly ensures forward progress when no newline is present; compare with plain `bf_buff.c` semantics.

### `sources/security/openssl/crypto/bio/bf_nbio.c`
- **Purpose**: Nonblocking-I/O **test** filter that injects random short reads/writes and retry conditions.
- **Important symbols/config**: `NBIO_TEST` (`lrn/lwn`), `BIO_f_nbio_test`, randomness via `RAND_priv_bytes`.
- **Dependencies**: BIO chain + retry flags, RNG subsystem.
- **Integration role**: Fault/behavior simulation for retry-aware callers.
- **Risks**: Non-deterministic behavior; unsuitable for production paths.
- **Study notes**: `lwn` remembers pending write size after downstream retry to emulate realistic retry patterns.

### `sources/security/openssl/crypto/bio/bf_null.c`
- **Purpose**: Null/pass-through filter (`BIO_f_null`) with no transformation.
- **Important symbols/config**: Simple forwarded read/write/puts/gets/ctrl.
- **Dependencies**: Upstream/downstream BIO linkage and retry-flag copy.
- **Integration role**: Baseline filter, callback/chain plumbing helper.
- **Risks**: Minimal; mostly useful as a structural placeholder.
- **Study notes**: Good reference for “correct minimal” filter behavior.

### `sources/security/openssl/crypto/bio/bf_prefix.c`
- **Purpose**: Prefix/indent write filter (`BIO_f_prefix`) for line-oriented formatting.
- **Important symbols/config**: `PREFIX_CTX` (`prefix`, `indent`, `linestart`), controls `BIO_CTRL_SET_PREFIX`, `BIO_CTRL_SET_INDENT`, `BIO_CTRL_GET_INDENT`.
- **Dependencies**: `BIO_write_ex`, `BIO_printf`, `BIO_next`.
- **Integration role**: Logging/report formatting in BIO output chains.
- **Risks**: Per-line multiple downstream writes can impact performance; no special handling for downstream partial prefix writes beyond normal failure return.
- **Study notes**: `linestart` is key state; resets on seek/reset controls.

### `sources/security/openssl/crypto/bio/bf_readbuff.c`
- **Purpose**: Read-only buffering filter that caches all bytes read to emulate seek/tell on non-seekable sources.
- **Important symbols/config**: Reuses `BIO_F_BUFFER_CTX` input side; dynamic growth via `readbuffer_resize`.
- **Dependencies**: BIO reads/ctrl; OpenSSL realloc.
- **Integration role**: Adds `BIO_C_FILE_TELL` / backward `BIO_C_FILE_SEEK` semantics to stream-like inputs (e.g., stdin-backed BIOs).
- **Risks**: Unbounded memory growth on large streams; write APIs intentionally return 0.
- **Study notes**: `ibuf_off` is logical read cursor into full cached history; seek is backward-only within cached extent.

### `sources/security/openssl/crypto/bio/bio_addr.c`
- **Purpose**: Address abstraction (`BIO_ADDR`) and lookup (`BIO_lookup_ex`) with modern (`getaddrinfo`) and legacy fallback paths.
- **Important symbols/config**: `BIO_ADDR_*`, `BIO_ADDRINFO_*`, `BIO_parse_hostserv`, `addrinfo_wrap`, `bio_lookup_lock`.
- **Dependencies**: Socket APIs, thread once/locks, OpenSSL ERR stack.
- **Integration role**: Central resolver/parser layer used by connect/listen BIOs and socket helpers.
- **Risks**: Parsing ambiguity for unbracketed IPv6+service is rejected; legacy path uses global lock and older resolver APIs.
- **Study notes**: Understand `AI_ADDRCONFIG` retry-to-`AI_NUMERICHOST` fallback and AF_UNIX special handling via wrapped addrinfo nodes.

### `sources/security/openssl/crypto/bio/bio_cb.c`
- **Purpose**: Debug callback implementations for BIO operation tracing.
- **Important symbols/config**: `BIO_debug_callback_ex`, deprecated shim `BIO_debug_callback`.
- **Dependencies**: BIO callback framework and optional stderr output.
- **Integration role**: Instrumentation hook for diagnosing BIO behavior and retries.
- **Risks**: Logging from callbacks can recurse/perturb timing if destination BIO participates in same flow.
- **Study notes**: New callback format carries `processed` size; legacy adapter translates semantics.

### `sources/security/openssl/crypto/bio/bio_dump.c`
- **Purpose**: Hex/ASCII dump utilities (`BIO_dump*`, `BIO_hex_string`).
- **Important symbols/config**: `DUMP_WIDTH`, indent clamp logic, callback-based formatter.
- **Dependencies**: `BIO_snprintf`, BIO/stdio write targets.
- **Integration role**: Debugging, diagnostics, test output.
- **Risks**: API uses `int len`; very large buffers are not directly represented.
- **Study notes**: `BIO_dump_indent_cb` is the core engine; FP/BIO wrappers are thin adapters.

### `sources/security/openssl/crypto/bio/bio_err.c`
- **Purpose**: Generated BIO reason-string table loader.
- **Important symbols/config**: `BIO_str_reasons[]`, `ossl_err_load_BIO_strings()`.
- **Dependencies**: OpenSSL ERR subsystem.
- **Integration role**: Human-readable BIO errors for logs/diagnostics.
- **Risks**: Generated table quality issues propagate directly (e.g., duplicate reason entries like `BIO_R_PORT_MISMATCH`).
- **Study notes**: Do not hand-edit; source is `util/mkerr.pl` + reason definitions.

### `sources/security/openssl/crypto/bio/bio_lib.c`
- **Purpose**: Core BIO object lifecycle and operation dispatch layer.
- **Important symbols/config**: `BIO_new_ex/free/up_ref`, `BIO_read/write(_ex)`, `BIO_ctrl`, callbacks bridge (`bio_call_callback`), chain ops (`BIO_push/pop/dup_chain`), wait/retry helpers.
- **Dependencies**: Refcount/ex_data framework, ERR subsystem, socket wait helpers.
- **Integration role**: Foundation all BIO methods rely on; enforces init/callback/retry conventions.
- **Risks**: Subtle return-convention translations (old/new callbacks, `_ex` vs legacy int APIs); incorrect method implementations can violate invariants.
- **Study notes**: `bio_read_intern` and `bio_write_intern` are primary semantics sources; `BIO_do_connect_retry` wraps transient connect failures with retry/wait policy.

### `sources/security/openssl/crypto/bio/bio_local.h`
- **Purpose**: Internal BIO structs/macros and platform plumbing.
- **Important symbols/config**: `struct bio_st`, `BIO_F_BUFFER_CTX`, addrinfo aliasing hacks (`AI_PASSIVE`, VMS handling), uplink IO macros.
- **Dependencies**: internal `e_os`, sockets, refcount, cryptlib.
- **Integration role**: Shared private contract for BIO internals across this directory.
- **Risks**: Include-order constraints are strict (`bio_local.h` must precede `cryptlib.h`/`bio.h` in this path).
- **Study notes**: Review macro remapping of `bio_addrinfo_st` when `AI_PASSIVE` exists to understand dual ABI behavior.

### `sources/security/openssl/crypto/bio/bio_meth.c`
- **Purpose**: BIO method object creation/mutation APIs and old/new function signature adapters.
- **Important symbols/config**: `BIO_meth_new/free`, setter/getter family, `bwrite_conv`, `bread_conv`, `BIO_get_new_index`.
- **Dependencies**: refcount once-init, ERR subsystem, `BIO_METHOD` internals.
- **Integration role**: Enables custom BIO method construction and compatibility bridging for legacy callbacks.
- **Risks**: Wrongly mixed old/new method pointers can break IO semantics; type index exhaustion guarded by `BIO_TYPE_MASK`.
- **Study notes**: `bread_conv` manages `BIO_FLAGS_AUTO_EOF` behavior for old-style read methods.

### `sources/security/openssl/crypto/bio/bio_print.c`
- **Purpose**: BIO-targeted printf/snprintf utilities with cross-platform behavior normalization.
- **Important symbols/config**: `BIO_printf/BIO_vprintf`, `BIO_snprintf/BIO_vsnprintf`, MSVC pre-2015 compatibility path.
- **Dependencies**: stdio formatting, OpenSSL allocators, BIO_write.
- **Integration role**: Shared formatted output utility used by BIO-based reporting paths.
- **Risks**: Historical truncation semantics differ from POSIX (`-1` on truncation for `BIO_snprintf`).
- **Study notes**: Pay attention to `va_list` duplication and two-pass sizing logic.

### `sources/security/openssl/crypto/bio/bio_sock.c`
- **Purpose**: Low-level socket setup/utilities (init, ioctl, nonblocking toggle, waits, legacy helpers).
- **Important symbols/config**: `BIO_sock_init`, `BIO_socket_nbio`, `BIO_socket_wait`, `BIO_sock_error`, deprecated accept helpers.
- **Dependencies**: platform socket APIs, ERR reporting.
- **Integration role**: Base socket service layer used by higher connect/listen BIO implementations.
- **Risks**: Heavy platform-ifdef complexity; behavior differences (Windows vs POSIX, select vs poll).
- **Study notes**: `BIO_socket_wait` timeout semantics and descriptor limits are important for retry loops.

### `sources/security/openssl/crypto/bio/bio_sock2.c`
- **Purpose**: Higher-level socket operations: `BIO_socket`, `BIO_connect`, `BIO_bind`, `BIO_listen`, `BIO_accept_ex`, `BIO_closesocket`.
- **Important symbols/config**: BIO socket option flags (`BIO_SOCK_*`), TFO/IPv6-only handling, keepalive/nodelay setup.
- **Dependencies**: `bio_sock.c` primitives, platform TFO/ktls-related headers/macros.
- **Integration role**: Canonical connect/bind/listen backend for connect/accept BIO methods.
- **Risks**: Option behavior differs by OS (e.g., `SO_REUSEADDR`, TFO support detection); failure paths must preserve errno-to-ERR mapping.
- **Study notes**: TFO code has multiple platform branches; audit compile-time macro matrix when porting.

### `sources/security/openssl/crypto/bio/bss_acpt.c`
- **Purpose**: Accept BIO method (`BIO_s_accept`) implementing state machine for server-side listen/accept.
- **Important symbols/config**: `BIO_ACCEPT` struct, states `ACPT_S_*`, cached local/peer name/service fields, optional `bio_chain` for accepted sockets.
- **Dependencies**: `BIO_lookup`, `BIO_listen`, `BIO_accept_ex`, BIO chain APIs.
- **Integration role**: Streamlines server accept flow as a BIO object with controllable modes and metadata retrieval.
- **Risks**: Stateful complexity around reset/retry; cached name/service memory lifecycle must stay aligned with state transitions.
- **Study notes**: `acpt_state()` is central; inspect `BIO_C_SET_ACCEPT`/`BIO_C_GET_ACCEPT` command semantics carefully.

### `sources/security/openssl/crypto/bio/bss_bio.c`
- **Purpose**: In-memory BIO pair method (`BIO_s_bio`) for bidirectional peered ring-buffer transport.
- **Important symbols/config**: `bio_bio_st` ring buffer fields, pair management (`BIO_make_bio_pair`, destroy), non-copying APIs (`BIO_nread*`, `BIO_nwrite*`).
- **Dependencies**: core BIO ctrl/read/write framework, ERR codes (`BROKEN_PIPE`, `IN_USE`).
- **Integration role**: Commonly used to connect SSL engine to custom/evented transports without socket BIO.
- **Risks**: Non-copying interface marked lightly tested; pairing lifecycle misuse can leave stale expectations.
- **Study notes**: Read/write are asymmetric through peer buffers; `request` field communicates peer read demand.

### `sources/security/openssl/crypto/bio/bss_conn.c`
- **Purpose**: Connect BIO method (`BIO_s_connect`) with multi-address resolution, nonblocking connect state machine, and optional datagram delegation.
- **Important symbols/config**: `BIO_CONNECT` struct, states `BIO_CONN_S_*`, params (`hostname/service/family/socktype/mode`), `dgram_bio`, TFO/KTLS controls.
- **Dependencies**: `BIO_lookup`, socket helpers, optional KTLS/TFO features, dgram BIO for UDP.
- **Integration role**: Client-side network BIO abstraction used by higher APIs needing deferred/retry-capable connect.
- **Risks**: Complex transitions across retryable errors and address iteration; mixed stream/dgram behavior requires careful ctrl dispatch.
- **Study notes**: `conn_state()` drives correctness; `BIO_C_SET_CONNECT` parsing and `BIO_C_SET_SOCK_TYPE` timing constraints are key.

### `sources/security/openssl/crypto/bio/bss_core.c`
- **Purpose**: Bridge BIO method between libcrypto and provider-core BIO callbacks.
- **Important symbols/config**: `BIO_CORE_GLOBALS`, `BIO_s_core`, `BIO_new_from_core_bio`, `ossl_bio_init_core`.
- **Dependencies**: OSSL dispatch table, library-context data store.
- **Integration role**: Adapts provider-facing `OSSL_CORE_BIO` handles into normal BIO operations inside libcrypto context.
- **Risks**: Requires correct callback initialization in libctx; missing function pointers make operations fail hard.
- **Study notes**: Ownership/refcount is explicit (`c_bio_up_ref` on wrap, `c_bio_free` on BIO free).


# Research: sources/security/openssl/crypto/bio/bss_dgram_pair.c

Source group: `group-026825-72ac4987b6f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/bio/bss_dgram.c`
- **Purpose:** Implements datagram BIO backends for UDP (`BIO_s_datagram`) and SCTP (`BIO_s_datagram_sctp`), including basic `read/write`, vectored/batched I/O, timeout/MTU controls, and socket capability reporting.
- **Important symbols/config:** `bio_dgram_data`, `bio_dgram_sctp_data`, `methods_dgramp`, `methods_dgramp_sctp`, `M_METHOD_*` feature-selection macros, `SUPPORT_LOCAL_ADDR`, `BIO_CTRL_DGRAM_*` command handling in `dgram_ctrl()` / `dgram_sctp_ctrl()`.
- **Dependencies:** `bio_local.h`, `internal/time.h`, platform socket APIs (`recvmsg/sendmsg/recvmmsg/sendmmsg`, WinSock `WSARecvMsg/WSASendMsg`), optional SCTP headers and options.
- **Integration role:** Core transport BIO for DTLS-style datagram flows; exposes peer/local address handling, MTU probing/fallback, nonblocking retry semantics, and poll-descriptor export.
- **Risks:** Heavy platform-conditional logic; behavior differences across Linux/BSD/macOS/Windows (pktinfo, loopback metadata, timeout units); control-path complexity (many `BIO_ctrl` cases) increases regression risk.
- **Study notes:** Track the fallback ladder (`RECVMMSG -> RECVMSG/WSARECVMSG -> RECVFROM`) and local-address pack/extract paths; SCTP path also enforces AUTH chunk behavior and sender-dry notification handling.

### `sources/security/openssl/crypto/bio/bss_dgram_pair.c`
- **Purpose:** Implements in-memory datagram transports: paired endpoints (`BIO_s_dgram_pair`) and single-ended datagram memory buffer (`BIO_s_dgram_mem`).
- **Important symbols/config:** `struct ring_buf`, `struct dgram_hdr`, `struct bio_dgram_pair_st`, `dgram_pair_read_actual()`, `dgram_pair_write_actual()`, `BIO_new_bio_dgram_pair()`, capability/local-address controls, `no_trunc`, `grows_on_write`.
- **Dependencies:** `bio_local.h`, `internal/cryptlib.h` (locks/assert), `internal/safe_math.h` (`safe_muldiv_size_t`) for growth arithmetic.
- **Integration role:** Provides socket-free datagram semantics for internal wiring/tests and components needing packet boundaries + address metadata without OS sockets.
- **Risks:** Concurrency-sensitive; correctness depends on lock ordering via `role` and atomic header+payload enqueue rollback; resizing rules are strict (e.g., shrink disallowed when data present).
- **Study notes:** Read control split between `dgram_pair_ctrl()` and `dgram_mem_ctrl()`; only some commands are threadsafe, explicitly annotated in comments.

### `sources/security/openssl/crypto/bio/bss_fd.c`
- **Purpose:** BIO wrapper over raw POSIX-like file descriptors (`BIO_s_fd`, `BIO_new_fd`), with retry/error classification.
- **Important symbols/config:** `methods_fdp`, `fd_read/write/ctrl`, `BIO_fd_should_retry()`, `BIO_fd_non_fatal_error()`, `BIO_FLAGS_IN_EOF`.
- **Dependencies:** `bio_local.h`, UPLINK I/O shims (`UP_read`, `UP_write`, `UP_lseek`, `UP_close`) for platform abstraction.
- **Integration role:** Enables generic BIO chaining on existing FDs supplied by applications.
- **Risks:** Under `OPENSSL_NO_POSIX_IO` all entry points are stubs returning null/false; callers must tolerate unavailable method.
- **Study notes:** EOF is inferred from `read==0` plus flag state, not from an explicit stream API.

### `sources/security/openssl/crypto/bio/bss_file.c`
- **Purpose:** FILE*-based BIO (`BIO_s_file`, `BIO_new_file`, `BIO_new_fp`) with mode handling, seeking/telling, flush, and UPLINK integration.
- **Important symbols/config:** `methods_filep`, `file_ctrl()` command switch, `_FILE_OFFSET_BITS 64` for large-file sequential access on select Unix targets, `BIO_FP_*` mode flags.
- **Dependencies:** `bio_local.h`, stdio, `openssl_fopen`, UPLINK stdio wrappers (`UP_fread`, `UP_fwrite`, etc.), platform mode APIs (`_setmode`, `setmode`).
- **Integration role:** Primary BIO for file-backed certificate/key/config I/O and generic buffered file operations.
- **Risks:** Platform-specific edge handling (Windows non-seekable `ftell`, text/binary mode differences); `OPENSSL_NO_STDIO` build compiles inert stubs.
- **Study notes:** `BIO_C_SET_FILE_PTR` and `BIO_C_SET_FILENAME` paths differ in ownership/source assumptions and UPLINK flag behavior.

### `sources/security/openssl/crypto/bio/bss_log.c`
- **Purpose:** Write-only logging BIO (`BIO_s_log`) routing messages to syslog/Event Log/VMS OPCOM depending on platform.
- **Important symbols/config:** `methods_slg`, `slg_write()` severity-prefix mapping (`PANIC`, `ERR`, `INFO`, etc.), `BIO_CTRL_SET` for logger name/facility re-open.
- **Dependencies:** `bio_local.h`, `internal/cryptlib.h`, platform logging APIs (`syslog`, Win32 EventLog, VMS operator messaging).
- **Integration role:** Sink BIO for daemon/service style logging without file/socket buffering semantics.
- **Risks:** If `NO_SYSLOG` path is active, `BIO_s_log()` returns `NULL`; severity depends on string prefix parsing and defaults to `LOG_ERR`.
- **Study notes:** Method type is declared as `BIO_TYPE_MEM` but behavior is pure sink logging; worth checking historical compatibility assumptions.

### `sources/security/openssl/crypto/bio/bss_mem.c`
- **Purpose:** Memory-buffer BIOs (`BIO_s_mem`, `BIO_s_secmem`) and read-only memory BIO constructor (`BIO_new_mem_buf`).
- **Important symbols/config:** `BIO_BUF_MEM`, `mem_buf_sync()`, `BIO_FLAGS_MEM_RDONLY`, `BIO_FLAGS_MEM_LEGACY_EOF`, `BIO_C_SET_BUF_MEM_EOF_RETURN`, `BIO_C_GET_BUF_MEM_PTR`.
- **Dependencies:** `bio_local.h`, `internal/cryptlib.h`, `BUF_MEM` APIs (`BUF_MEM_new_ex`, `BUF_MEM_grow_clean`).
- **Integration role:** Fundamental in-memory transport/sink/source used broadly for PEM/ASN.1 staging, parser inputs, and output accumulation.
- **Risks:** Read-only mode mutates pointer views not backing storage; sync/memmove on write-after-read can be O(n); EOF/retry semantics are flag-driven and easy to misuse.
- **Study notes:** `secmem` only changes allocator flags (`BUF_MEM_FLAG_SECURE`); logic otherwise shared.

### `sources/security/openssl/crypto/bio/bss_null.c`
- **Purpose:** Null BIO (`BIO_s_null`) that discards writes and yields no readable data.
- **Important symbols/config:** `null_write()` returns input length, `null_read()` returns 0, minimal `null_ctrl()` responses for generic BIO operations.
- **Dependencies:** `bio_local.h`, `internal/cryptlib.h`.
- **Integration role:** Useful as sink/no-op endpoint in BIO chains and tests.
- **Risks:** Silent discard behavior can mask miswired pipelines if used unintentionally.
- **Study notes:** `null_puts()` validates null and `INT_MAX` overflow; otherwise behaves as successful sink.

### `sources/security/openssl/crypto/bio/bss_sock.c`
- **Purpose:** Stream socket BIO (`BIO_s_socket`, `BIO_new_socket`) with retry semantics plus optional TFO and kTLS control support.
- **Important symbols/config:** `struct bss_sock_st` (`tfo_peer`, `tfo_first`, `ktls_record_type`, `sflags`), `sock_ctrl()` handlers (`BIO_C_SET_CONNECT`, `BIO_CTRL_SET_KTLS`, send flags).
- **Dependencies:** `bio_local.h`, `internal/bio_tfo.h`, `internal/ktls.h`, socket syscalls, optional kTLS helpers.
- **Integration role:** Base socket transport BIO used by higher-level connection/accept BIOs and TLS I/O over connected sockets.
- **Risks:** Feature paths are capability/platform dependent (TFO macros, `OPENSSL_NO_KTLS`); send-flag misuse can break portability (explicit guards for VxWorks/Tandem).
- **Study notes:** kTLS control-message path bypasses normal write path for one record when flagged, then auto-clears.

### `sources/security/openssl/crypto/bio/build.info`
- **Purpose:** Build manifest wiring BIO sources into `libcrypto`.
- **Important symbols/config:** `SOURCE[../../libcrypto]` groups for base BIO framework, source/sink implementations, and filter BIOs.
- **Dependencies:** OpenSSL build system metadata (`build.info` parser in Configure/build scripts).
- **Integration role:** Determines compilation/link inclusion of all listed BIO modules (including `bss_dgram.c`, `bss_dgram_pair.c`, etc.).
- **Risks:** Misclassification/omission here causes link-time symbol absence or feature loss despite source code existing.
- **Study notes:** Useful map for dependency surface when tracing BIO behavior across transport vs filter layers.

### `sources/security/openssl/crypto/bio/ossl_core_bio.c`
- **Purpose:** Defines `OSSL_CORE_BIO`, a refcounted wrapper around `BIO *` for OpenSSL core/provider boundary use.
- **Important symbols/config:** `struct ossl_core_bio_st`, `ossl_core_bio_new_from_bio()`, `ossl_core_bio_free()`, thin wrapper APIs (`read_ex`, `write_ex`, `ctrl`, `vprintf`).
- **Dependencies:** `openssl/core.h`, `bio_local.h`, OpenSSL refcount primitives (`CRYPTO_NEW_REF`, `CRYPTO_UP_REF`, `CRYPTO_DOWN_REF`).
- **Integration role:** Prevents ABI-fragile direct casting between provider-facing core BIO handles and internal BIO objects.
- **Risks:** Lifetime correctness relies on balanced `BIO_up_ref`/`BIO_free` and wrapper refcount transitions.
- **Study notes:** `core_bio_new_from_new_bio()` transfers ownership of a freshly created BIO; failure path frees immediately.


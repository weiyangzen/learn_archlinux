# Research: sources/security/gnutls/lib/name_val_array.h

Source group: `group-026627-c7bedaeba85f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/lib/libgnutls.map`
- Purpose: ELF linker version script controlling exported `libgnutls` ABI symbols and symbol-version inheritance.
- Important symbols/config: Version nodes (`GNUTLS_3_4` through `GNUTLS_3_8_13`), special namespaces `GNUTLS_FIPS140_3_4` and `GNUTLS_PRIVATE_3_4`, plus `local: *;` to hide everything else.
- Dependencies: Linker/loader symbol versioning; build/release process that appends new API symbols to newest node.
- Integration role: Core ABI contract for downstream apps/packages; enables runtime compatibility and package managers to resolve minimum required GnuTLS version.
- Risks: Wrong node placement or missing symbol entry can break ABI expectations; exposing internal symbols unintentionally is security/maintenance risk.
- Study notes: Track which APIs were introduced per version node; `GNUTLS_PRIVATE_*` and FIPS nodes intentionally export non-public/internal test hooks.

### `sources/security/gnutls/lib/locks.c`
- Purpose: Implements `gnutls_global_set_mutex()` override hook for library mutex callbacks.
- Important symbols/config: Sets global function pointers `gnutls_mutex_init/deinit/lock/unlock`; ignores call if any callback is `NULL`.
- Dependencies: `gnutls_int.h`, `locks.h`, internal global mutex function pointers.
- Integration role: Lets applications replace default lock primitives early in process initialization.
- Risks: Must be called before any other GnuTLS API; runtime override in libraries can create undefined behavior and threading bugs.
- Study notes: API is deprecated/discouraged on >=3.7.3; modern deployments should prefer built-in platform locking.

### `sources/security/gnutls/lib/locks.h`
- Purpose: Declares mutex/RW-lock/once abstractions used internally by GnuTLS.
- Important symbols/config: `GNUTLS_STATIC_MUTEX`, `gnutls_static_mutex_lock/unlock`, `GNUTLS_RWLOCK`, `gnutls_rwlock_*`, `GNUTLS_ONCE`, exported callback pointers for overridable mutex ops.
- Dependencies: `glthread/lock.h`, `gnutls_int.h`, `system.h`.
- Integration role: Central lock API layer separating “replaceable” mutexes from fixed glthread static locks.
- Risks: Mixing `GNUTLS_STATIC_MUTEX` with overridable `gnutls_mutex_*` APIs is explicitly unsafe.
- Study notes: Lock/unlock macros normalize backend errors to `GNUTLS_E_LOCKING_ERROR` via `gnutls_assert_val`.

### `sources/security/gnutls/lib/mbuffers.c`
- Purpose: Segment-chain buffer implementation for protocol record/message movement with low-copy behavior.
- Important symbols/config: Head ops (`_mbuffer_head_init/clear`, enqueue/dequeue/push/pop), byte removal, allocation (`_mbuffer_alloc`, optional `_mbuffer_alloc_align16`), linearization (`_mbuffer_linearize[_align16]`).
- Dependencies: `mbuffers.h`, `errors.h`, allocator hooks (`gnutls_malloc/free`).
- Integration role: Internal transport/handshake buffering primitive, including DTLS-style record boundary handling and optional alignment-sensitive crypto paths.
- Risks: Linked-list correctness is critical; `_mbuffer_dequeue` sets `next->prev = NULL` (not previous node), so list back-links should be reviewed carefully.
- Study notes: Uses `mark` to represent consumed prefix without copying; linearization copies all active bytes into one segment only when needed.

### `sources/security/gnutls/lib/mbuffers.h`
- Purpose: Public internal header for `mbuffer_st`/`mbuffer_head_st` APIs and helpers.
- Important symbols/config: Data/header pointer helpers (`_mbuffer_get_uhead_ptr`, `_mbuffer_get_udata_ptr`), size setters/getters, consume logic, buffer↔mbuffer conversion helpers, `_mbuffer_xfree`.
- Dependencies: `gnutls_int.h`, `errors.h`, internal dynamic buffer APIs (`_gnutls_buffer_*`).
- Integration role: Shared inline utility layer used across handshake/record code for packet/header composition.
- Risks: `_mbuffer_consume` decrements `byte_length` by requested size; callers must ensure size is consistent with remaining data.
- Study notes: `ENABLE_ALIGN16` transparently switches to alignment-aware alloc/linearize variants.

### `sources/security/gnutls/lib/mem.c`
- Purpose: Defines GnuTLS global memory function pointers and memory utility routines.
- Important symbols/config: Global allocators (`gnutls_malloc/free/realloc/calloc/strdup`, `gnutls_secure_malloc`), `gnutls_realloc_fast`, `_gnutls_reallocarray[_fast]`, `_gnutls_mem_is_zero`.
- Dependencies: `xalloc-oversized.h` for overflow-safe multiply, `num.h`, `errors.h`.
- Integration role: Central allocation indirection used across the library and callback-facing ABI.
- Risks: `gnutls_realloc_fast` frees input on failure (ownership semantics differ from plain `realloc`); callers must not reuse old pointer after failure.
- Study notes: `_gnutls_mem_is_zero` is constant-pattern (OR reduction) and intended to avoid timing leaks for zero checks.

### `sources/security/gnutls/lib/mem.h`
- Purpose: Memory utility declarations/macros for secure cleanup, sanitizer tooling, and pointer-transfer idioms.
- Important symbols/config: zeroization macros (`zeroize_key`), ASAN/Valgrind mark helpers, `_gnutls_take_pointer` with type-safe macro rewrite, realloc helpers.
- Dependencies: optional ASAN/Valgrind headers, `attribute.h`.
- Integration role: Cross-cutting safety helpers for crypto-sensitive buffers and ownership transfer.
- Risks: `_gnutls_take_pointer` assumes pointer-to-pointer argument; misuse can silently corrupt state.
- Study notes: `zrelease_mpi_key` combines clear + release for MPI key material.

### `sources/security/gnutls/lib/mpi.c`
- Purpose: High-level MPI/bigint helpers, especially ASN.1 integer marshaling and random modulo generation.
- Important symbols/config: `_gnutls_mpi_random_modp`, init/scan helpers (BE/LE/non-zero), dprint helpers (plain/lz/le), X.509 integer read/write wrappers with flags (`OVERWRITE`, `LE`, `LZ`).
- Dependencies: MPI backend interface via `mpi.h`, RNG (`gnutls_rnd`), libtasn1, X.509 internals, secure zeroization macro.
- Integration role: Bridge between crypto math backend and certificate/signature ASN.1 encoding paths.
- Risks: Sensitive temporary buffers must be overwritten when key flags are set; incorrect flag use can leak key bytes.
- Study notes: Uses two-pass size query/allocate/print pattern; reading key ints supports little-endian variants for specific formats.

### `sources/security/gnutls/lib/mpi.h`
- Purpose: MPI abstraction layer mapping generic bigint operations to active crypto backend.
- Important symbols/config: `_gnutls_mpi_ops` function table, macro aliases for init/scan/print/arithmetic, `_gnutls_mpi_release` inline nulling helper.
- Dependencies: `crypto-backend.h`, `gnutls_int.h`.
- Integration role: Decouples higher-level code from specific bigint implementation.
- Risks: Backend must fully populate function table; missing ops would fail at runtime.
- Study notes: Print/scan formats explicitly encode endian/sign conventions (`USG`, `STD`, `ULE`).

### `sources/security/gnutls/lib/name_val_array.h`
- Purpose: Tiny linked-list container for name/value string pairs.
- Important symbols/config: `name_val_array_st`, `_name_val_array_append`, `_name_val_array_value`, `_name_val_array_clear`.
- Dependencies: `gnutls_malloc/free`, `memcmp/strlen/memcpy`.
- Integration role: Lightweight metadata map for internal parsing/config tasks without heavier hash map infra.
- Risks: O(n) lookup and append; duplicate names return first match only.
- Study notes: Node stores struct + name + value in one allocation for locality and simple cleanup.

### `sources/security/gnutls/lib/num.h`
- Purpose: Endianness-safe fixed-width integer read/write/conversion utilities.
- Important symbols/config: `_gnutls_read/write_uint{16,24,32,64}`, `_gnutls_conv_uint{16,32}`, `WORDS_BIGENDIAN` handling with `bswap_*`.
- Dependencies: `byteswap.h`, `minmax.h`, `gnutls_int.h`.
- Integration role: Canonical numeric marshaling for protocol wire encoding/decoding.
- Risks: Callers must provide buffers of sufficient size (e.g., uint24 requires >=3 bytes).
- Study notes: Uses `memcpy` to avoid unaligned load/store UB.

### `sources/security/gnutls/lib/ocsp-api.c`
- Purpose: OCSP status-request API for TLS stapling retrieval, loading, association, and status checks.
- Important symbols/config: `gnutls_ocsp_status_request_get[2]`, per-credential OCSP callbacks (`*_function`, `*_function2`), file/memory loaders (`*_file2`, `*_mem`), expiration query, `GNUTLS_CERTIFICATE_SKIP_OCSP_RESPONSE_CHECK`.
- Dependencies: Certificate auth internals, handshake version logic, OCSP parser (`x509/ocsp.h`), PEM decode, `memmem`; compiled only with `ENABLE_OCSP`.
- Integration role: Server-side stapling configuration and client/server retrieval of stapled responses post-handshake.
- Risks: TLS version/entity constraints (server-side retrieval mainly TLS1.3 path), index bounds, stale/expired response handling, mismatch with cert chain.
- Study notes: PEM mode supports multiple concatenated OCSP responses; DER mode supports strict response-to-cert matching unless skip-check flag is set.

### `sources/security/gnutls/lib/openpgp_compat.c`
- Purpose: ABI-compatibility stubs for legacy OpenPGP APIs when feature is not implemented.
- Important symbols/config: Many `gnutls_openpgp_*`, `gnutls_certificate_set_openpgp_*`, `gnutls_pubkey/privkey_*openpgp*` return `GNUTLS_E_UNIMPLEMENTED_FEATURE` (or neutral defaults).
- Dependencies: Public OpenPGP/abstract headers for symbol signatures.
- Integration role: Preserves exported API/ABI contract without functional OpenPGP backend.
- Risks: Callers may assume runtime support if they only check symbol presence; must handle `UNIMPLEMENTED` paths.
- Study notes: Some void APIs are explicit no-ops; some getters return sentinel values (`GNUTLS_PK_UNKNOWN`, `(time_t)-1`).

### `sources/security/gnutls/lib/pathbuf.c`
- Purpose: Safe dynamic path builder with small-buffer optimization.
- Important symbols/config: `_gnutls_pathbuf_init/append/truncate/deinit`, internal `pathbuf_reserve`, overflow checks via `INT_ADD_OVERFLOW`.
- Dependencies: `pathbuf.h`, `intprops.h`, allocator hooks.
- Integration role: Internal helper for constructing filesystem paths/URIs without repeated ad hoc string logic.
- Risks: Always appends `"/"` blindly; callers must ensure component format assumptions.
- Study notes: Starts in fixed stack buffer (`base`), upgrades to heap only when capacity exceeded.

### `sources/security/gnutls/lib/pathbuf.h`
- Purpose: Declares path buffer struct and API.
- Important symbols/config: `GNUTLS_PATH_MAX` fallback to 1024, `gnutls_pathbuf_st` fields (`base`, `ptr`, `len`, `cap`).
- Dependencies: `pathmax.h`.
- Integration role: Shared contract for modules that need bounded then growable path assembly.
- Risks: `len` excludes NUL while `cap` includes NUL; misuse can cause off-by-one bugs.
- Study notes: `ptr` is API-visible but ownership/lifetime managed by init/deinit functions.

### `sources/security/gnutls/lib/pcert.c`
- Purpose: Conversion/import/export helpers around `gnutls_pcert_st` (X.509 and raw public key).
- Important symbols/config: `gnutls_pcert_import_x509[_raw|_list]`, `gnutls_pcert_list_import_x509_raw/file`, rawpk imports (`*_rawpk*`), `gnutls_pcert_export_x509`, `gnutls_pcert_deinit`, `_gnutls_get_auth_info_pcert`.
- Dependencies: X.509 APIs, cert chain sorting helpers, file/URL loaders, base64 decoder for PEM PK.
- Integration role: Normalizes peer/local certificate representations used by handshake/auth subsystems.
- Risks: Partial-import cleanup paths must be correct; API requires caller-provided array sizing and proper deinit discipline.
- Study notes: Raw public-key path stores DER payload for RFC7250 Certificate message compatibility.

### `sources/security/gnutls/lib/pin.c`
- Purpose: Global and per-operation PIN callback plumbing for PKCS#11/TPM flows.
- Important symbols/config: global callback state (`_gnutls_pin_func`, `_gnutls_pin_data`), setters/getter, `_gnutls_retrieve_pin` fallback order.
- Dependencies: PKCS#11 public header, `pin.h`, `errors.h`.
- Integration role: Shared credential prompt mechanism used by token/private-key loading operations.
- Risks: Global mutable callback state can be race-prone in multi-threaded/multi-tenant processes.
- Study notes: Retrieval preference is per-object `pin_info->cb` first, then global callback, else `GNUTLS_E_PKCS11_PIN_ERROR`.

### `sources/security/gnutls/lib/pin.h`
- Purpose: Internal declarations for PIN callback globals and retrieval helper.
- Important symbols/config: extern globals and `_gnutls_retrieve_pin` prototype.
- Dependencies: relies on types from broader GnuTLS headers included by users.
- Integration role: Thin linkage surface for modules needing PIN retrieval.
- Risks: Header itself has no synchronization; correctness depends on caller/context discipline.
- Study notes: Centralizes callback signature usage to keep token code paths consistent.

### `sources/security/gnutls/lib/pk.c`
- Purpose: Core public-key utility layer: signature value encoding/decoding, PK parameter handling, hash preparation for signing.
- Important symbols/config: DER/BER RS helpers (`gnutls_encode/decode_rs_value`), GOST RS helpers, digest-info encode/decode for RSA PKCS#1 v1.5, PK param copy/init/clear/release, raw parameter extractors for RSA/DSA/ECC/GOST, RSA-PSS salt sizing.
- Dependencies: ASN.1 (`libtasn1`), MPI layer, X.509 internals, hash metadata, RNG/debug/global/FIPS state helpers.
- Integration role: Shared glue between high-level sign/verify APIs and backend crypto engines/key structures.
- Risks: Sensitive material lifecycle is complex (`clear` vs `release` semantics); wrong conversion/format flags can break interoperability or security constraints.
- Study notes: `pk_prepare_hash` enforces FIPS signaling for non-approved RSA hash choices and wraps digest into ASN.1 `DigestInfo` only for classic RSA.

### `sources/security/gnutls/lib/pk.h`
- Purpose: Public-key internal interface header and backend-dispatch macro layer.
- Important symbols/config: Backend call macros (`_gnutls_pk_encrypt/sign/verify/derive/...`), `_gnutls_pk_fixup`, raw param export APIs, hash prep helpers, RS/GOST encode/decode prototypes.
- Dependencies: `crypto-backend.h`.
- Integration role: Single indirection point for selected PK backend implementation and shared PK utilities.
- Risks: Heavy macro dispatch obscures control flow and type checking; backend contract mismatches can surface late.
- Study notes: Supports modern primitives too (`encaps/decaps`, TLS1.3 derive flags), indicating abstraction has been extended beyond classic RSA/DSA/ECC.


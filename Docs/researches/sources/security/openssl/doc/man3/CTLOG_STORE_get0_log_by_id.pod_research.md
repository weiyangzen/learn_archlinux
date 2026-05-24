# Research: sources/security/openssl/doc/man3/CTLOG_STORE_get0_log_by_id.pod

Source group: `group-026987-b79056693712`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/doc/man3/BIO_s_dgram_pair.pod`
- **Purpose:** Documents datagram-pair BIOs: in-memory paired endpoints with datagram (message-boundary) semantics, metadata (src/dst addr), and optional capability negotiation.
- **Key symbols/config:** `BIO_s_dgram_pair`, `BIO_new_bio_dgram_pair`, `BIO_dgram_set_no_trunc`, `BIO_dgram_set_caps/get_caps/get_effective_caps`, `BIO_dgram_set_mtu/get_mtu`, `BIO_dgram_set0_local_addr`; caps like `BIO_DGRAM_CAP_HANDLES_*` and `BIO_DGRAM_CAP_PROVIDES_*`.
- **Dependencies:** Ties to `BIO_read/write`, `BIO_sendmmsg/recvmmsg`, `BIO_ctrl_pending`, `BIO_get_write_guarantee`, local-address APIs, `BIO_ADDR`.
- **Integration role:** Useful adapter when app wants strict control of datagram I/O while libssl uses BIO interface; supports negotiated addr-handling behavior between producer/consumer sides.
- **Risks/footguns:** Limited thread-safety (only specific calls are safe concurrently); zero-length datagrams unsupported; truncation default can silently lose data; metadata overhead reduces effective buffer; capability mismatch causes hard failures.
- **Study notes:** Understand “effective caps” are peer-advertised; MTU is informational except for write-guarantee behavior; freeing one side disconnects pair.

### `sources/security/openssl/doc/man3/BIO_s_fd.pod`
- **Purpose:** File-descriptor BIO wrapper around platform `read()/write()` style calls.
- **Key symbols/config:** `BIO_s_fd`, `BIO_new_fd`, `BIO_set_fd`, `BIO_get_fd`, close flag semantics.
- **Dependencies:** Descriptor behavior (blocking/nonblocking) governs retry semantics; uses `BIO_should_retry` patterns.
- **Integration role:** Bridge generic BIO chain to raw fd I/O (non-socket).
- **Risks/footguns:** Not for socket I/O portability; `BIO_gets` unsupported; close flag may close externally owned fd.
- **Study notes:** `BIO_set_fd`/`BIO_get_fd` are macros; seek/reset/tell delegate to `lseek`.

### `sources/security/openssl/doc/man3/BIO_s_file.pod`
- **Purpose:** FILE* stream BIO wrapper (`stdio` source/sink BIO).
- **Key symbols/config:** `BIO_s_file`, `BIO_new_file`, `BIO_new_fp`, `BIO_set_fp/get_fp`, `BIO_*_filename`.
- **Dependencies:** Mirrors `fseek`, `fflush`, `feof`, `fclose`; Windows UTF-8 filename note.
- **Integration role:** Easy way to attach file/stdio streams into BIO pipelines.
- **Risks/footguns:** Return-value conventions differ from many BIOs (`BIO_seek`/`BIO_reset` map to `fseek` style); wrong close flag can close `stdin/stdout/stderr`.
- **Study notes:** Use `BIO_NOCLOSE` for standard streams; stdio quirks propagate through BIO.

### `sources/security/openssl/doc/man3/BIO_s_mem.pod`
- **Purpose:** Memory-backed BIOs (regular, secure-heap, datagram-memory variants).
- **Key symbols/config:** `BIO_s_mem`, `BIO_s_secmem`, `BIO_s_dgram_mem`, `BIO_new_mem_buf`, `BIO_set_mem_eof_return`, `BIO_get_mem_data/ptr`, `BIO_set_mem_buf`.
- **Dependencies:** `BUF_MEM`, retry flags, dgram send/recv APIs for dgram variant.
- **Integration role:** Core for in-memory staging, test harnesses, serialization/deserialization, and dgram simulation.
- **Risks/footguns:** Mode switching RW↔RO mostly unsupported; `BIO_set_mem_buf` on secmem/dgram is undefined; ownership/orphaning patterns (`BIO_NOCLOSE`) are easy to misuse; partial-read+write pattern can be slow.
- **Study notes:** Dgram mem enforces message boundaries and drops remainder on undersized reads; zero-length datagrams rejected.

### `sources/security/openssl/doc/man3/BIO_s_null.pod`
- **Purpose:** Sink BIO that discards writes and returns EOF on reads.
- **Key symbols/config:** `BIO_s_null`.
- **Dependencies:** Used as terminal sink in BIO chains.
- **Integration role:** Useful when only filter side-effects are needed (e.g., digest filter).
- **Risks/footguns:** Silent data discard by design.
- **Study notes:** Equivalent operationally to `/dev/null` behavior in BIO graph.

### `sources/security/openssl/doc/man3/BIO_s_socket.pod`
- **Purpose:** Socket BIO wrapper for platform socket APIs.
- **Key symbols/config:** `BIO_s_socket`, `BIO_new_socket`, `BIO_set_send_flags`.
- **Dependencies:** Socket semantics + fd BIO overlap; send flags (e.g., `MSG_NOSIGNAL`) are platform-dependent.
- **Integration role:** Standard BIO endpoint for network sockets in portable OpenSSL code.
- **Risks/footguns:** Mixing fd BIO and socket BIO is non-portable (notably Windows); close flag triggers shutdown/close.
- **Study notes:** `BIO_set_send_flags` added in OpenSSL 4.0.

### `sources/security/openssl/doc/man3/BIO_sendmmsg.pod`
- **Purpose:** Multi-message datagram send/recv BIO APIs plus local-address capability controls.
- **Key symbols/config:** `BIO_sendmmsg`, `BIO_recvmmsg`, `BIO_MSG`, `BIO_dgram_set/get_local_addr_enable`, `BIO_dgram_get_local_addr_cap`, `BIO_err_is_non_fatal`.
- **Dependencies:** Datagram-capable BIO methods, `BIO_ADDR`, OpenSSL error queue (`ERR_LIB_BIO`/`ERR_LIB_SYS`).
- **Integration role:** High-throughput/message-batch I/O abstraction portable across BIO implementations.
- **Risks/footguns:** `stride` must be `sizeof(BIO_MSG)` and structs zero-init; local addr may be unavailable/cleared on some OSes; retry flags are not used here, caller must inspect return + error code.
- **Study notes:** API contract requires implementers to raise an error whenever returning failure.

### `sources/security/openssl/doc/man3/BIO_set_callback.pod`
- **Purpose:** BIO operation callback hooks for tracing/behavior override.
- **Key symbols/config:** `BIO_set/get_callback_ex`, legacy `BIO_set/get_callback` (deprecated), `BIO_set/get_callback_arg`, `BIO_debug_callback_ex`.
- **Dependencies:** Oper codes (`BIO_CB_*`) including sendmmsg/recvmmsg callback args (`BIO_MMSG_CB_ARGS`).
- **Integration role:** Diagnostics and interception layer for BIO activity.
- **Risks/footguns:** Callback return value can alter operation outcome; legacy callbacks deprecated since 3.0.
- **Study notes:** `_ex` callbacks take `processed` size and are preferred.

### `sources/security/openssl/doc/man3/BIO_set_flags.pod`
- **Purpose:** Low-level APIs/macros to manipulate BIO internal/retry flags.
- **Key symbols/config:** `BIO_set/clear/test/get_flags`, retry helpers (`BIO_set_retry_*`, `BIO_clear_retry_flags`, `BIO_get_retry_flags`), flags like `BIO_FLAGS_SHOULD_RETRY`, `BIO_FLAGS_MEM_RDONLY`.
- **Dependencies:** Interacts with `BIO_should_retry` macro family.
- **Integration role:** Mainly for BIO implementers and chain-forwarding logic.
- **Risks/footguns:** Type-specific flags are undefined on wrong BIO kinds; not thread-safe.
- **Study notes:** Most apps should use higher-level retry macros, not direct bit-twiddling.

### `sources/security/openssl/doc/man3/BIO_should_retry.pod`
- **Purpose:** Standard retry-condition interpretation after failed BIO I/O.
- **Key symbols/config:** `BIO_should_read/write/io_special/retry`, `BIO_retry_type`, `BIO_get_retry_BIO/reason`, `BIO_set_retry_reason`.
- **Dependencies:** Depends on BIO retry flags and BIO-specific behavior.
- **Integration role:** Core event-loop/nonblocking integration contract.
- **Risks/footguns:** Retry=false meaning is BIO-type-specific (EOF vs close vs error); SSL BIO can request retry even on blocking transports.
- **Study notes:** Macros for most calls; special reason codes require BIO-specific handling.

### `sources/security/openssl/doc/man3/BIO_socket_wait.pod`
- **Purpose:** Utility wait/retry helpers for connect/readiness.
- **Key symbols/config:** `BIO_socket_wait`, `BIO_wait`, `BIO_do_connect_retry`.
- **Dependencies:** Socket/polling capabilities; `BIO_do_connect`.
- **Integration role:** Simple timeout/retry orchestration for nonblocking connect workflows.
- **Risks/footguns:** `timeout` and `nap_milliseconds` semantics differ for 0/<0/>0; may clear error queue indirectly.
- **Study notes:** Return tri-state: `1` success, `0` timeout, `-1` error.

### `sources/security/openssl/doc/man3/BN_BLINDING_new.pod`
- **Purpose:** BIGNUM blinding primitives to mitigate side-channel leakage in modular arithmetic (e.g., RSA private ops).
- **Key symbols/config:** `BN_BLINDING_new/free/update/convert/invert(_ex)`, thread ownership/lock APIs, flags `BN_BLINDING_NO_UPDATE`, `BN_BLINDING_NO_RECREATE`, `BN_BLINDING_create_param`.
- **Dependencies:** `BN_CTX`, optional custom mod-exp callback + `BN_MONT_CTX`.
- **Integration role:** Internal/private-key operation hardening mechanism.
- **Risks/footguns:** Mismanaging thread ownership/locking can corrupt shared blinding state; disabling update/recreate weakens protections.
- **Study notes:** `_ex` variants allow per-call inverse sharing (`r`) for threaded/shared RSA usage.

### `sources/security/openssl/doc/man3/BN_CTX_new.pod`
- **Purpose:** Allocate/free BN temporary-variable contexts.
- **Key symbols/config:** `BN_CTX_new_ex/new`, secure variants `BN_CTX_secure_new_ex/secure_new`, `BN_CTX_free`.
- **Dependencies:** `OSSL_LIB_CTX`; secure heap for secure variants.
- **Integration role:** Essential scratch allocator for most BN operations.
- **Risks/footguns:** One `BN_CTX` must not be shared across threads; must pair `BN_CTX_start/end` before free in typical workflows.
- **Study notes:** `BN_CTX_init` removed (1.1.0).

### `sources/security/openssl/doc/man3/BN_CTX_start.pod`
- **Purpose:** Scoped acquisition of temporary `BIGNUM*` from `BN_CTX`.
- **Key symbols/config:** `BN_CTX_start`, repeated `BN_CTX_get`, `BN_CTX_end`.
- **Dependencies:** Requires valid `BN_CTX`.
- **Integration role:** Performance and memory discipline pattern in BN-heavy routines.
- **Risks/footguns:** `BN_CTX_get` calls must occur before other ctx-using calls; pointers invalid after `BN_CTX_end`.
- **Study notes:** After first `BN_CTX_get` failure, subsequent gets also fail; check the last one.

### `sources/security/openssl/doc/man3/BN_add.pod`
- **Purpose:** Core big-integer arithmetic/modular operations.
- **Key symbols/config:** `BN_add/sub/mul/sqr/div/mod/nnmod/mod_*`, `BN_mod_exp`, `BN_mod_sqrt`, `BN_gcd`.
- **Dependencies:** `BN_CTX` required for many operations.
- **Integration role:** Foundation layer for asymmetric crypto math.
- **Risks/footguns:** Modulus/output aliasing forbidden in modular funcs; `BN_mod_exp` const-time warning for even modulus + `BN_FLG_CONSTTIME`; `BN_mod_sqrt` assumes prime modulus.
- **Study notes:** Many ops permit `r` aliasing inputs; always check return code.

### `sources/security/openssl/doc/man3/BN_add_word.pod`
- **Purpose:** Fast BN arithmetic with machine-word operands.
- **Key symbols/config:** `BN_add_word`, `BN_sub_word`, `BN_mul_word`, `BN_div_word`, `BN_mod_word`.
- **Dependencies:** `BN_ULONG`.
- **Integration role:** Efficient helper ops in keygen/math loops.
- **Risks/footguns:** `w` must be nonzero for div/mod; error signaling for `BN_mod_word`/`BN_div_word` is `(BN_ULONG)-1` and can collide with legitimate value.
- **Study notes:** Prefer these over general BN ops when one operand is word-sized.

### `sources/security/openssl/doc/man3/BN_bn2bin.pod`
- **Purpose:** BN binary/text/mpi conversion APIs (signed/unsigned, endian/native).
- **Key symbols/config:** `BN_bn2bin(pad)`, `BN_signed_*`, `BN_bin2bn`, `BN_(le|native)bin*`, `BN_bn2hex/dec`, `BN_hex2bn/dec2bn`, `BN_bn2mpi/mpi2bn`.
- **Dependencies:** Buffer sizing by `BN_num_bytes`, memory ownership via `OPENSSL_free`.
- **Integration role:** Serialization boundary for protocol, ASN.1, storage, debugging.
- **Risks/footguns:** Output buffer size requirements strict; `BN_bin2bn`/`BN_bn2bin` pointers must be non-NULL; signed encoding may require extra byte.
- **Study notes:** `BN_hex2bn/BN_dec2bn` can parse prefixes of input and report consumed length.

### `sources/security/openssl/doc/man3/BN_cmp.pod`
- **Purpose:** BN comparison/test helpers including coprimality test.
- **Key symbols/config:** `BN_cmp`, `BN_ucmp`, `BN_is_zero/one/word/abs_is_word/is_odd`, `BN_are_coprime`.
- **Dependencies:** `BN_are_coprime` uses `BN_CTX`.
- **Integration role:** Validation/branching logic across BN algorithms.
- **Risks/footguns:** `BN_are_coprime` requires non-NULL args and context.
- **Study notes:** Predicate functions became real functions (not macros) from 1.1.0; `BN_are_coprime` added 3.1.

### `sources/security/openssl/doc/man3/BN_copy.pod`
- **Purpose:** BN deep copy/dup and restricted shallow temporary flag overlay.
- **Key symbols/config:** `BN_copy`, `BN_dup`, `BN_with_flags`.
- **Dependencies:** `BN_with_flags` shares internal state with source BN.
- **Integration role:** Safe copies for manipulation; const-time flag overlay in advanced internals.
- **Risks/footguns:** `BN_with_flags` is dangerous: read-only use only, short lifetime, must free before source reuse.
- **Study notes:** Prefer `BN_dup`/`BN_copy`; avoid `BN_with_flags` unless constraints are strictly met.

### `sources/security/openssl/doc/man3/BN_generate_prime.pod`
- **Purpose:** Prime generation and primality testing APIs + callback framework.
- **Key symbols/config:** `BN_generate_prime_ex2/ex`, `BN_check_prime`, deprecated `BN_is_prime*_ex`, `BN_GENCB_*`.
- **Dependencies:** RNG seeding/health, `BN_CTX`, optional congruence constraints (`add/rem`), callbacks.
- **Integration role:** Key generation and parameter generation for RSA/DH/DSA-like workflows.
- **Risks/footguns:** Deprecated APIs still present; trial-division toggles affect performance; callback misuse can interrupt generation.
- **Study notes:** Error bounds and round counts are documented explicitly; `BN_generate_prime_ex2` requires non-NULL `BN_CTX`.

### `sources/security/openssl/doc/man3/BN_mod_exp_mont.pod`
- **Purpose:** Montgomery modular exponentiation, including const-time variants.
- **Key symbols/config:** `BN_mod_exp_mont`, `BN_mod_exp_mont_consttime`, `BN_mod_exp_mont_consttime_x2`.
- **Dependencies:** `BN_MONT_CTX`, `BN_CTX`, const-time flags.
- **Integration role:** Performance-critical exponentiation core for RSA/DH-like operations.
- **Risks/footguns:** Using non-const-time path with secret exponents leaks timing patterns; x2 optimization only in specific modulus-size scenarios.
- **Study notes:** `BN_mod_exp_mont` auto-switches to const-time variant when const-time flags are set.

### `sources/security/openssl/doc/man3/BN_mod_inverse.pod`
- **Purpose:** Compute modular inverse.
- **Key symbols/config:** `BN_mod_inverse`.
- **Dependencies:** `BN_CTX`.
- **Integration role:** Used in key math (CRT params, EC/DSA-like operations).
- **Risks/footguns:** Output must not alias modulus `n`; inverse exists only if inputs are coprime.
- **Study notes:** Returns new BN if `r==NULL`.

### `sources/security/openssl/doc/man3/BN_mod_mul_montgomery.pod`
- **Purpose:** Montgomery context lifecycle + mul/to/from Montgomery form.
- **Key symbols/config:** `BN_MONT_CTX_new/free/set/copy`, `BN_mod_mul_montgomery`, `BN_to_montgomery`, `BN_from_montgomery`.
- **Dependencies:** Modulus precomputation in `BN_MONT_CTX`, `BN_CTX`.
- **Integration role:** Repeated modular multiplications with fixed modulus.
- **Risks/footguns:** Inputs should already be reduced mod `m`; `BN_to_montgomery` requires nonnegative input < modulus.
- **Study notes:** Useful when many operations share same modulus.

### `sources/security/openssl/doc/man3/BN_mod_mul_reciprocal.pod`
- **Purpose:** Reciprocal-based modular multiplication/division context.
- **Key symbols/config:** `BN_RECP_CTX_new/free/set`, `BN_div_recp`, `BN_mod_mul_reciprocal`.
- **Dependencies:** `BN_CTX`.
- **Integration role:** Alternative repeated-modulus optimization path.
- **Risks/footguns:** `BN_RECP_CTX` is not thread-shareable.
- **Study notes:** Legacy-style optimization; Montgomery is often preferred in modern codepaths.

### `sources/security/openssl/doc/man3/BN_new.pod`
- **Purpose:** BN allocation and secure-clearing/free APIs.
- **Key symbols/config:** `BN_new`, `BN_secure_new`, `BN_clear`, `BN_free`, `BN_clear_free`.
- **Dependencies:** Secure heap for secure variants.
- **Integration role:** Lifecycle base for all BN usage.
- **Risks/footguns:** Missing clear on sensitive material leaks remnants; must pair ownership correctly.
- **Study notes:** `BN_init` removed since 1.1.0.

### `sources/security/openssl/doc/man3/BN_num_bytes.pod`
- **Purpose:** Size/introspection helpers for BN bit/byte length.
- **Key symbols/config:** `BN_num_bytes`, `BN_num_bits`, `BN_num_bits_word`.
- **Dependencies:** None beyond BN representation.
- **Integration role:** Buffer sizing and key-size estimation.
- **Risks/footguns:** Significant bits may be below nominal key size; don’t infer protocol key size from one component blindly.
- **Study notes:** `BN_num_bytes` is a macro.

### `sources/security/openssl/doc/man3/BN_rand.pod`
- **Purpose:** BN random generation (public/private, range-based, context-aware).
- **Key symbols/config:** `BN_rand_ex/rand`, `BN_priv_rand_ex/priv_rand`, `BN_rand_range_ex/range`, `BN_priv_rand_range_ex`, deprecated pseudo-rand APIs.
- **Dependencies:** OpenSSL CSPRNG and libctx RNG configuration.
- **Integration role:** Nonce/key parameter generation.
- **Risks/footguns:** Must check return values; top/bottom constraints can make invalid parameter combos.
- **Study notes:** `priv_*` mirrors `RAND_priv_bytes` semantics for sensitive randomness.

### `sources/security/openssl/doc/man3/BN_security_bits.pod`
- **Purpose:** Map key parameters to estimated security bits (NIST SP800-57 style) for IFC/FFC.
- **Key symbols/config:** `BN_security_bits(L, N)`.
- **Dependencies:** Algorithm family assumptions (RSA-like uses `L`; DH/DSA-like uses `L,N`).
- **Integration role:** Policy/compliance checks.
- **Risks/footguns:** Does not cover ECC or symmetric algorithms.
- **Study notes:** Use dedicated `*_security_bits` helpers for concrete key types where available.

### `sources/security/openssl/doc/man3/BN_set_bit.pod`
- **Purpose:** BN bit-level edits/tests and shifts.
- **Key symbols/config:** `BN_set/clear_bit`, `BN_is_bit_set`, `BN_mask_bits`, `BN_lshift/rshift` and `*1` variants.
- **Dependencies:** BN internal word representation.
- **Integration role:** Low-level arithmetic and key construction utilities.
- **Risks/footguns:** Negative shift counts invalid; `BN_mask_bits` can report error due to representation-shorter-than-n case (documented as ignorable).
- **Study notes:** Shift ops allow in-place `r==a`.

### `sources/security/openssl/doc/man3/BN_swap.pod`
- **Purpose:** Swap two BN values.
- **Key symbols/config:** `BN_swap`.
- **Dependencies:** None.
- **Integration role:** Efficient state exchange in algorithms.
- **Risks/footguns:** None documented beyond normal pointer validity.
- **Study notes:** In-place value exchange without temp allocation.

### `sources/security/openssl/doc/man3/BN_zero.pod`
- **Purpose:** Assignment/value helpers for BN (`0`, `1`, word).
- **Key symbols/config:** `BN_zero`, `BN_one`, `BN_value_one`, `BN_set_word`, `BN_get_word`.
- **Dependencies:** `BN_ULONG`.
- **Integration role:** Common initialization/comparison helpers.
- **Risks/footguns:** `BN_get_word` error value collides with legitimate all-bits-set value.
- **Study notes:** `BN_zero` is macro and no return value in modern versions.

### `sources/security/openssl/doc/man3/BUF_MEM_new.pod`
- **Purpose:** Dynamic byte-buffer struct helpers used widely (notably memory BIO).
- **Key symbols/config:** `BUF_MEM_new/new_ex/free/grow/grow_clean`, `BUF_reverse`, `BUF_MEM_FLAG_SECURE`.
- **Dependencies:** Optional secure heap.
- **Integration role:** Underlying buffer primitive for BIO and internal plumbing.
- **Risks/footguns:** Must size for compression expansion cases; ownership discipline on buffers.
- **Study notes:** `grow_clean` zeroes freed/new regions; free zeroes data before release.

### `sources/security/openssl/doc/man3/CMAC_CTX.pod`
- **Purpose:** Legacy low-level CMAC API documentation (deprecated).
- **Key symbols/config:** `CMAC_CTX_*`, `CMAC_Init/Update/Final/resume`.
- **Dependencies:** EVP cipher context internals.
- **Integration role:** Backward compatibility only; replacement is `EVP_MAC`.
- **Risks/footguns:** Deprecated since 3.0; `CMAC_Init` requires `impl == NULL`.
- **Study notes:** Prefer `EVP_MAC_*` or `EVP_Q_mac` for new code.

### `sources/security/openssl/doc/man3/CMS_EncryptedData_decrypt.pod`
- **Purpose:** Decrypt CMS `EncryptedData`; also `CMS_EnvelopedData_decrypt`.
- **Key symbols/config:** `CMS_EncryptedData_decrypt`, `CMS_EnvelopedData_decrypt`, `CMS_TEXT` flag.
- **Dependencies:** CMS object types, cipher/provider fetch via `libctx/propq`.
- **Integration role:** Content extraction from CMS encrypted containers.
- **Risks/footguns:** AEAD ciphers not supported for `EncryptedData`; detached-content handling edge case.
- **Study notes:** `CMS_EnvelopedData_decrypt` (added 3.2) returns BIO with decrypted content.

### `sources/security/openssl/doc/man3/CMS_EncryptedData_encrypt.pod`
- **Purpose:** Build CMS `EncryptedData` objects.
- **Key symbols/config:** `CMS_EncryptedData_encrypt_ex/encrypt`, flags `CMS_DETACHED|CMS_STREAM|CMS_PARTIAL`.
- **Dependencies:** Cipher must support ASN.1 parameter encoding; provider fetch via `libctx/propq`.
- **Integration role:** Symmetric-key CMS wrapping workflow.
- **Risks/footguns:** AEAD algorithms unsupported; partial/stream objects must be finalized properly.
- **Study notes:** `_ex` variant introduced in 3.0.

### `sources/security/openssl/doc/man3/CMS_EncryptedData_set1_key.pod`
- **Purpose:** Set cipher and symmetric key on CMS `EncryptedData`.
- **Key symbols/config:** `CMS_EncryptedData_set1_key`.
- **Dependencies:** `CMS_ContentInfo` of EncryptedData type; non-AEAD cipher.
- **Integration role:** Explicit key assignment when constructing/manipulating EncryptedData.
- **Risks/footguns:** Wrong content type/cipher class leads to failure.
- **Study notes:** Copies key material internally (`set1` semantics).

### `sources/security/openssl/doc/man3/CMS_EnvelopedData_create.pod`
- **Purpose:** Create CMS `EnvelopedData` / `AuthEnvelopedData` skeletons.
- **Key symbols/config:** `CMS_EnvelopedData_create_ex/create`, `CMS_AuthEnvelopedData_create_ex/create`.
- **Dependencies:** Cipher ASN.1 params; AEAD support currently AES-GCM variants for AuthEnvelopedData.
- **Integration role:** Lower-level constructor before adding recipients and finalizing.
- **Risks/footguns:** Must finalize (`CMS_final`) and free; API usually superseded by higher-level `CMS_encrypt`.
- **Study notes:** AuthEnvelopedData creators added in 3.5.

### `sources/security/openssl/doc/man3/CMS_add0_cert.pod`
- **Purpose:** Add/retrieve certificates and CRLs in CMS structures.
- **Key symbols/config:** `CMS_add0/add1_cert`, `CMS_get1_certs`, `CMS_add0/add1_crl`, `CMS_get1_crls`.
- **Dependencies:** CMS type must be signed/enveloped/authEnveloped; ownership differs (`add0` vs `add1`).
- **Integration role:** Populate cert/CRL metadata for signing, verifying, originator info.
- **Risks/footguns:** Ownership mistakes can double-free/leak; invalid CMS type errors.
- **Study notes:** Since 3.2, duplicate cert additions are ignored (no error).

### `sources/security/openssl/doc/man3/CMS_add1_recipient_cert.pod`
- **Purpose:** Add recipients to enveloped CMS (certificate-based, key-based, agreement).
- **Key symbols/config:** `CMS_add1_recipient`, `CMS_add1_recipient_cert`, `CMS_add0_recipient_key`.
- **Dependencies:** Typically requires `CMS_encrypt(..., CMS_PARTIAL)` result; wrapping NIDs mostly AES wrap families.
- **Integration role:** Fine-grained recipient modeling beyond one-shot `CMS_encrypt`.
- **Risks/footguns:** `CMS_USE_KEYID` requires SKID extension on all recipients; algorithm/keylen mismatch failures.
- **Study notes:** Supports KEKRecipientInfo and KEMRecipientInfo paths in partial workflow.

### `sources/security/openssl/doc/man3/CMS_add1_signer.pod`
- **Purpose:** Add signer(s) to CMS SignedData and finalize signer info.
- **Key symbols/config:** `CMS_add1_signer`, `CMS_SignerInfo_sign`, flags (`CMS_REUSE_DIGEST`, `CMS_PARTIAL`, `CMS_NOCERTS`, `CMS_NOATTR`, etc.).
- **Dependencies:** Requires partial/re-signing context; digest/key algorithm compatibility.
- **Integration role:** Multi-signer/custom-attribute workflows beyond simple `CMS_sign`.
- **Risks/footguns:** `CMS_REUSE_DIGEST` strict matching; Ed448 limitation with signedAttributes; keyid mode needs SKID.
- **Study notes:** Hash-less schemes may ignore `md` depending on attributes/scheme rules.

### `sources/security/openssl/doc/man3/CMS_compress.pod`
- **Purpose:** Create CMS `CompressedData`.
- **Key symbols/config:** `CMS_compress`, flags `CMS_TEXT|CMS_BINARY|CMS_STREAM|CMS_DETACHED`.
- **Dependencies:** zlib support at build/runtime; `NID_zlib_compression`.
- **Integration role:** Optional CMS content compression wrapper.
- **Risks/footguns:** If zlib absent, always fails; streaming output must be finalized correctly.
- **Study notes:** Only zlib algorithm supported.

### `sources/security/openssl/doc/man3/CMS_data_create.pod`
- **Purpose:** Create bare CMS `Data` object from BIO content.
- **Key symbols/config:** `CMS_data_create_ex/create`, `CMS_STREAM`.
- **Dependencies:** Provider-fetch context via `libctx/propq`.
- **Integration role:** Minimal CMS content packaging.
- **Risks/footguns:** Stream mode requires later finalization.
- **Study notes:** `_ex` added in 3.0.

### `sources/security/openssl/doc/man3/CMS_decrypt.pod`
- **Purpose:** Decrypt CMS EnvelopedData/AuthEnvelopedData; staged key/password setup APIs.
- **Key symbols/config:** `CMS_decrypt`, `CMS_decrypt_set1_pkey_and_peer`, `CMS_decrypt_set1_pkey`, `CMS_decrypt_set1_password`, `CMS_DEBUG_DECRYPT`.
- **Dependencies:** Recipient lookup by cert/key; optional detached content.
- **Integration role:** Primary CMS decryption API with anti-oracle handling.
- **Risks/footguns:** Passing `cert=NULL` triggers all-recipient trial with random CEK fallback (anti-MMA); debug flag weakens this safety and can expose attack surface.
- **Study notes:** `set1_` naming is acknowledged as misleading in docs.

### `sources/security/openssl/doc/man3/CMS_digest_create.pod`
- **Purpose:** Create CMS `DigestedData`.
- **Key symbols/config:** `CMS_digest_create_ex/create`, flags `CMS_DETACHED|CMS_STREAM`.
- **Dependencies:** Digest algorithm fetch via provider context.
- **Integration role:** Integrity-only CMS container.
- **Risks/footguns:** Stream mode defers completion.
- **Study notes:** `_ex` variant added in 3.0.

### `sources/security/openssl/doc/man3/CMS_encrypt.pod`
- **Purpose:** High-level CMS enveloped/auth-enveloped encryption.
- **Key symbols/config:** `CMS_encrypt_ex/encrypt`, flags `CMS_TEXT|CMS_BINARY|CMS_USE_KEYID|CMS_STREAM|CMS_PARTIAL|CMS_DETACHED`.
- **Dependencies:** Recipient cert key types (RSA/DH/EC), cipher ASN.1 support, provider fetch.
- **Integration role:** Main API for S/MIME/CMS encryption workflows.
- **Risks/footguns:** KeyID mode requires SKID; stream/partial outputs must be finalized; detached mode poorly supported by some tooling.
- **Study notes:** GCM triggers `AuthEnvelopedData`; supports later KEK/KEM recipient additions in partial mode.

### `sources/security/openssl/doc/man3/CMS_final.pod`
- **Purpose:** Finalize partially built CMS structures, including precomputed digest path.
- **Key symbols/config:** `CMS_final`, `CMS_final_digest`, `CMS_dataFinal`, `CMS_dataFinal_ex`.
- **Dependencies:** Requires proper BIO data inputs; hash-less schemes need raw data and seekable BIO for multi-pass.
- **Integration role:** Mandatory completion step for many `CMS_PARTIAL` and custom-signing flows.
- **Risks/footguns:** Using wrong finalizer for hash-less schemes can fail; stream mode usually finalizes elsewhere.
- **Study notes:** `CMS_final_digest` added in 3.2.

### `sources/security/openssl/doc/man3/CMS_get0_RecipientInfos.pod`
- **Purpose:** Inspect and manipulate CMS RecipientInfo entries (KTRI/KARI/KEK/KEM/etc).
- **Key symbols/config:** `CMS_get0_RecipientInfos`, `CMS_RecipientInfo_type`, `*_cert_cmp`, `*_set0_pkey/key`, `*_get0_ctx`, `*_get0_kdf_alg`, `CMS_RecipientInfo_decrypt/encrypt`.
- **Dependencies:** Recipient type-specific API contracts and key association.
- **Integration role:** Advanced recipient lookup/decrypt/re-encrypt pipelines and recipient augmentation.
- **Risks/footguns:** Wrong function for recipient type fails; `set0` ownership transfer semantics; comparison helpers return `0` on match (inverse of many boolean APIs).
- **Study notes:** KEM-specific helpers were added in 3.6.

### `sources/security/openssl/doc/man3/CMS_get0_SignerInfos.pod`
- **Purpose:** Access signer info list and signer identifiers/signatures in SignedData.
- **Key symbols/config:** `CMS_get0_SignerInfos`, `CMS_SignerInfo_get0_signer_id`, `CMS_SignerInfo_get0_signature`, `CMS_SignerInfo_cert_cmp`, `CMS_SignerInfo_set1_signer_cert`.
- **Dependencies:** Valid signedData CMS structure.
- **Integration role:** Custom signer-certificate resolution workflows before verify.
- **Risks/footguns:** Returned pointers are internal; ensure type validity.
- **Study notes:** Typical pattern: enumerate signer infos, resolve certs externally, set certs, then call `CMS_verify`.

### `sources/security/openssl/doc/man3/CMS_get0_type.pod`
- **Purpose:** Get/set CMS outer and embedded content types and direct content pointer.
- **Key symbols/config:** `CMS_get0_type`, `CMS_set1_eContentType`, `CMS_get0_eContentType`, `CMS_get0_content`.
- **Dependencies:** ASN.1 object/NID mapping via `OBJ_obj2nid`.
- **Integration role:** Type-driven dispatch and advanced content manipulation.
- **Risks/footguns:** `get0` returns internal pointers; changing eContentType after finalization is undefined.
- **Study notes:** `CMS_get0_content` returns pointer-to-pointer to embedded `ASN1_OCTET_STRING`.

### `sources/security/openssl/doc/man3/CMS_get1_ReceiptRequest.pod`
- **Purpose:** Create/add/extract CMS signed receipt request attributes.
- **Key symbols/config:** `CMS_ReceiptRequest_create0_ex/create0`, `CMS_add1_ReceiptRequest`, `CMS_get1_ReceiptRequest`, `CMS_ReceiptRequest_get0_values`.
- **Dependencies:** `CMS_SignerInfo` attributes, optional RNG usage for generated IDs.
- **Integration role:** S/MIME receipt-request workflows.
- **Risks/footguns:** Malformed receipt request returns `-1`; semantics rely on RFC2634 expectations.
- **Study notes:** `_ex` variant carries libctx for public RNG lookup.

### `sources/security/openssl/doc/man3/CMS_sign.pod`
- **Purpose:** High-level SignedData creation.
- **Key symbols/config:** `CMS_sign_ex/sign`, flags incl. `CMS_NOCERTS`, `CMS_DETACHED`, `CMS_BINARY`, `CMS_NOATTR`, `CMS_STREAM`, `CMS_PARTIAL`.
- **Dependencies:** Signer cert/key, optional extra certs, provider fetch.
- **Integration role:** Standard signing entry point for S/MIME/CMS.
- **Risks/footguns:** Stream/partial objects need finalization; keyid mode requires SKID; disabling attributes/content checks changes security profile.
- **Study notes:** Can build certs-only structure when signer params are NULL.

### `sources/security/openssl/doc/man3/CMS_sign_receipt.pod`
- **Purpose:** Build CMS signed receipts from receipt-request signer info.
- **Key symbols/config:** `CMS_sign_receipt`.
- **Dependencies:** Source `CMS_SignerInfo` with receipt request, signer cert/key.
- **Integration role:** Receipt acknowledgment protocol path.
- **Risks/footguns:** Several `CMS_sign` flags are unsupported in receipt context.
- **Study notes:** Operationally similar to `CMS_sign` with constrained semantics.

### `sources/security/openssl/doc/man3/CMS_signed_get_attr.pod`
- **Purpose:** Read/write/delete signed and unsigned CMS signer attributes.
- **Key symbols/config:** `CMS_signed_*` and `CMS_unsigned_*` families (`get_attr_count`, `get_attr_by_*`, `add1_attr*`, `get0_data_by_OBJ`, etc.).
- **Dependencies:** `X509_ATTRIBUTE`, ASN.1 type constraints.
- **Integration role:** Custom attribute construction and inspection around signing/verification.
- **Risks/footguns:** Duplicate attrs can be added and are only validated later during sign/verify/finalize; strict type checks in `get0_data_by_OBJ`.
- **Study notes:** Some attributes are auto-added (`signingTime`, `messageDigest`, `contentType`) by higher-level flows.

### `sources/security/openssl/doc/man3/CMS_uncompress.pod`
- **Purpose:** Extract and decompress CMS `CompressedData`.
- **Key symbols/config:** `CMS_uncompress`, `CMS_TEXT`.
- **Dependencies:** zlib availability; optional detached content BIO.
- **Integration role:** Reverse operation of `CMS_compress`.
- **Risks/footguns:** Unsupported compression algorithms fail; non-streaming/memory behavior has same limitations as other CMS verify/decrypt paths.
- **Study notes:** Docs mention bug text referencing `CMS_decompress()` name while function is `CMS_uncompress()`.

### `sources/security/openssl/doc/man3/CMS_verify.pod`
- **Purpose:** Verify SignedData signatures/content/cert chains; plus lower-level signer verify helpers.
- **Key symbols/config:** `CMS_verify`, `CMS_SignedData_verify`, `CMS_get0_signers`, `CMS_SignerInfo_verify(_content/_ex)`, flags (`CMS_NOINTERN`, `CMS_NOCRL`, `CMS_NO_SIGNER_CERT_VERIFY`, `CMS_NO_ATTR_VERIFY`, `CMS_CADES`, `CMS_NO_CONTENT_VERIFY`, `CMS_TEXT`).
- **Dependencies:** Cert store, cert/CRL collections, detached content handling, provider fetch in `_SignedData_verify`.
- **Integration role:** Core verification entry point for CMS signatures.
- **Risks/footguns:** Relaxing flags can disable critical validation; signed content may need full in-memory hold if not detached.
- **Study notes:** Verify process order (locate signer certs → chain/CRL checks → content/signature checks) is explicitly documented.

### `sources/security/openssl/doc/man3/CMS_verify_receipt.pod`
- **Purpose:** Verify CMS signed receipts against original signed message.
- **Key symbols/config:** `CMS_verify_receipt`.
- **Dependencies:** Original `ocms` with receipt request, signer cert lookup/store.
- **Integration role:** Receipt protocol validation complementing `CMS_sign_receipt`.
- **Risks/footguns:** Some generic verify flags don’t apply in receipt context.
- **Study notes:** Returns simple success/failure integer like `CMS_verify`.

### `sources/security/openssl/doc/man3/COMP_CTX_new.pod`
- **Purpose:** Compression framework APIs (zlib/brotli/zstd methods, one-shot/stream, compression BIO filters).
- **Key symbols/config:** `COMP_CTX_new/free`, `COMP_*` method getters, `COMP_compress_block/expand_block`, `BIO_f_zlib/brotli/zstd`.
- **Dependencies:** Build-time and runtime availability of compression libs; TLS options for record/cert compression.
- **Integration role:** Internal TLS compression support and generic compressed BIO usage.
- **Risks/footguns:** TLS record compression is CRIME-sensitive; stream methods keep state and become unusable after errors; output may exceed input.
- **Study notes:** Brotli/zstd support added in 3.2; one-shot methods isolate call failures.

### `sources/security/openssl/doc/man3/CONF_modules_free.pod`
- **Purpose:** Cleanup/unload config modules.
- **Key symbols/config:** `CONF_modules_finish`, `CONF_modules_unload`, deprecated `CONF_modules_free`.
- **Dependencies:** OpenSSL configuration module framework.
- **Integration role:** Teardown path for config-driven module state.
- **Risks/footguns:** Deprecated cleanup expectations changed after 1.1.0 lifecycle model.
- **Study notes:** `CONF_modules_unload(all)` controls DSO-only vs all modules.

### `sources/security/openssl/doc/man3/CONF_modules_load_file.pod`
- **Purpose:** Load and apply OpenSSL configuration from file or `CONF` object.
- **Key symbols/config:** `CONF_get1_default_config_file`, `CONF_modules_load_file_ex/load_file/load`; flags `CONF_MFLAGS_*`.
- **Dependencies:** `OPENSSL_CONF`, appname section resolution, module loaders, libctx init.
- **Integration role:** Global and app-specific OpenSSL runtime configuration bootstrap.
- **Risks/footguns:** In OpenSSL 3.x, function affects shared global state and is not thread-safe for late use; flag choices can hide critical config errors.
- **Study notes:** `CONF_MFLAGS_IGNORE_RETURN_CODES` is default in some implicit init flows but often inappropriate for strict app init.

### `sources/security/openssl/doc/man3/CRYPTO_THREAD_run_once.pod`
- **Purpose:** Thread primitives, RW locks, atomic helpers, and OpenSSL-managed thread-pool controls.
- **Key symbols/config:** `CRYPTO_THREAD_run_once`, lock APIs, `CRYPTO_atomic_*`, pointer cmp-exchange APIs, `OSSL_set/get_max_threads`, `OSSL_get_thread_support_flags`.
- **Dependencies:** Platform thread backend (pthread/Windows), optional atomic hardware support.
- **Integration role:** Foundation concurrency APIs for OpenSSL internals and extension code.
- **Risks/footguns:** Atomic APIs require exclusive mutation discipline; fallback lock must be non-NULL if platform lacks atomics; Windows include-order caveat (`windows.h` before `crypto.h` for thread types).
- **Study notes:** Thread pooling is disabled by default and must be explicitly enabled.

### `sources/security/openssl/doc/man3/CRYPTO_get_ex_new_index.pod`
- **Purpose:** Generic “ex_data” extension slot framework for attaching app data to OpenSSL objects.
- **Key symbols/config:** `CRYPTO_get_ex_new_index`, callbacks `CRYPTO_EX_new/dup/free`, `CRYPTO_set/get_ex_data`, `CRYPTO_new/free_ex_data`, `CRYPTO_free_ex_index`.
- **Dependencies:** Class indices (`CRYPTO_EX_INDEX_*`) and object-type-specific wrapper APIs.
- **Integration role:** Extensibility hook for embedding app metadata in OpenSSL object lifecycles.
- **Risks/footguns:** Callback order/lifetime subtleties; unloading DSOs can leak old exdata; NULL may be valid data value.
- **Study notes:** `dup_func` signature changed in 3.0 (`void **from_d`).

### `sources/security/openssl/doc/man3/CRYPTO_memcmp.pod`
- **Purpose:** Constant-time equality comparison for fixed-length buffers.
- **Key symbols/config:** `CRYPTO_memcmp(a,b,len)`.
- **Dependencies:** None.
- **Integration role:** Side-channel-safe secret comparison primitive.
- **Risks/footguns:** Nonzero result is unordered/undefined (not lexicographic compare).
- **Study notes:** Use only for equality/inequality checks.

### `sources/security/openssl/doc/man3/CTLOG_STORE_get0_log_by_id.pod`
- **Purpose:** Find CT log entry by LogID in CTLOG_STORE.
- **Key symbols/config:** `CTLOG_STORE_get0_log_by_id`.
- **Dependencies:** Properly populated `CTLOG_STORE`; RFC6962 LogID usage.
- **Integration role:** SCT verification support via log metadata/public key lookup.
- **Risks/footguns:** Returns NULL for missing log; caller must distinguish “not found” from broader context errors externally.
- **Study notes:** Returned CTLOG is internal (`get0` semantics).

### `sources/security/openssl/doc/man3/CTLOG_STORE_new.pod`
- **Purpose:** Create/populate/free CT log stores from files or programmatic additions.
- **Key symbols/config:** `CTLOG_STORE_new_ex/new/free`, `CTLOG_STORE_add0_log`, `CTLOG_STORE_load_default_file/load_file`.
- **Dependencies:** Config-file format (`enabled_logs`, sections with `description` and base64 `key`), env override `CTLOG_FILE`.
- **Integration role:** Trust metadata source for CT validation logic.
- **Risks/footguns:** `add0` transfers ownership on success; load can partially succeed while skipping invalid logs.
- **Study notes:** `CTLOG_STORE_add0_log` added in 4.1; `_new_ex` added in 3.0.

### `sources/security/openssl/doc/man3/CTLOG_new.pod`
- **Purpose:** Construct/query/free individual CT log descriptors.
- **Key symbols/config:** `CTLOG_new_ex/new`, `CTLOG_new_from_base64_ex/from_base64`, `CTLOG_get0_name`, `CTLOG_get0_log_id`, `CTLOG_get0_public_key`, `CTLOG_free`.
- **Dependencies:** `EVP_PKEY`, base64 DER SubjectPublicKeyInfo parsing, libctx/propq for `_ex`.
- **Integration role:** Unit element inserted into CTLOG_STORE and used for SCT issuer identity checks.
- **Risks/footguns:** Ownership transfer of public key to CTLOG on creation; `get0` returns internal non-owning pointers.
- **Study notes:** LogID is derived and returned with explicit length (v1 logs: SHA-256 sized).


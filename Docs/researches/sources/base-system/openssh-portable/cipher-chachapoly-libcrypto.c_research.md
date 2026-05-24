# Research: sources/base-system/openssh-portable/cipher-chachapoly-libcrypto.c

Source group: `group-004256-cdcaae5754c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/openssh-portable/channels.c`
- **Purpose:** Core SSH channel engine: lifecycle, I/O multiplexing, window flow control, forwarding (TCP/Unix/X11/agent), SOCKS dynamic forwarding, and mux proxy routing.
- **Important symbols/configuration:** `struct ssh_channels`, `channel_new/free`, `channel_handler_init` (pre/post state handlers), timeout APIs (`channel_add_timeout`, `lookup_timeout`, `channel_get_expiry`), forwarding ACLs (`permission_set_*`), mux bridge (`channel_proxy_downstream/upstream`), SOCKS parsers (`channel_decode_socks4/5`), X11 spoofing (`x11_open_helper`), polling pipeline (`channel_prepare_poll`/`channel_after_poll`).
- **Dependencies:** `sshbuf`, packet APIs (`sshpkt_*`), logging, pattern matching, socket/addrinfo APIs, `channels.h` state constants, misc helpers (`monotime`, `set_nonblock`, `set_nodelay`, etc.).
- **Integration role:** Sits between transport packet layer and local FDs/sockets; converts channel protocol messages into local read/write/connect/listen actions and vice versa.
- **Risks:** Very stateful; correctness depends on type/state transitions and remote/local window bookkeeping. Dynamic/mux forwarding path is complex and sensitive to malformed inputs. Notable audit target: pollfd setup for `sock` path in `channel_prepare_pollfd()` assigns `pfd[p].events = 0` despite computed `ev`.
- **Study notes:** Trace one full flow per mode (session, local forward, remote forward, dynamic SOCKS, mux proxy). Build a state-transition map around `SSH_CHANNEL_*` + `CHAN_INPUT_*`/`CHAN_OUTPUT_*`.

### `sources/base-system/openssh-portable/channels.h`
- **Purpose:** Public channel API and canonical channel state/data definitions.
- **Important symbols/configuration:** Channel type constants (`SSH_CHANNEL_*`), I/O bitmasks (`SSH_CHAN_IO_*`), windows/buffer limits (`CHAN_*_WINDOW_DEFAULT`, `CHAN_INPUT_MAX`), `struct Channel`, callback typedefs, forwarding flags (`FORWARD_*`), bulk classifiers (`CHANNEL_BULK_TTY`, `CHANNEL_BULK_NOTTY`).
- **Dependencies:** `chacha`-independent; relies on `sshbuf`, `addrinfo`, TAILQ, and external channel event handlers.
- **Integration role:** Contract boundary used by client/server/session/packet code to manipulate channels without needing `channels.c` internals.
- **Risks:** Many invariants are implicit (e.g., when `remote_id` valid, shared fd assumptions, restore flags). Header comments are crucial for safe extension.
- **Study notes:** Keep this file open while reading `channels.c`; it defines the semantic meaning of nearly every field transition.

### `sources/base-system/openssh-portable/cipher-aes.c`
- **Purpose:** Builtin Rijndael-CBC EVP shim for environments using `USE_BUILTIN_RIJNDAEL`.
- **Important symbols/configuration:** `ssh_rijndael_ctx`, `ssh_rijndael_init`, `ssh_rijndael_cbc`, `ssh_rijndael_cleanup`, `evp_rijndael()`.
- **Dependencies:** OpenSSL EVP context glue plus local `rijndael.h` implementation and logging/xmalloc.
- **Integration role:** Compatibility backend exposing a custom EVP cipher object when stock EVP AES path is unavailable/undesired.
- **Risks:** CBC-only legacy mode; manual block processing means strict block-size assumptions (`len % 16 == 0`) and IV handling must remain exact.
- **Study notes:** Compare with modern EVP AES use in `cipher.c`; this file is mostly compatibility/portability surface.

### `sources/base-system/openssh-portable/cipher-aesctr.c`
- **Purpose:** Internal AES-CTR implementation used when `WITH_OPENSSL` is not available.
- **Important symbols/configuration:** `aesctr_inc` counter increment (optional constant-time variant), `aesctr_keysetup`, `aesctr_ivsetup`, `aesctr_encrypt_bytes`.
- **Dependencies:** `rijndael` primitive (`rijndaelEncrypt`, key schedule functions) and local `cipher-aesctr.h`.
- **Integration role:** Fallback stream-cipher engine selected via `CFLAG_AESCTR` in `cipher.c`.
- **Risks:** Keystream position variable `n` is local per call; correctness assumes caller chunks work compatibly. Counter increment side-channel profile depends on `CONSTANT_TIME_INCREMENT`.
- **Study notes:** Verify how packet layer calls into `cipher_crypt()` to ensure CTR state continuity expectations are met.

### `sources/base-system/openssh-portable/cipher-aesctr.h`
- **Purpose:** Type and API declaration for builtin AES-CTR fallback.
- **Important symbols/configuration:** `aesctr_ctx` (`rounds`, `ek`, `ctr`), `AES_BLOCK_SIZE`, function prototypes.
- **Dependencies:** `rijndael.h` types and key schedule constants.
- **Integration role:** Shared contract between `cipher.c` and `cipher-aesctr.c`.
- **Risks:** Opaque state layout is exposed; any ABI/layout drift affects callers.
- **Study notes:** Small file; primarily useful for understanding context memory wiped in `cipher_free()`.

### `sources/base-system/openssh-portable/cipher-chachapoly-libcrypto.c`
- **Purpose:** ChaCha20-Poly1305 AEAD implementation using OpenSSL EVP ChaCha20.
- **Important symbols/configuration:** `chachapoly_ctx` with `main_evp` and `header_evp`; `chachapoly_crypt`; `chachapoly_get_length`.
- **Dependencies:** OpenSSL EVP, local `poly1305_auth`, `timingsafe_bcmp`, `POKE_U64/PEEK_U32`, `ssherr`.
- **Integration role:** Preferred ChaCha20-Poly1305 backend when `HAVE_EVP_CHACHA20` and not broken.
- **Risks:** Strict sequencing: derive Poly1305 key (counter 0), header crypt, payload crypt (counter 1), tag verify-before-decrypt. Any ordering changes break interoperability/security.
- **Study notes:** Compare side-by-side with non-libcrypto fallback (`cipher-chachapoly.c`) to confirm behavior parity.

### `sources/base-system/openssh-portable/cipher-chachapoly.c`
- **Purpose:** Builtin ChaCha20-Poly1305 fallback when EVP ChaCha20 is unavailable/broken.
- **Important symbols/configuration:** `struct chachapoly_ctx` with two `chacha_ctx`; `chachapoly_crypt`; `chachapoly_get_length`.
- **Dependencies:** Local `chacha` and `poly1305` implementations, plus `ssherr` helpers.
- **Integration role:** Functional equivalent of libcrypto backend, maintaining OpenSSH packet AEAD semantics.
- **Risks:** Must remain wire-compatible with libcrypto path; dual-backend drift is a maintenance hazard.
- **Study notes:** Confirm nonce/counter endian handling (`POKE_U64`, `one` little-endian counter block) during audits.

### `sources/base-system/openssh-portable/cipher-chachapoly.h`
- **Purpose:** Public interface for OpenSSH ChaCha20-Poly1305 AEAD helper.
- **Important symbols/configuration:** Opaque `struct chachapoly_ctx`, `CHACHA_KEYLEN`, `chachapoly_new/free/crypt/get_length`.
- **Dependencies:** `chacha.h`, `poly1305.h`, system types.
- **Integration role:** Used by generic cipher layer (`cipher.c`) to abstract backend choice.
- **Risks:** API accepts separate `aadlen/len/authlen`; misuse can break auth guarantees.
- **Study notes:** Treat as AEAD-specific adapter, not a generic stream cipher API.

### `sources/base-system/openssh-portable/cipher.c`
- **Purpose:** Unified cipher registry and runtime dispatch for SSH packet encryption/decryption.
- **Important symbols/configuration:** `struct sshcipher` table (`ciphers[]`), flags (`CFLAG_*`), context `struct sshcipher_ctx`, negotiation helpers (`cipher_alg_list`, `ciphers_valid`), lifecycle (`cipher_init/free`), data path (`cipher_crypt`, `cipher_get_length`), IV accessors (`cipher_get_keyiv/set_keyiv`).
- **Dependencies:** OpenSSL EVP (when enabled), chachapoly module, AESCTR fallback, `ssherr`, misc/string helpers.
- **Integration role:** Central cryptographic switchboard called by transport/packet code after KEX selects algorithm.
- **Risks:** Multi-backend branching (OpenSSL GCM, ChachaPoly, no-OpenSSL CTR, none) increases edge-case surface; IV/tag handling differs by mode and must stay mode-correct.
- **Study notes:** Start here for algorithm support/selection, then drill into backend files by `CFLAG_*` path.

### `sources/base-system/openssh-portable/cipher.h`
- **Purpose:** Public cipher API for the SSH transport layer.
- **Important symbols/configuration:** `struct sshcipher` opaque type, mode constants (`CIPHER_ENCRYPT/DECRYPT`), key API entry points and metadata accessors.
- **Dependencies:** `cipher-chachapoly.h`, `cipher-aesctr.h`, optional OpenSSL EVP include.
- **Integration role:** Stable interface consumed by packet/KEX code and implemented by `cipher.c`.
- **Risks:** Opaque-context API hides mode-specific requirements; callers must pass correct `aadlen/authlen/ivlen`.
- **Study notes:** Use together with `cipher.c` to understand which APIs are safe for each negotiated cipher mode.

### `sources/base-system/openssh-portable/cleanup.c`
- **Purpose:** Default process-termination hook (`cleanup_exit`) that calls `_exit`.
- **Important symbols/configuration:** `cleanup_exit(int)` only.
- **Dependencies:** minimal (`unistd.h`, logging include).
- **Integration role:** Provides overridable cleanup termination point used by broader codebase.
- **Risks:** Uses `_exit` (no stdio flush/atexit handlers), so higher layers must ensure required cleanup is done beforehand.
- **Study notes:** Small but important for fatal-path behavior and test harness overrides.


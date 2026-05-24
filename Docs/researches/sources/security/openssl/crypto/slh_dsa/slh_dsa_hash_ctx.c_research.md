# Research: sources/security/openssl/crypto/slh_dsa/slh_dsa_hash_ctx.c

Source group: `group-026923-6bda29849691`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/slh_dsa/build.info`
- **Purpose:** Build manifest for the SLH-DSA crypto implementation units.
- **Important symbols/configuration:**
  - `LIBS=../../libcrypto`
  - `$COMMON` lists all SLH-DSA translation units.
  - Conditional include: `IF[{- !$disabled{'slh-dsa'} -}]` gates compilation.
  - Adds sources to both `../../libcrypto` and `../../providers/libfips.a`.
- **Dependencies:** OpenSSL build system rules (`build.info` syntax, feature flag `slh-dsa`).
- **Integration role:** Ensures SLH-DSA code is available in general libcrypto and FIPS provider static library when enabled.
- **Risks:** Feature-flag drift (if `slh-dsa` disable logic changes) can silently omit all units from one or both targets.
- **Study notes:** `$COMMON` is the authoritative module list for this feature slice.

### `sources/security/openssl/crypto/slh_dsa/slh_adrs.c`
- **Purpose:** Implements ADRS (address) field setters/copy/zero for both uncompressed (32-byte) and compressed (22-byte) formats.
- **Important symbols/configuration:**
  - Offset constants for FIPS 205 Table 1 and Table 3 layouts.
  - Macro aliases: `set_tree_height` -> `set_chain_address`, `set_tree_index` -> `set_hash_address`.
  - `ossl_slh_get_adrs_fn(int is_compressed)` returns method table.
- **Dependencies:** `openssl/byteorder.h`, `slh_adrs.h`, and caller-provided buffers with correct size/layout.
- **Integration role:** Central abstraction used by FORS/WOTS/XMSS/HT/hash code so algorithm code is layout-agnostic.
- **Risks:**
  - `set_tree_address` for uncompressed writes only lower 8 bytes of a 12-byte field and assumes high 4 bytes are already zero.
  - Compressed mode truncates layer/type to 1 byte; correctness depends on parameter bounds.
- **Study notes:** Method-table dispatch is key to SHAKE vs SHA2 address handling differences.

### `sources/security/openssl/crypto/slh_dsa/slh_adrs.h`
- **Purpose:** ADRS interface/types/constants for SLH-DSA.
- **Important symbols/configuration:**
  - `SLH_ADRS_SIZE=32`, `SLH_ADRSC_SIZE=22`.
  - Address type IDs (`WOTS_HASH`, `TREE`, `FORS_TREE`, etc.).
  - Function pointer typedefs and `SLH_ADRS_FUNC` vtable.
  - Helper macros for local function pointer extraction.
- **Dependencies:** `openssl/e_os2.h`; consumed by all SLH-DSA modules.
- **Integration role:** Defines stable ABI between algorithm code and ADRS backend implementation.
- **Risks:** Misuse of declared size constants can produce hash-domain separation failures.
- **Study notes:** The header documents why dual formats exist (SHAKE vs compressed SHA2 path).

### `sources/security/openssl/crypto/slh_dsa/slh_dsa.c`
- **Purpose:** Top-level SLH-DSA sign/verify flow, message encoding, and digest-to-tree/leaf index extraction.
- **Important symbols/configuration:**
  - `MD_LEN(params)` computes FORS-message bitlength in bytes.
  - `slh_sign_internal()` and `slh_verify_internal()` implement FIPS 205 alg. 19/20 flow.
  - `msg_encode()` handles pure-mode `0x00 || ctx_len || ctx || msg`.
  - `get_tree_ids()` parses tree/leaf IDs from digest tail with parameter-based masks.
- **Dependencies:** `slh_dsa_local.h`, `slh_dsa_key.h`, hash/adrs vtables, `PACKET/WPACKET`, provider error APIs.
- **Integration role:** Orchestrates PRF_MSG, H_MSG, FORS signing/recovery, then hypertree sign/verify.
- **Risks:**
  - Signature length is strict equality on verify; any encoding mismatch fails hard.
  - Tree/leaf masking relies on parameter validity (`hm`, `h-hm`) and bit math assumptions.
- **Study notes:** Good entry point for end-to-end control flow; follow calls into `slh_fors.c` then `slh_hypertree.c`.

### `sources/security/openssl/crypto/slh_dsa/slh_dsa_hash_ctx.c`
- **Purpose:** Lifecycle for `SLH_DSA_HASH_CTX` (create, duplicate, prehash seed cache, free).
- **Important symbols/configuration:**
  - `ossl_slh_dsa_hash_ctx_new()` prehashes `PK.seed` when public key is present.
  - Initializes `EVP_MAC_CTX` only for non-SHAKE paths with HMAC support.
  - `ossl_slh_dsa_hash_ctx_dup()` delegates hash-context cloning to algorithm vtable.
- **Dependencies:** EVP MAC/MD internals, `slh_dsa_local.h`, key’s hash function table.
- **Integration role:** Provides reusable precomputed hash state and per-operation mutable hash objects.
- **Risks:** Key is non-owning pointer; caller must keep key lifetime > hash ctx lifetime.
- **Study notes:** Prehash cache is a core performance optimization reused across many hash calls.

### `sources/security/openssl/crypto/slh_dsa/slh_dsa_key.c`
- **Purpose:** SLH-DSA key object management: init/free/dup/equality/fromdata/generation/validation/accessors.
- **Important symbols/configuration:**
  - `slh_dsa_key_hash_init()` fetches digest/mac primitives and selects ADRS/hash method tables.
  - `ossl_slh_dsa_generate_key()` fills SK seed/PRF + PK seed, then computes PK root.
  - `ossl_slh_dsa_key_fromdata()` accepts full private key or split private/public encoding patterns.
  - `slh_dsa_compute_pk_root()` computes/validates XMSS top root.
- **Dependencies:** EVP fetch APIs, RAND APIs, core parameter APIs, `slh_xmss_node`, hash ctx helpers.
- **Integration role:** Bridges OpenSSL keymgmt/provider-facing data handling with SLH internals.
- **Risks:**
  - Structure-copy in dup requires strict maintenance when struct fields change (explicitly noted).
  - Partial key-loading rules are strict; malformed combinations reset key state.
- **Study notes:** This file is the trust boundary for key material layout and cleansing behavior.

### `sources/security/openssl/crypto/slh_dsa/slh_dsa_key.h`
- **Purpose:** Defines `SLH_DSA_KEY` structure and key-material layout macros.
- **Important symbols/configuration:**
  - Layout macros: `SK_SEED`, `SK_PRF`, `PK_SEED`, `PK_ROOT`, `PUB`, `PRIV`.
  - `SLH_DSA_MAX_N=32`, fixed `priv[4 * SLH_DSA_MAX_N]`.
  - Contains parameter pointer, ADRS/hash vtables, fetched EVP objects.
- **Dependencies:** `slh_params.h`, `slh_adrs.h`, `slh_hash.h`, OpenSSL EVP/crypto headers.
- **Integration role:** Shared internal key representation for all SLH operations.
- **Risks:** Any macro/layout mismatch breaks serialization/signature correctness.
- **Study notes:** `pub` is an internal pointer into `priv` storage, not separate allocation.

### `sources/security/openssl/crypto/slh_dsa/slh_dsa_local.h`
- **Purpose:** Internal shared definitions and forward declarations for SLH subcomponents.
- **Important symbols/configuration:**
  - `SLH_MAX_N`, `SLH_WOTS_LEN(n)`.
  - `slh_dsa_hash_ctx_st` with cached low-level hash contexts + HMAC state.
  - Prototypes for WOTS/XMSS/HT/FORS primitives.
- **Dependencies:** `crypto/slh_dsa.h`, `slh_hash.h`, `slh_params.h`.
- **Integration role:** Internal contract layer linking modular implementations.
- **Risks:** Struct changes require synchronized updates in duplication/cleanup code.
- **Study notes:** Best map of call graph surface among SLH modules.

### `sources/security/openssl/crypto/slh_dsa/slh_fors.c`
- **Purpose:** FORS secret generation, tree node computation, sign, and public-key reconstruction from signature.
- **Important symbols/configuration:**
  - `ossl_slh_fors_sign()` and `ossl_slh_fors_pk_from_sig()`.
  - `slh_base_2b()` converts digest bits to per-tree indices.
  - Uses ADRS type switches `FORS_PRF`, `FORS_TREE`, `FORS_ROOTS`.
- **Dependencies:** hash/adrs vtables, packet APIs, parameter fields `a`, `k`, `n`.
- **Integration role:** First signature layer under SLH-DSA; outputs FORS PK consumed by hypertree stage.
- **Risks:**
  - Recursive `slh_fors_node()` is computationally expensive; comment acknowledges inefficiency.
  - Several constants/comments are easy to misread (`SLH_MAX_A` naming vs runtime `a` range).
- **Study notes:** Verify domain separation transitions across ADRS type changes when auditing correctness.

### `sources/security/openssl/crypto/slh_dsa/slh_hash.c`
- **Purpose:** Implements SLH hash-function families and dispatch table for SHAKE and SHA2 variants.
- **Important symbols/configuration:**
  - Functions for `H_MSG`, `PRF`, `PRF_MSG`, `F`, `H`, `T`, WOTS PK generation helpers.
  - `ossl_slh_get_hash_fn(is_shake, security_category)` chooses one of 3 method sets.
  - Prehash caching functions (`slh_hash_*_precache`) and duplication (`*_dup`).
- **Dependencies:** low-level SHA2/SHA3 internals, EVP MAC, `PKCS1_MGF1`, key-fetched digest objects.
- **Integration role:** Cryptographic core used by all higher-level FORS/WOTS/XMSS/SLH logic.
- **Risks:**
  - Correctness depends on exact ADRS length choice (`SLH_ADRS_SIZE` vs `SLH_ADRSC_SIZE`) by path.
  - HMAC lazy digest setup (`hmac_digest_used`) must stay consistent across duplicated contexts.
- **Study notes:** Dispatch boundaries (SHAKE vs SHA2 cat1 vs SHA2 cat3/5) are essential for conformance review.

### `sources/security/openssl/crypto/slh_dsa/slh_hash.h`
- **Purpose:** Declares hash-function vtable types and selector API.
- **Important symbols/configuration:**
  - Typedefs for `H_MSG`, `PRF`, `PRF_MSG`, `F/H/T`, `wots_pk_gen`, prehash hooks.
  - `SLH_HASH_FUNC` struct and helper macros to bind function pointers locally.
- **Dependencies:** `slh_adrs.h`, packet interfaces, `crypto/slh_dsa.h`.
- **Integration role:** Decouples algorithm flow code from concrete hash backend.
- **Risks:** Signature/type mismatch in function pointer table would be catastrophic and hard to diagnose.
- **Study notes:** `OSSL_SLH_HASHFUNC_T` aliases `F`-style signature intentionally.

### `sources/security/openssl/crypto/slh_dsa/slh_hypertree.c`
- **Purpose:** Hypertree signature generation and verification over layered XMSS trees.
- **Important symbols/configuration:**
  - `ossl_slh_ht_sign()` iterates `d` layers, updates `(tree_id, leaf_id)` via `hm` mask.
  - `ossl_slh_ht_verify()` reconstructs node upward and compares to `pk_root`.
- **Dependencies:** XMSS sign/recover APIs, ADRS setters, params (`d`, `hm`, `n`).
- **Integration role:** Final stage in SLH signing/verification after FORS message compression.
- **Risks:** Bit-splitting of tree/leaf IDs must match `get_tree_ids()` logic exactly.
- **Study notes:** Loop state transition (`leaf_id = tree_id & mask; tree_id >>= hm`) is the key invariant.

### `sources/security/openssl/crypto/slh_dsa/slh_params.c`
- **Purpose:** Defines all standardized SLH-DSA parameter sets and lookup by algorithm name.
- **Important symbols/configuration:**
  - Constants for 12 variants (SHA2/SHAKE × 128/192/256 × s/f).
  - Table `slh_dsa_params[]` includes `n,h,d,hm,a,k,m,security_category,pk_len,sig_len`.
  - `ossl_slh_dsa_params_get()` does exact string match.
- **Dependencies:** `slh_params.h`, OpenSSL NID constants.
- **Integration role:** Single source of truth for per-algorithm dimensions used everywhere else.
- **Risks:** Any table inconsistency propagates into signature length checks and tree math.
- **Study notes:** `m` drives digest partitioning in `slh_dsa.c`; `hm`/`h` drive tree-id parsing.

### `sources/security/openssl/crypto/slh_dsa/slh_params.h`
- **Purpose:** Parameter struct definition and exported lookup prototype.
- **Important symbols/configuration:**
  - `SLH_DSA_PARAMS` fields including algorithm ID/type, core dimensions, and `sha2_h_and_t_bound`.
  - Bound constant `OSSL_SLH_DSA_SHA2_NUM_ZEROS_H_AND_T_BOUND1`.
- **Dependencies:** standard OpenSSL types.
- **Integration role:** Shared schema consumed by key, hash, and algorithm layers.
- **Risks:** Misinterpreting `hm` as total height instead of per-layer height causes logic errors.
- **Study notes:** `h = hm * d` relation is explicit and reused throughout signing code.

### `sources/security/openssl/crypto/slh_dsa/slh_wots.c`
- **Purpose:** WOTS+ conversion/chaining/signature/public-key reconstruction primitives.
- **Important symbols/configuration:**
  - `w=16` fixed (`SLH_WOTS_LOGW=4`, nibble-based processing).
  - `slh_wots_chain()` performs iterative hash chain with ADRS hash-address updates.
  - `ossl_slh_wots_sign()` and `ossl_slh_wots_pk_from_sig()` implement FIPS alg. 7/8.
  - Checksum over nibbles (`compute_checksum_nibbles`) appends 3 base-16 digits.
- **Dependencies:** hash/adrs vtables, packet APIs, params `n`.
- **Integration role:** XMSS leaf signing primitive; also used for XMSS leaf PK derivation.
- **Risks:** Chain step bounds (`start+steps < w`) are assumed by callers; misuse would violate spec.
- **Study notes:** Nibble/checksum path is a compact specialized form of base-2^b conversion.

### `sources/security/openssl/crypto/slh_dsa/slh_xmss.c`
- **Purpose:** XMSS node computation, XMSS signature generation, and PK reconstruction from signature.
- **Important symbols/configuration:**
  - `ossl_slh_xmss_node()` recursive tree builder using WOTS leaves and `H` parent compression.
  - `ossl_slh_xmss_sign()` emits WOTS signature + auth path of length `hm`.
  - `ossl_slh_xmss_pk_from_sig()` verifies auth path upward to candidate root.
- **Dependencies:** WOTS APIs, hash/adrs vtables, params `hm`, `n`.
- **Integration role:** Core tree-authentication layer used in hypertree and key root derivation.
- **Risks:** Recursive node generation can be expensive; performance depends heavily on reuse strategy.
- **Study notes:** ADRS type transitions (`WOTS_HASH` -> `TREE`) are central to correct domain separation.


# Research: sources/gaming/wine/libs/tomcrypt/src/misc/crypt/crypt_prng_rng_descriptor.c

Source group: `group-020217-3bcdbf27bf5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/misc/crypt/crypt_cipher_descriptor.c`
- **Purpose:** Defines global cipher registry storage (`cipher_descriptor`) and its global mutex.
- **Important symbols/config:** `struct ltc_cipher_descriptor cipher_descriptor[TAB_SIZE]` initialized with an empty entry; `LTC_MUTEX_GLOBAL(ltc_cipher_mutex)`.
- **Dependencies:** `tomcrypt.h` for `TAB_SIZE`, descriptor type, and mutex macro.
- **Integration role:** Central shared table used by all cipher find/register/validate/unregister functions.
- **Risks:** Global mutable state; correctness depends on every caller honoring mutex discipline.
- **Study notes:** Confirm where `TAB_SIZE` is set and how initial IDs/default fields are expected across platforms.

### `sources/gaming/wine/libs/tomcrypt/src/misc/crypt/crypt_cipher_is_valid.c`
- **Purpose:** Validates a cipher table index.
- **Important symbols/config:** `cipher_is_valid(int idx)` returns `CRYPT_OK` or `CRYPT_INVALID_CIPHER`.
- **Dependencies:** `ltc_cipher_mutex`, `cipher_descriptor`, `TAB_SIZE`, error constants.
- **Integration role:** Guard helper before cipher operations that accept registry indices.
- **Risks:** Only checks slot presence (`name != NULL`), not descriptor integrity.
- **Study notes:** Track all call sites to see whether index validation is consistently enforced.

### `sources/gaming/wine/libs/tomcrypt/src/misc/crypt/crypt_find_cipher.c`
- **Purpose:** Name-based cipher lookup.
- **Important symbols/config:** `find_cipher(const char *name)`, `LTC_ARGCHK`, `XSTRCMP`.
- **Dependencies:** Cipher registry table + mutex.
- **Integration role:** Primary lookup path when user/API specifies cipher by string.
- **Risks:** Linear scan (`O(TAB_SIZE)`); duplicate names would resolve to first match.
- **Study notes:** Verify registration policy prevents conflicting names/IDs.

### `sources/gaming/wine/libs/tomcrypt/src/misc/crypt/crypt_find_cipher_any.c`
- **Purpose:** Flexible cipher lookup: name first, then capability-based fallback.
- **Important symbols/config:** `find_cipher_any(name, blocklen, keylen)` compares against `block_length` and `max_key_length`.
- **Dependencies:** `find_cipher`, cipher table/mutex.
- **Integration role:** Convenience selector when strict name lookup may fail.
- **Risks:** Fallback returns first qualifying entry, not “best” candidate; ordering-dependent behavior.
- **Study notes:** Check registration order in Wine/libtomcrypt init paths for deterministic selection.

### `sources/gaming/wine/libs/tomcrypt/src/misc/crypt/crypt_find_cipher_id.c`
- **Purpose:** Lookup cipher by numeric `ID`.
- **Important symbols/config:** `find_cipher_id(unsigned char ID)`.
- **Dependencies:** Cipher registry and mutex.
- **Integration role:** Needed for protocols/formats that encode cipher IDs rather than names.
- **Risks:** Finds by ID even in stale slots, then maps to `-1` if `name == NULL`; ID collisions rely on registration discipline.
- **Study notes:** Validate expected ID uniqueness across compiled-in cipher set.

### `sources/gaming/wine/libs/tomcrypt/src/misc/crypt/crypt_find_hash.c`
- **Purpose:** Name-based hash lookup.
- **Important symbols/config:** `find_hash(const char *name)`.
- **Dependencies:** `hash_descriptor`, `ltc_hash_mutex`, `XSTRCMP`, `LTC_ARGCHK`.
- **Integration role:** Entry point for hash selection by name.
- **Risks:** Linear search; first-match behavior if duplicate names exist.
- **Study notes:** Compare with cipher lookup patterns; behavior is intentionally parallel.

### `sources/gaming/wine/libs/tomcrypt/src/misc/crypt/crypt_find_hash_any.c`
- **Purpose:** Flexible hash selection by name or minimum digest length.
- **Important symbols/config:** `find_hash_any(name, digestlen)`; tracks smallest qualifying hash via `y` initialized to `MAXBLOCKSIZE+1`.
- **Dependencies:** `find_hash`, hash table/mutex, `MAXBLOCKSIZE`.
- **Integration role:** Adaptive fallback when specific hash name unavailable.
- **Risks:** Requires non-NULL `name` due to `LTC_ARGCHK`, so “digestlen-only” use is disallowed; fallback choice is size-based only.
- **Study notes:** Confirm whether non-NULL enforcement matches upstream API expectations.

### `sources/gaming/wine/libs/tomcrypt/src/misc/crypt/crypt_find_hash_id.c`
- **Purpose:** Lookup hash by numeric ID.
- **Important symbols/config:** `find_hash_id(unsigned char ID)`.
- **Dependencies:** Hash table + mutex.
- **Integration role:** Supports ID-driven hash negotiation/parsing.
- **Risks:** Same stale-slot pattern as cipher ID lookup (`name` used as validity gate after ID hit).
- **Study notes:** Check unregister behavior to see if IDs are scrubbed or can remain stale.

### `sources/gaming/wine/libs/tomcrypt/src/misc/crypt/crypt_find_hash_oid.c`
- **Purpose:** Finds hash descriptor matching ASN.1 OID content/length.
- **Important symbols/config:** `find_hash_oid(const unsigned long *ID, unsigned long IDlen)`, compares `OIDlen` + `XMEMCMP`.
- **Dependencies:** Hash table/mutex, OID fields in descriptor.
- **Integration role:** Important for certificate/signature code paths where hash is referenced by OID.
- **Risks:** Assumes `unsigned long` representation for OID elements; portability/endian concerns are external but relevant.
- **Study notes:** Review where descriptor OIDs are defined and how DER parsing normalizes IDs.

### `sources/gaming/wine/libs/tomcrypt/src/misc/crypt/crypt_find_prng.c`
- **Purpose:** Name-based PRNG lookup.
- **Important symbols/config:** `find_prng(const char *name)`.
- **Dependencies:** `prng_descriptor`, `ltc_prng_mutex`, `XSTRCMP`.
- **Integration role:** PRNG selector for APIs expecting named PRNGs.
- **Risks:** Linear scan; first-match semantics.
- **Study notes:** Check which PRNGs are registered by default in this Wine build.

### `sources/gaming/wine/libs/tomcrypt/src/misc/crypt/crypt_hash_descriptor.c`
- **Purpose:** Defines global hash registry array and mutex.
- **Important symbols/config:** `hash_descriptor[TAB_SIZE]` with zero/NULL initializer; `LTC_MUTEX_GLOBAL(ltc_hash_mutex)`.
- **Dependencies:** `tomcrypt.h`.
- **Integration role:** Shared backing store for all hash registry operations.
- **Risks:** Global mutable registry with lock-based synchronization only.
- **Study notes:** Compare descriptor field defaults with register/unregister assumptions.

### `sources/gaming/wine/libs/tomcrypt/src/misc/crypt/crypt_hash_is_valid.c`
- **Purpose:** Validates hash index.
- **Important symbols/config:** `hash_is_valid(int idx)` -> `CRYPT_OK`/`CRYPT_INVALID_HASH`.
- **Dependencies:** Hash table/mutex, `TAB_SIZE`.
- **Integration role:** Defensive check for index-based hash APIs.
- **Risks:** Validity predicate is minimal (`name != NULL`).
- **Study notes:** Identify whether call sites trust more than this function guarantees.

### `sources/gaming/wine/libs/tomcrypt/src/misc/crypt/crypt_inits.c`
- **Purpose:** Exposes helper initializers to set the global math backend descriptor.
- **Important symbols/config:** `init_LTM`, `init_TFM`, `init_GMP` compiled under `LTM_DESC`/`TFM_DESC`/`GMP_DESC`; each sets `ltc_mp`.
- **Dependencies:** Build-time backend macros and backend descriptors (`ltm_desc`, `tfm_desc`, `gmp_desc`).
- **Integration role:** Runtime selection hook for big-integer provider, useful for dynamic language bindings.
- **Risks:** Global backend switch is mutable; callers must ensure initialization order/thread safety.
- **Study notes:** Check whether Wine sets this once at startup or allows late switching.

### `sources/gaming/wine/libs/tomcrypt/src/misc/crypt/crypt_ltc_mp_descriptor.c`
- **Purpose:** Defines global `ltc_mp` and initializes it to zeros.
- **Important symbols/config:** `ltc_math_descriptor ltc_mp = { 0 };`.
- **Dependencies:** `ltc_math_descriptor` from `tomcrypt.h`.
- **Integration role:** Default uninitialized math backend state; later filled by init function or static assignment elsewhere.
- **Risks:** Using math-dependent APIs before backend init can fail/crash depending on callers.
- **Study notes:** Audit for mandatory backend initialization checks before public-key ops.

### `sources/gaming/wine/libs/tomcrypt/src/misc/crypt/crypt_prng_descriptor.c`
- **Purpose:** Defines global PRNG registry and mutex.
- **Important symbols/config:** `prng_descriptor[TAB_SIZE]` initialized with NULL name; `LTC_MUTEX_GLOBAL(ltc_prng_mutex)`.
- **Dependencies:** `tomcrypt.h`.
- **Integration role:** Backing table for PRNG lookup/register/validation.
- **Risks:** Same global mutable registry concerns as cipher/hash tables.
- **Study notes:** Confirm descriptor layout consistency with register/unregister memcmp/copy logic.

### `sources/gaming/wine/libs/tomcrypt/src/misc/crypt/crypt_prng_is_valid.c`
- **Purpose:** Validates PRNG index.
- **Important symbols/config:** `prng_is_valid(int idx)` returns `CRYPT_OK` or `CRYPT_INVALID_PRNG`.
- **Dependencies:** PRNG table/mutex, `TAB_SIZE`.
- **Integration role:** Defensive check for index-driven PRNG APIs.
- **Risks:** Minimal check (`name != NULL`) may not catch partially initialized entries.
- **Study notes:** Verify that registration always writes fully formed descriptors atomically under lock.

### `sources/gaming/wine/libs/tomcrypt/src/misc/crypt/crypt_prng_rng_descriptor.c`
- **Purpose:** Declares global RNG callback pointer when LTC RNG integration is enabled.
- **Important symbols/config:** Under `#ifdef LTC_PRNG_ENABLE_LTC_RNG`: `unsigned long (*ltc_rng)(unsigned char*, unsigned long, void (*callback)(void));`
- **Dependencies:** Compile-time macro and external assignment of `ltc_rng`.
- **Integration role:** Plug-in hook for entropy source used by PRNG subsystem.
- **Risks:** Null/unset function pointer if not initialized before use.
- **Study notes:** Locate where `ltc_rng` is assigned and whether fallback behavior exists.

### `sources/gaming/wine/libs/tomcrypt/src/misc/crypt/crypt_register_cipher.c`
- **Purpose:** Registers cipher descriptor into first free slot, or returns existing match by ID.
- **Important symbols/config:** `register_cipher(const struct ltc_cipher_descriptor *cipher)`; duplicate check by `ID`; insertion via `XMEMCPY`.
- **Dependencies:** Cipher table/mutex, `TAB_SIZE`.
- **Integration role:** Dynamic extension point for available ciphers.
- **Risks:** Duplicate detection uses only `ID`, not name/function pointer set; possible semantic collision if IDs reused.
- **Study notes:** Compare with hash/prng registration criteria (they use full-struct memcmp).

### `sources/gaming/wine/libs/tomcrypt/src/misc/crypt/crypt_register_hash.c`
- **Purpose:** Registers hash descriptor.
- **Important symbols/config:** `register_hash(const struct ltc_hash_descriptor *hash)`; duplicate detection via full-struct `XMEMCMP`; insert via `XMEMCPY`.
- **Dependencies:** Hash table/mutex.
- **Integration role:** Adds hash algorithms at runtime/init.
- **Risks:** Full-struct memcmp can be brittle with padding/uninitialized bytes; equivalent hashes may not deduplicate.
- **Study notes:** Check descriptor definitions for padding-sensitive fields.

### `sources/gaming/wine/libs/tomcrypt/src/misc/crypt/crypt_register_prng.c`
- **Purpose:** Registers PRNG descriptor.
- **Important symbols/config:** `register_prng(const struct ltc_prng_descriptor *prng)`; duplicate check by full-struct memcmp.
- **Dependencies:** PRNG table/mutex.
- **Integration role:** Runtime registration for PRNG implementations.
- **Risks:** Same padding/bytewise-equality caveat as hash registration.
- **Study notes:** Confirm whether descriptors are static const objects (reduces padding nondeterminism).

### `sources/gaming/wine/libs/tomcrypt/src/misc/crypt/crypt_unregister_cipher.c`
- **Purpose:** Removes a cipher descriptor from registry by full-struct match.
- **Important symbols/config:** `unregister_cipher(...)`; on match sets `name = NULL` and `ID = 255`.
- **Dependencies:** Cipher table/mutex, `XMEMCMP`.
- **Integration role:** Allows disabling/removing registered cipher entries.
- **Risks:** Only partially clears slot (other function pointers/data remain); relies on `name == NULL` as validity gate.
- **Study notes:** Verify whether stale fields are ever observable beyond guarded paths.

### `sources/gaming/wine/libs/tomcrypt/src/misc/crypt/crypt_unregister_hash.c`
- **Purpose:** Unregisters hash descriptor by full-struct match.
- **Important symbols/config:** `unregister_hash(...)`; clears `name` only.
- **Dependencies:** Hash table/mutex.
- **Integration role:** Dynamic hash removal.
- **Risks:** Leaves old ID/OID/function pointers in memory; validity relies entirely on `name`.
- **Study notes:** Compare with `find_hash_id` behavior to ensure stale IDs do not leak valid hits.

### `sources/gaming/wine/libs/tomcrypt/src/misc/crypt/crypt_unregister_prng.c`
- **Purpose:** Unregisters PRNG descriptor by full-struct match.
- **Important symbols/config:** `unregister_prng(...)`; clears `name` only.
- **Dependencies:** PRNG table/mutex.
- **Integration role:** Dynamic PRNG removal.
- **Risks:** Partial slot clearing; stale struct fields persist until overwritten.
- **Study notes:** Confirm callers ever unregister in practice, or if this is mainly API completeness.




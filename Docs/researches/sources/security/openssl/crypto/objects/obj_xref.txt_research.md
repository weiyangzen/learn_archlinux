# Research: sources/security/openssl/crypto/objects/obj_xref.txt

Source group: `group-026896-c3d81ecdcb97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/crypto/objects/README.md`
- **Purpose:** Defines `objects.txt` grammar and naming rules used to generate C object macros.
- **Important syntax:** OID rows (`1 2 3 : short : long`), `!Alias`, `!Cname`, `!module`, `!global`, `#` comments.
- **Key behavior:** Base C name selection depends on long-name character set; spaces/dashes/dots normalize to `_`.
- **Integration role:** Contract document for `objects.pl` parsing and for maintainers editing `objects.txt`.
- **Risks:** Misuse of `!module`/`!Cname` can silently alter emitted macro names and break ABI expectations.
- **Study notes:** This is the canonical place to understand why generated names may differ from visible short/long names.

## FILE: `sources/security/openssl/crypto/objects/build.info`
- **Purpose:** Declares object-module sources linked into `libcrypto`.
- **Important config:** `SOURCE[../../libcrypto] = o_names.c obj_dat.c obj_lib.c obj_err.c obj_xref.c`.
- **Dependencies:** OpenSSL build system metadata format (`build.info`).
- **Integration role:** Ensures object registry, lookup, duplication, errors, and sig-xref logic are compiled into libcrypto.
- **Risks:** Missing/extra source entries produce link gaps or dead code.
- **Study notes:** Generated headers (`obj_dat.h`, `obj_xref.h`) are consumed by listed `.c` files, not listed directly here.

## FILE: `sources/security/openssl/crypto/objects/o_names.c`
- **Purpose:** Runtime name registry (`OBJ_NAME_*`) using a hash table keyed by `(name,type)`.
- **Important symbols:** `names_lh`, `name_funcs_stack`, `OBJ_NAME_new_index`, `OBJ_NAME_add/get/remove`, `OBJ_NAME_cleanup`.
- **Dependencies:** `LHASH`, `STACK_OF`, thread primitives (`CRYPTO_RWLOCK`, `CRYPTO_ONCE`), `obj_local.h`.
- **Integration role:** Supports dynamic algorithm/name mapping and alias resolution outside static OID tables.
- **Risks:** Alias-chain cap (`>10`) avoids loops but can hide deep/bad aliasing; cleanup mutates global state and must be sequencing-safe; callback free semantics are non-obvious (3-arg free hook).
- **Study notes:** Compare `OBJ_NAME` path (name/type registry) vs `OBJ_*` ASN.1 OID path in `obj_dat.c`; they are related but separate subsystems.

## FILE: `sources/security/openssl/crypto/objects/obj_compat.h`
- **Purpose:** Deprecated macro compatibility layer mapping legacy symbol names to current ones.
- **Important symbols:** `SN_/NID_/OBJ_...` alias `#define`s, guarded by `#ifndef OPENSSL_NO_DEPRECATED_3_0`.
- **Dependencies:** Public object macro namespace from generated headers.
- **Integration role:** Preserves source compatibility for callers using older GOST/Grasshopper naming.
- **Risks:** Name collisions/confusion during migration; behavior depends on deprecation compile flags.
- **Study notes:** No runtime logic; purely preprocessor-level API continuity.

## FILE: `sources/security/openssl/crypto/objects/obj_dat.c`
- **Purpose:** Core OID/NID conversion, lookup, creation, registration, and textual encoding/decoding.
- **Important symbols:** `OBJ_nid2obj/sn/ln`, `OBJ_sn2nid`, `OBJ_ln2nid`, `OBJ_txt2obj`, `OBJ_obj2txt`, `OBJ_create`, `OBJ_add_object`, `OBJ_new_nid`, `ossl_obj_cleanup_int`.
- **Dependencies:** Generated `obj_dat.h` arrays (`nid_objs`, `sn_objs`, `ln_objs`, `obj_objs`), ASN.1/BIGNUM helpers, lhash, thread locks, optional config autoload.
- **Integration role:** Bridge between static compile-time object universe and runtime-added objects (`added` hash).
- **Risks:** Global mutable registry with locking complexity; conflict semantics intentionally immutable but subtle; malformed OID text/binary handling must remain strict; object lifetime and flags are delicate in cleanup paths.
- **Study notes:** `add_object()` split between indirect (`OBJ_create`) and direct (`OBJ_add_object`) paths is key to NID assignment and conflict rules.

## FILE: `sources/security/openssl/crypto/objects/obj_dat.pl`
- **Purpose:** Generates `obj_dat.h` from macro definitions (typically from generated `obj_mac.h`).
- **Important symbols/flow:** `der_it()` DER encoder, duplicate SN/LN warnings, recursive OBJ expansion, emission of `so[]`, `nid_objs[]`, `sn_objs[]`, `ln_objs[]`, `obj_objs[]`.
- **Dependencies:** Perl runtime, `OpenSSL::copyright`.
- **Integration role:** Produces sorted/static lookup tables used by `obj_dat.c` binary search helpers.
- **Risks:** Input define inconsistencies propagate to generated tables; duplicate names only warn; ordering assumptions affect bsearch correctness and reproducibility.
- **Study notes:** `obj_objs` sorting is by DER length then bytes, not lexical OID text.

## FILE: `sources/security/openssl/crypto/objects/obj_err.c`
- **Purpose:** Registers OBJ library reason strings with OpenSSL error subsystem.
- **Important symbols:** `OBJ_str_reasons`, `ossl_err_load_OBJ_strings`.
- **Dependencies:** `ERR_*` APIs, generated/declared reason codes.
- **Integration role:** Provides human-readable diagnostics for object-layer failures.
- **Risks:** Minimal; stale generated content if reason codes evolve without regeneration.
- **Study notes:** Guarded by `OPENSSL_NO_ERR`; runtime no-op if error strings already loaded.

## FILE: `sources/security/openssl/crypto/objects/obj_lib.c`
- **Purpose:** Utility primitives for ASN1_OBJECT duplication and comparison.
- **Important symbols:** `OBJ_dup`, `OBJ_cmp`.
- **Dependencies:** ASN.1 object allocation/free internals, memory helpers.
- **Integration role:** Shared low-level operations used by object registration and lookup logic.
- **Risks:** Mixed static/dynamic object semantics are subtle; `OBJ_dup` may return original pointer for non-dynamic objects.
- **Study notes:** `OBJ_cmp` compares DER bytes only (length+data), not names/NIDs.

## FILE: `sources/security/openssl/crypto/objects/obj_local.h`
- **Purpose:** Internal type declarations/macros for object module hash/stack structures.
- **Important symbols:** `NAME_FUNCS`, `DEFINE_STACK_OF(NAME_FUNCS)`, `DEFINE_LHASH_OF_EX(OBJ_NAME)`, `ADDED_OBJ`.
- **Dependencies:** OpenSSL lhash/safestack/object headers.
- **Integration role:** Shared internal ABI for `o_names.c` and `obj_dat.c`.
- **Risks:** Structural changes here ripple into multiple C units; must stay internal-only.
- **Study notes:** Captures per-name-type hashing/comparison/free customization contract.

## FILE: `sources/security/openssl/crypto/objects/obj_mac.num`
- **Purpose:** Canonical mapping of symbolic object names to numeric NIDs.
- **Important content:** Large flat table (`name <tab> number`) including classical, modern, and PQC identifiers.
- **Dependencies:** Consumed by generators (`objects.pl`, `objxref.pl`).
- **Integration role:** Stabilizes NID assignments across releases/builds.
- **Risks:** Renumbering or duplicate insertion is high-impact ABI/API break; merge conflicts are likely in active branches.
- **Study notes:** Treat as authoritative index; many downstream generated artifacts depend on exact numeric continuity.

## FILE: `sources/security/openssl/crypto/objects/obj_xref.c`
- **Purpose:** Signature OID cross-reference runtime API between signature NID, digest NID, and pkey NID.
- **Important symbols:** `OBJ_find_sigid_algs`, `OBJ_find_sigid_by_algs`, `OBJ_add_sigid`, `OBJ_sigid_free`, `sig_app`, `sigx_app`.
- **Dependencies:** Generated `obj_xref.h` static tables plus dynamic stacks and lock.
- **Integration role:** Used where OpenSSL needs canonical mapping/signature-method resolution.
- **Risks:** Dynamic additions rely on sorted stacks after push; lock discipline is critical; `undef` digest semantics intentionally special-cased and easy to misuse.
- **Study notes:** Two lookup directions exist with different data structures (`sigoid_srt` vs `sigoid_srt_xref`).

## FILE: `sources/security/openssl/crypto/objects/obj_xref.h`
- **Purpose:** Generated static signature cross-reference tables.
- **Important symbols:** `nid_triple`, `sigoid_srt[]`, `sigoid_srt_xref[]`.
- **Dependencies:** Generated from `obj_xref.txt` + `obj_mac.num` via `objxref.pl`.
- **Integration role:** Compile-time fast path for sig<->digest/pkey mapping before consulting runtime-added mappings.
- **Risks:** Manual edits are forbidden; generation mismatch can desync ordering assumptions used by bsearch.
- **Study notes:** `sigoid_srt_xref` excludes entries with `undef` components for reverse-lookup behavior.

## FILE: `sources/security/openssl/crypto/objects/obj_xref.txt`
- **Purpose:** Source-of-truth declarative triples: `signatureOID digestOID pkeyOID`.
- **Important content:** RSA/DSA/ECDSA/GOST/SM2 mappings; explicit `undef` digest cases (e.g., EdDSA, PSS, ML-DSA/SLH-DSA).
- **Dependencies:** Valid names must exist in `obj_mac.num`.
- **Integration role:** Input to `objxref.pl` for generating `obj_xref.h`.
- **Risks:** Bad/unknown tokens fail generation; semantic mistakes can break algorithm identification.
- **Study notes:** Comments explain why some entries are excluded from reverse lookup.

## FILE: `sources/security/openssl/crypto/objects/objects.pl`
- **Purpose:** Parses `objects.txt` + `obj_mac.num` to generate object macro header (`obj_mac.h`-style output).
- **Important symbols/flow:** command parsing (`!module`, `!global`, `!Cname`, `!Alias`), `process_oid`, duplicate checks, optional `-n` dump mode.
- **Dependencies:** Perl + OpenSSL helper module.
- **Integration role:** Central compiler from human-edited OID definitions into C preprocessor constants (`SN_`, `LN_`, `NID_`, `OBJ_`).
- **Risks:** Parser is permissive in places and stateful (`$module`, `$Cname`), so small syntax mistakes can cause widespread naming shifts; hard failures on undefined identifiers/duplicates.
- **Study notes:** Implements the behavior documented in `README.md`; this script is the operational truth.

## FILE: `sources/security/openssl/crypto/objects/objects.txt`
- **Purpose:** Master declarative OID/name catalog for OpenSSL object identifiers.
- **Important content:** Hierarchical OID arcs, aliases, module scoping, explicit C-name overrides, synthetic non-OID NIDs, legacy + modern + PQC identifiers.
- **Dependencies:** Parsed by `objects.pl`; semantics defined by `README.md`.
- **Integration role:** Primary human-maintained dataset feeding all object macro/table generation.
- **Risks:** Extremely high blast radius; ordering/name collisions, alias misuse, or arc mistakes can alter generated symbols/NIDs and downstream cryptographic dispatch behavior.
- **Study notes:** Includes many compatibility-preserving quirks (deprecated names, no-OID synthetic entries) that are intentional and should not be “cleaned up” casually.

## FILE: `sources/security/openssl/crypto/objects/objxref.pl`
- **Purpose:** Generates `obj_xref.h` from `obj_mac.num` and `obj_xref.txt`.
- **Important symbols/flow:** `check_oid` validation, sort by sign NID (`sigoid_srt`) and by digest/pkey (`sigoid_srt_xref`), excludes `undef` pairs from reverse table.
- **Dependencies:** Perl + OpenSSL helper module, consistent input tokens.
- **Integration role:** Build-time compiler for signature cross-reference data consumed by `obj_xref.c`.
- **Risks:** Input drift causes generation failure; ordering logic is security-relevant for correct bsearch results.
- **Study notes:** Separation of forward/reverse tables mirrors runtime API semantics and special handling of digestless signature schemes.


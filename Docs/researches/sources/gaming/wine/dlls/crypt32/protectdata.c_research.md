# Research: sources/gaming/wine/dlls/crypt32/protectdata.c

Source group: `group-018569-01aeba854bd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/crypt32/oid.c`
- **Purpose:** Implements OID function registration/lookup plus OID metadata (name/algid/group) management for `crypt32`.
- **Key symbols/config:** `OIDFunctionSet`, `OIDFunction`, `FuncAddr`, global `funcSets` + `oidInfo` lists, `crypt_oid_init()/crypt_oid_free()`, large static `oidInfoConstructors[]`.
- **Behavior:** Resolves OID handlers from in-memory registrations first, then HKLM registry (`Software\Microsoft\Cryptography\OID\...`), supports default DLL lists, OID info register/unregister/enumerate/find, and localized store-name mappings.
- **Dependencies:** Win32 registry APIs, dynamic loading (`LoadLibraryW`/`GetProcAddress`), Wine list/critical-section primitives, `crypt32_private.h` globals (`hInstance`, memory allocators).
- **Integration role:** Core routing layer used by other crypt32 subsystems that discover encoding/OID-specific handlers and algorithm metadata.
- **Risks/notes:** Multiple `FIXME`s around DLL unload/refcount semantics; registry is authoritative for many lookups; potential bug in `read_oid_info()` for `CNGExtraAlgid` length variable use; data lifetime often tied to DLL lifetime (no per-set free API).

### `sources/gaming/wine/dlls/crypt32/pfx.c`
- **Purpose:** Implements PKCS#12 import/export (`PFXImportCertStore`, `PFXExportCertStoreEx`) with Wine backend bridges.
- **Key symbols/config:** `import_key()`, `set_key_context()`, `set_key_prov_info()`, `export_capi_key()`, backend calls via `CRYPT32_CALL(open_cert_store/import_store_cert/import_store_key/export_cert_store)`.
- **Behavior:** Imports certs into memory store, optionally binds private key context/provider info; exports certificate and (optionally) one private key blob (CNG or converted CAPI RSA blob).
- **Dependencies:** CryptoAPI (`CryptAcquireContext`, `CryptImportKey`), CNG (`NCryptExportKey`), certificate property APIs, Wine Unix bridge entrypoints.
- **Integration role:** PKCS#12 boundary between Windows-facing APIs and platform-specific key/cert storage implementation.
- **Risks/notes:** `PFXVerifyPassword` is stub (`FALSE`); `PKCS12_ALWAYS_CNG_KSP` ignored; export path handles only first cert/key context; key persistence behavior differs by flags and may not match full Windows semantics.

### `sources/gaming/wine/dlls/crypt32/proplist.c`
- **Purpose:** Thread-safe in-memory property bag for certificate/CRL/CTL contexts.
- **Key symbols/config:** `CONTEXT_PROPERTY_LIST`, `CONTEXT_PROPERTY`, CRUD helpers and ID enumeration.
- **Behavior:** Stores arbitrary property blobs by `propID`, supports set/find/remove/copy and next-ID enumeration.
- **Dependencies:** Wine list + critical sections, `CryptMemAlloc/Free`.
- **Integration role:** Reusable utility used by context implementations to track extra properties.
- **Risks/notes:** Linear scans for all operations (`O(n)`); enum function explicitly notes inefficiency; callers must respect returned blob lifetime (internal storage pointer).

### `sources/gaming/wine/dlls/crypt32/protectdata.c`
- **Purpose:** Wine implementation of `CryptProtectData` / `CryptUnprotectData` (DPAPI-like blob format and symmetric encryption flow).
- **Key symbols/config:** `protect_data_t` serialized layout, constants for SHA1/3DES/salt length, `crypt32_protectdata_secret`, serialization/unserialization helpers.
- **Behavior:** Derives key from username + static secret + salt (+ optional entropy), encrypts data, stores hash fingerprint; decrypt validates structure + hash.
- **Dependencies:** CryptoAPI hash/key/encrypt APIs, `LocalAlloc`, `GetUserNameA`.
- **Integration role:** Provides application-facing data-protection API compatibility for Wine-created blobs.
- **Risks/notes:** Not Windows-compatible by design for opaque format; rejects non-Wine blobs via magic marker; uses static built-in secret and username-derived material; prompt/flags largely ignored.

### `sources/gaming/wine/dlls/crypt32/provstore.c`
- **Purpose:** Provider-store wrapper that combines provider callbacks with an internal memory store.
- **Key symbols/config:** `WINE_PROVIDERSTORE`, `ProvStoreVtbl`, `CRYPT_ProvCreateStore()`, `CRYPT_ProvOpenStore()`.
- **Behavior:** Delegates writes/deletes/control to provider function table (`CERT_STORE_PROV_INFO`) while enumerating/holding data in `memStore`.
- **Dependencies:** OID function loading (`CryptGetOIDFunctionAddress`), cert store vtable interfaces from `crypt32_private.h`.
- **Integration role:** Generic adaptor for pluggable store providers (registry, file, custom providers).
- **Risks/notes:** “Dirty trick” rewrites returned context `hCertStore`; `ProvStore_releaseContext()` asserts unreachable; callback completeness/behavior depends on provider implementation.

### `sources/gaming/wine/dlls/crypt32/regstore.c`
- **Purpose:** Registry-backed certificate store provider with in-memory cache and deferred persistence.
- **Key symbols/config:** `WINE_REGSTOREINFO`, hash-to-subkey naming (`CRYPT_HashToStr`), delete queues (`certsToDelete/crlsToDelete/ctlsToDelete`), control ops.
- **Behavior:** Reads serialized contexts from `Certificates/CRLs/CTLs` subkeys, tracks dirty state, writes back on commit/close, supports resync via registry change notification event.
- **Dependencies:** Winreg APIs, serialization helpers (`CRYPT_ReadSerializedElement`, `CRYPT_SerializeContextToReg`), provider wrapper (`CRYPT_ProvCreateStore`).
- **Integration role:** Implements `CERT_STORE_PROV_REG`-style persistence semantics inside crypt32.
- **Risks/notes:** Some control modes are stubs; delete/write durability depends on flush timing; concurrent updates rely on coarse critical section + event signaling.

### `sources/gaming/wine/dlls/crypt32/rootstore.c`
- **Purpose:** Bootstraps and synchronizes trusted root certs into registry-backed root store.
- **Key symbols/config:** hardcoded Microsoft root cert blobs (`msRootCerts[]`), import tracking key `Software\Wine\HostImportedCertificates`, `CRYPT_ImportSystemRootCertsToReg()`.
- **Behavior:** Loads cached root store, adds built-in roots, imports host roots via backend enumeration, validates chain policy before persisting new host roots, removes host-imported roots that disappeared.
- **Dependencies:** Chain engine (`CRYPT_CreateChainEngine`, `CertGetCertificateChain`), registry helpers from `regstore.c`, backend `enum_root_certs`.
- **Integration role:** Ensures Wine root store has baseline trust anchors and host trust alignment.
- **Risks/notes:** Trust filtering allows specific error classes; relies on import-tracking registry state for deletions; static one-time import gating via semaphore/flag can hide runtime changes until resync path.

### `sources/gaming/wine/dlls/crypt32/serialize.c`
- **Purpose:** Serializes/deserializes cert/CRL/CTL contexts and properties; implements `CertSaveStore` and add-from-serialized APIs.
- **Key symbols/config:** `WINE_CERT_PROP_HEADER`, `CRYPT_SerializeStoreElement`, `CRYPT_ReadSerializedElement`, `CertSaveStore`, PKCS7 save helpers.
- **Behavior:** Encodes context plus properties (including custom handling for `CERT_KEY_PROV_INFO_PROP_ID`), reads file/blob serialized store format (`CERT` header), supports save as serialized store or PKCS7.
- **Dependencies:** context interfaces (`pCertInterface/pCRLInterface/pCTLInterface`), ASN.1 CMS encoding helper, Win32 file I/O.
- **Integration role:** Common persistence/interchange layer used by registry store, file store operations, and serialized add APIs.
- **Risks/notes:** Property parsing is permissive but failure-prone on malformed data; unknown property handling is selective; hash properties are intentionally recomputed/cleared on add.

### `sources/gaming/wine/dlls/crypt32/sip.c`
- **Purpose:** SIP (Subject Interface Package) provider registration, lookup, caching, and dispatch for signed content workflows.
- **Key symbols/config:** registry paths under `...CryptSIPDll*`, `CryptSIPAddProvider/RemoveProvider`, `CryptSIPLoad`, global SIP cache (`providers` list + lock).
- **Behavior:** Adds/removes provider function bindings in registry, determines subject GUID from file signatures/headers or SIP probing (`IsMyFileType`/`IsMyFileType2`), loads provider DLL funcs, dispatches API calls through cached provider.
- **Dependencies:** Winreg, dynamic loading, `mssip.h` dispatch types, Wine list/critical sections.
- **Integration role:** Indirection layer enabling pluggable file-type signing/verification backends.
- **Risks/notes:** Loads DLL/function names from registry (trust boundary); file-type heuristics are coarse for some formats; `CryptSIPRetrieveSubjectGuidForCatalogFile` is stub/failing.


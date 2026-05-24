# Research: sources/gaming/wine/dlls/crypt32/unixlib.c

Source group: `group-018570-cb662cf118a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/crypt32/store.c`

**Purpose**
- Core certificate-store plumbing for Wine `crypt32`: provider dispatch (`CertOpenStore`), in-memory store implementation, system/registry store open helpers, CRUD/enumeration APIs for cert/CRL/CTL contexts, and store property/control wrappers.

**Important symbols / configuration**
- `WINE_CONTEXT_INTERFACE` instances: `gCertInterface`, `gCRLInterface`, `gCTLInterface` define per-context-type operations (create/add/find/enum/property/serialize/delete/dup/free).
- `WINE_MEMSTORE` + `MemStoreVtbl`: thread-safe in-memory store with lists for certs/crls/ctls and critical-section guarded mutation.
- `CRYPT_InitStore` / `CRYPT_FreeStore`: shared store lifecycle init/free.
- `CertOpenStore`: provider multiplexer for memory, file, PKCS7, serialized, registry, collection, system, physical, and fallback provider (`CRYPT_ProvOpenStore`).
- `I_CertUpdateStore`: “semi-stub” sync routine that removes missing contexts and imports from second store.
- Multiple `FIXME`/stubbed paths: physical store APIs, several system-store locations, some flags/control behaviors.

**Dependencies**
- Win32 CryptoAPI and registry APIs (`CryptMsg*`, `Cert*`, `Reg*`, `CryptReleaseContext`).
- Internal crypt32 abstractions from `crypt32_private.h` (`WINECRYPT_CERTSTORE`, `context_t`, property list helpers, provider helpers).

**Integration role**
- Acts as the central bridge between public CryptoAPI store calls and backend provider implementations.
- Supplies default memory-store behavior reused by higher-level providers/collections.
- Coordinates commit hooks via `CertControlStore(... COMMIT ...)` after mutating operations.

**Risks / edge cases**
- Stubbed provider/location paths can diverge from Windows behavior.
- Subtle context lifetime logic (`deleted_from_store`, refcount, deferred free) is concurrency-sensitive.
- Error-code compatibility varies by code path (notably system vs system-registry opens).
- `I_CertUpdateStore` is incomplete and may miss full semantic parity.

**Study notes**
- Trace call flow: `CertOpenStore` -> selected `openFunc` -> store vtbl ops.
- Focus on `MemStore_*` lifecycle and deletion semantics before changing enumeration/add-replace behavior.
- Compare system store location handling and `FIXME` cases against expected Windows matrix.

---

## `sources/gaming/wine/dlls/crypt32/str.c`

**Purpose**
- String conversion/parsing layer for certificate names and RDN values: ANSI/Wide wrappers, X.500 name formatting, X.500 string parsing/encoding, and display-name extraction (`CertGetNameString*`).

**Important symbols / configuration**
- `CertRDNValueToStrA/W`, `rdn_value_to_strW`, `quote_rdn_value_to_str_w`: convert typed RDN blobs to text with quoting/escaping rules.
- `cert_name_to_str_with_indent` + `CertNameToStrA/W`: decode `X509_NAME`, format separators/order (`CERT_NAME_STR_*` flags), optional indentation for CRLF style.
- `CertStrToNameA/W`: tokenize key/value pairs, map attribute names via `CryptFindOIDInfo`, encode into `CERT_NAME_INFO` then `X509_NAME`.
- Helpers: `KeynameKeeper`, token scanners (`CRYPT_GetNextKeyW`, `CRYPT_GetNextValueW`), value encoders (`CRYPT_EncodeValue*`).
- `CertGetNameStringW` switch over name types (email, RDN, attr, simple/friendly display, DNS, URL), alt-name extension fallback logic, `CERT_NAME_SEARCH_ALL_NAMES_FLAG` handling.

**Dependencies**
- Crypto encode/decode APIs (`CryptDecodeObjectEx`, `CryptEncodeObjectEx`), OID lookup (`CryptFindOIDInfo`), extension helpers (`CertFindExtension`, `CertFindRDNAttr`).
- NLS conversions (`MultiByteToWideChar`, `WideCharToMultiByte`).
- Internal allocators (`CryptMemAlloc/Realloc/Free`), plus `LocalFree` for decode-allocated structures.

**Integration role**
- Provides user-visible name formatting/parsing behavior used across cert import/display/validation surfaces.
- Normalizes ANSI entry points through Wide implementations for consistency.
- Implements important compatibility behavior for display name precedence and alt-name fallbacks.

**Risks / edge cases**
- Some string-type handling is incomplete (`FIXME` on unsupported types/flags).
- UTF8/BMP treatment appears simplified in places (direct WCHAR copying path), so encoding nuances may differ from strict expectations.
- Quote/separator parsing is fragile area (escaped quotes, mixed separators, malformed X500 input).
- `CERT_NAME_SEARCH_ALL_NAMES_FLAG` has type-limited support and special null-termination behavior.

**Study notes**
- Build tests around round-trip `CertNameToStrW` <-> `CertStrToNameW` for quoting/separators.
- Verify behavior differences across `CERT_NAME_STR_*` combinations and invalid input error pointers.
- Inspect DNS “all names” concatenation format and buffer-length semantics carefully.

---

## `sources/gaming/wine/dlls/crypt32/unixlib.c`

**Purpose**
- Unix-side crypt32 support module: dynamic GnuTLS-backed PKCS#12 import/export, private key/cert extraction, system root certificate enumeration/loading from OS locations, and unix-call dispatch (including WoW64 shims).

**Important symbols / configuration**
- `process_attach`/`process_detach`: load/unload `libgnutls`, resolve symbols, init/deinit global state, optional debug logging.
- PKCS#12 pipeline:
  - `open_cert_store` parses PFX, verifies MAC, extracts cert chain and optional RSA key.
  - `parse_pkcs12_*` helpers iterate/decrypt bags and import cert/key entries.
  - `import_store_key` exports key into Windows PRIVATEKEYBLOB layout.
  - `import_store_cert` exports chain certs as DER.
  - `export_cert_store` builds PKCS#12 from DER cert + `BCRYPT_RSAFULLPRIVATE_MAGIC` key blob, generates SHA-256 MAC.
- Root cert loading:
  - PEM/base64 decode helpers (`decodeBase64Byte`, `base64_to_cert`).
  - file/dir scanners over known paths (`CRYPT_knownLocations`), plus macOS Security framework branch.
  - `enum_root_certs` drains a global list one cert per call.
- Dispatch tables: `__wine_unix_call_funcs` and `__wine_unix_call_wow64_funcs`.

**Dependencies**
- POSIX APIs (`open`, `fstat`, `opendir/readdir`, `dlopen/dlsym`, stdlib).
- Optional `libgnutls` API set (`SONAME_LIBGNUTLS` build-time gate).
- macOS Security.framework APIs under `__APPLE__`.
- Wine unix-call interface and NTSTATUS contracts.

**Integration role**
- Provides the platform bridge for crypt32 operations that depend on native Unix libraries/filesystem trust stores.
- Feeds Windows-side crypt32 with parsed PFX contents and discovered root certificates.
- Keeps behavior available under WoW64 via pointer-marshalling wrappers.

**Risks / edge cases**
- Hard dependency on GnuTLS for PFX features; unavailable library returns `STATUS_DLL_NOT_FOUND`.
- Password conversion is ASCII-only (`password_to_ascii` warns on non-ASCII), potentially mismatching real-world PFX passwords.
- Key support is RSA-focused; non-RSA keys explicitly unsupported in import path.
- Root cert discovery is heuristic path-based on non-Apple systems; coverage may vary by distro/container.
- Global root list and one-time load state are static/global and may have concurrency/lifecycle implications.

**Study notes**
- Validate PKCS#12 interoperability against Windows for non-ASCII passwords and ECC keys.
- Review blob layout assumptions in `import_store_key`/`export_cert_store` (endianness, field sizes, bounds).
- Add/inspect tests for malformed PEM/base64 handling and mixed directory/file trust stores.


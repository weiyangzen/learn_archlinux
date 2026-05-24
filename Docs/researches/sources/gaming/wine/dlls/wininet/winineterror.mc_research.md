# Research: sources/gaming/wine/dlls/wininet/winineterror.mc

Source group: `group-019779-aae8ffb8e955`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wininet/urlcache.c`

**Purpose**
- Implements most WinINet URL cache behavior in Wine: container initialization, `index.dat` management, cache entry CRUD, enumeration, lock/unlock semantics, cache cleanup/eviction, A/W API wrappers, and part of cache config APIs.

**Important symbols/configuration**
- On-disk format constants: `ENTRY_START_OFFSET`, `BLOCKSIZE`, allocation table ranges, hash table sizing (`HASHTABLE_SIZE`, `HASHTABLE_NUM_ENTRIES`), signatures (`URL_SIGNATURE`, `HASH_SIGNATURE`, `LEAK_SIGNATURE`).
- Core structs: `urlcache_header`, `entry_url`, `entry_hash_table`, `cache_container`, `find_handle`.
- Global state: `UrlContainers` list, `free_cache_running` semaphore, `dll_unload_event`.
- Container defaults initialized from shell folders:
  - content (`""`, `NORMAL_CACHE_ENTRY`)
  - history (`"Visited:"`, `URLHISTORY_CACHE_ENTRY`)
  - cookies (`"Cookie:"`, `COOKIE_CACHE_ENTRY`).
- Registry influence: `HKCU\Software\Microsoft\Windows\CurrentVersion\Internet Settings\Cache\Content\CacheLimit`.

**Dependencies**
- Win32 file/mapping/sync APIs (`CreateFileW`, `CreateFileMappingW`, `MapViewOfFile`, `CreateMutexW`, etc.).
- Shell APIs (`SHGetSpecialFolderPathW`, `SHFileOperationW`) for cache location and full cleanup.
- URL helpers (`InternetCrackUrlA/W`, `IdnToAscii`, `IdnToUnicode`) for Unicode/punycode handling.
- Wine internals (`list`, `debugstr_*`, `INTERNET_SetLastError` patterns in nearby codebase).

**Integration role**
- Backend for exported cache APIs listed in `wininet.spec` (`Get/Set/Commit/Delete/Retrieve/Unlock/Find*UrlCacheEntry*`, `FreeUrlCacheSpace*`, `IsUrlCacheEntryExpired*`, etc.).
- Maintains compatibility layer between ANSI/Unicode callers and UTF-8 internal URL storage.
- Provides cache pressure handling by asynchronous `FreeUrlCacheSpaceW(NULL, 20, 0)` trigger when usage exceeds limit.

**Risks / gaps**
- Multiple APIs are stubs or semi-stubs (cache groups, container management, extended enum APIs, header-data APIs), so app compatibility is incomplete.
- Hash lookup collision handling is weak: `urlcache_find_hash_entry` admits it may return wrong entry without URL verification.
- Fragile concurrency points: entry locking encoded in hash key flags + `use_count`, with time-based stale unlock heuristic (1 day).
- Some behavior intentionally diverges from native (stream handle allocation scheme, partial ratings logic).
- Possible bug risk: `urlcache_entry_delete` checks `if(!urlcache_delete_file(...))` although helper returns Win32 error codes (`ERROR_SUCCESS` = 0), so success path enters the `!` branch by design but is non-obvious and easy to misuse.
- Mixed encoding paths (`CP_UTF8`, `CP_ACP`) may produce edge-case mismatches for filenames/extensions and headers.

**Study notes**
- If researching correctness, trace lifecycle: `CreateUrlCacheEntry*` -> filesystem file -> `CommitUrlCacheEntry*` -> hash insert -> `Retrieve*` lock -> `Unlock*`/pending delete.
- Validate on-disk assumptions around `index.dat` growth/validation (`cache_container_is_valid`, remap-on-size-change logic).
- Compare with native for: sticky entry eviction semantics, `GET_INSTALLED_ENTRY` handling differences, and enumeration output ordering.


## `sources/gaming/wine/dlls/wininet/utility.c`

**Purpose**
- Provides networking utility helpers used by WinINet internals: hostname resolution/socket connect sequencing and asynchronous status callback dispatch.

**Important symbols/configuration**
- `GetAddress`: resolves host to linked `server_addr_t` list from `GetAddrInfoW`, fills printable address string.
- `create_connect_socket` + `try_create_connect_socket`: non-blocking connect with timeout via `select`; reorders address list to prefer last successful endpoint.
- `INTERNET_SendCallback`: central callback emitter with status-specific payload conversion/cloning.
- `get_callback_name`/`debugstr_status_info`: debug helpers for readable tracing.

**Dependencies**
- Winsock (`GetAddrInfoW`, `socket`, `connect`, `ioctlsocket`, `select`, `getsockopt`, `inet_ntop`).
- Win32 timing (`QueryPerformanceCounter/Frequency`) for timeout budget over multiple addresses.
- WinINet object model (`object_header_t`, `lpfnStatusCB`, `INET_CALLBACKW`).

**Integration role**
- Used by higher-level protocol code (HTTP/FTP/etc.) to establish connections and send standardized WinINet status callbacks to client code.

**Risks / gaps**
- Callback payload conversion allocates memory per event; failures silently degrade (e.g., unresolved conversion cases) rather than hard-fail.
- Timeout math is global across candidate addresses, which is good, but can still be sensitive to clock granularity and long DNS result lists.
- Address list reordering mutates caller-provided list; callers must tolerate that side effect.

**Study notes**
- Verify callback encoding expectations carefully (`INET_CALLBACKW` branches) when debugging mixed A/W consumers.
- For connection failures, inspect both immediate `connect` errors and `SO_ERROR` after `select`.


## `sources/gaming/wine/dlls/wininet/wininet.rc`

**Purpose**
- Defines WinINet user-facing resources: strings and dialogs for LAN naming, authentication prompts, and invalid certificate warnings.

**Important symbols/configuration**
- String table IDs for certificate details/errors (`IDS_CERT_*`) and LAN text.
- Dialog templates:
  - `IDD_PROXYDLG` (“Enter Network Password”)
  - `IDD_AUTHDLG` (“Authentication Required”)
  - `IDD_INVCERTDLG` (“Security Warning”)
- Uses shared control IDs like `IDC_USERNAME`, `IDC_PASSWORD`, `IDC_REALM`, `IDC_SAVEPASSWORD`.

**Dependencies**
- `resource.h` for symbol IDs.
- Localization pipeline via `#pragma makedep po`.

**Integration role**
- UI resources consumed by WinINet dialog/credential/certificate-warning code paths elsewhere in the DLL.

**Risks / gaps**
- Hardcoded English in this file; localization depends on external PO/resource generation flow.
- “Save password (insecure)” text indicates intentionally weak storage path; security UX parity with Windows may differ.

**Study notes**
- Map resource IDs to call sites in UI-triggering code when auditing auth/cert flows.


## `sources/gaming/wine/dlls/wininet/wininet.spec`

**Purpose**
- Export definition map for `wininet.dll`: ordinals, calling conventions, aliases, private exports, and stub declarations.

**Important symbols/configuration**
- Declares many cache APIs implemented in `urlcache.c` and marks others as `stub`.
- Mixed export styles:
  - named `@ stdcall ...`
  - ordinal `-noname`
  - aliasing (e.g., `DeleteUrlCacheEntry` -> `DeleteUrlCacheEntryA`).
- Contains many protocol, cookie, security, proxy, and utility exports beyond cache scope.

**Dependencies**
- Must stay synchronized with C implementations and signatures in headers; ABI mismatch here breaks callers immediately.

**Integration role**
- Contract boundary for Wine’s WinINet compatibility. Determines what external apps can link/call and whether calls reach real code or stubs.

**Risks / gaps**
- Large stub surface means runtime behavior may “exist but not function.”
- Signature drift risk: incorrect parameter types/order here can cause silent corruption/crashes in caller interactions.

**Study notes**
- When triaging app issues, confirm first whether target API is real vs stub in this spec file.


## `sources/gaming/wine/dlls/wininet/winineterror.mc`

**Purpose**
- Message compiler source defining selected WinINet error message text mappings.

**Important symbols/configuration**
- `LanguageNames=(ENU=0x409:winerr)`.
- Defines message IDs and symbolic names such as:
  - `ERROR_INTERNET_TIMEOUT` (12002)
  - `ERROR_INTERNET_INVALID_URL` (12005)
  - `ERROR_INTERNET_NAME_NOT_RESOLVED` (12007)
  - SSL cert errors `12037`, `12038`.

**Dependencies**
- Built by message compiler tooling into resources consumed by error-reporting paths.

**Integration role**
- Supplies canonical human-readable text for common WinINet error codes surfaced to applications/users.

**Risks / gaps**
- Only a subset of WinINet errors is present here; missing codes may rely on fallback handling elsewhere.

**Study notes**
- Useful when validating error propagation consistency: ensure returned Win32 error codes map to expected user-visible text.


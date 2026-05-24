# Research: sources/gaming/wine/dlls/ncrypt/ncrypt_internal.h

Source group: `group-019213-dfdee11b432b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ncrypt/Makefile.in`
- **Purpose:** Build definition for Wine’s `ncrypt.dll` shim layer.
- **Important configuration:**
  - `IMPORTLIB = ncrypt`, `MODULE = ncrypt.dll` sets output import lib and DLL identity.
  - `IMPORTS = bcrypt` declares runtime/link dependency on Wine’s `bcrypt` implementation.
  - `EXTRADLLFLAGS = -Wb,--prefer-native` indicates preference for native Windows DLL behavior when available.
  - `SOURCES = main.c` shows this DLL is currently implemented in a single C translation unit.
- **Dependencies:** Wine build system + `bcrypt` module.
- **Integration role:** Registers `ncrypt` as a Wine subsystem DLL that mostly forwards/bridges crypto work to CNG (`bcrypt`) and exports NCrypt/BCrypt surface via spec.
- **Risks:** Single-source implementation can become a bottleneck for maintainability; `--prefer-native` can create behavior differences depending on host/native availability.
- **Study notes:** Start here to confirm module boundaries and external dependency assumptions before reading symbol-level code.

## `sources/gaming/wine/dlls/ncrypt/main.c`
- **Purpose:** Core implementation of Wine’s `ncrypt.dll` APIs, with partial NCrypt support and broad reliance on BCrypt primitives.
- **Important symbols/logic:**
  - `map_ntstatus()` maps `NTSTATUS` to `SECURITY_STATUS`/NTE errors; unknown statuses collapse to `NTE_INTERNAL_ERROR` with `FIXME`.
  - Object model: `allocate_object()`, `get_object_property()`, `add_object_property()`, `set_object_property()` implement dynamic property bags on opaque handles.
  - Key creation/import paths:
    - `create_key_object()` initializes per-algorithm defaults (notably RSA lengths/properties).
    - `NCryptCreatePersistedKey()` supports RSA and ECDSA_P256 generation; persistence is explicitly unsupported (`name` ignored with FIXME).
    - `NCryptImportKey()` currently handles RSA blob magics only.
    - `NCryptFinalizeKey()` applies `BCRYPT_KEY_LENGTH` then finalizes keypair.
  - Operations implemented: `NCryptEncrypt`, `NCryptSignHash`, `NCryptVerifySignature`, `NCryptGetProperty`, `NCryptSetProperty`, `NCryptExportKey`, `NCryptIsAlgSupported`, `NCryptFreeObject`, `NCryptOpenStorageProvider`.
  - Many APIs are stubs returning `NTE_NOT_SUPPORTED` (decrypt, delete key, enum APIs, open key, etc.).
- **Dependencies:**
  - Windows/Wine headers: `ncrypt.h`, `bcrypt.h`, `ntstatus.h`, `wine/debug.h`.
  - BCrypt entry points (generate/import/export/finalize/encrypt/sign/verify/enum).
  - Internal types from `ncrypt_internal.h`.
- **Integration role:** Provides NCrypt compatibility layer expected by Windows software, backed by BCrypt handles and Wine object/property abstractions.
- **Risks:**
  - **Memory-safety/consistency edge:** `set_object_property()` frees `property->key` on `realloc` failure, leaving a property entry with `NULL` key and incremented property count from creation path.
  - **API-compat gaps:** many stubs and partial flag support (`NCRYPT_SILENT_FLAG` often logged but not functionally handled).
  - **Algorithm coverage limits:** RSA/ECDSA_P256 only in create path; RSA-only import magics.
  - **Behavioral mismatches:** `NCryptOpenStorageProvider()` logs as stub but returns a usable provider object, which may diverge from expected native semantics.
- **Study notes:** Trace call chains from app-facing NCrypt APIs into BCrypt calls to understand what is true support vs. placeholder; pay attention to property names (`NCRYPT_*`, `BCRYPT_*`) as compatibility contract.

## `sources/gaming/wine/dlls/ncrypt/ncrypt.spec`
- **Purpose:** Export table for `ncrypt.dll`, defining callable symbols, calling conventions, and forwarding/stub behavior.
- **Important symbols/configuration:**
  - Large set of `BCrypt*` exports are forwarded directly to `bcrypt.BCrypt*`.
  - NCrypt exports are mixed: some bound to `main.c` implementations (`NCryptCreatePersistedKey`, `NCryptEncrypt`, `NCryptSignHash`, etc.), many marked `@ stub`.
  - Also declares numerous `Ssl*` entry points as stubs.
- **Dependencies:** Tight ABI dependency on `bcrypt` module and Wine spec loader conventions (`@ stdcall`, `@ stub`).
- **Integration role:** Defines external ABI surface visible to Windows binaries; determines whether calls execute real code, forward to bcrypt, or fail as stub.
- **Risks:**
  - High stub density means many callers will hit unimplemented paths at runtime.
  - Forwarded ABI stability depends on bcrypt export compatibility and parameter signatures.
- **Study notes:** Use this file as the authoritative support matrix before debugging app failures; presence in header/docs does not imply implementation unless spec entry is non-stub.

## `sources/gaming/wine/dlls/ncrypt/ncrypt_internal.h`
- **Purpose:** Internal type system for handle/object representation used by `main.c`.
- **Important symbols:**
  - `enum algid` distinguishes supported/anticipated algorithms (`AES`, `RSA`, `DSA`, `ECDSA`, `ECDSA_P256`).
  - `struct key` holds algorithm id + `BCRYPT_KEY_HANDLE`.
  - `enum object_type` distinguishes `KEY` vs `STORAGE_PROVIDER`.
  - `struct object_property` and `struct object` implement extensible property-bag-backed opaque handles.
- **Dependencies:** Includes `<bcrypt.h>` for key handle type.
- **Integration role:** Provides private memory layout behind public NCrypt handles (`NCRYPT_KEY_HANDLE`, `NCRYPT_PROV_HANDLE` cast to `struct object *` in C file).
- **Risks:**
  - Manual memory management across dynamic property arrays increases leak/corruption risk if invariants break.
  - `storage_provider` is currently empty, indicating future extension surface but limited current semantics.
- **Study notes:** Understanding these structs is essential for reasoning about handle validation, lifetime, and property-driven behavior in all implemented NCrypt entry points.


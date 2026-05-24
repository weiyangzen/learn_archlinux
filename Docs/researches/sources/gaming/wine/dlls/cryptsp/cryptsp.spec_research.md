# Research: sources/gaming/wine/dlls/cryptsp/cryptsp.spec

Source group: `group-018585-5d8840188eef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/cryptsp/Makefile.in`
- **Purpose:** Build definition for `cryptsp.dll` and its import library `cryptsp`.
- **Important config:** `IMPORTS = advapi32`; compiled sources are `arc4.c`, `crypt.c`, `lmhash.c`.
- **Dependencies:** Relies on Wine build system + `advapi32` symbols (many exports are forwarded/imported).
- **Integration role:** Declares this DLL as a thin crypto/provider bridge: some functions implemented locally, many delegated.
- **Risks:** No tests/config guards shown here; correctness depends on source-level behavior and spec mappings.
- **Study notes:** Use this file as the ground-truth source list for tracing which exports are real implementations vs forwards.

## `sources/gaming/wine/dlls/cryptsp/arc4.c`
- **Purpose:** Implements `SystemFunction032` using ARC4 stream cipher over an in-place buffer.
- **Important symbols:** `struct ustring`, `arc4_info`, `arc4_init`, `arc4_ProcessString`, `SystemFunction032`.
- **Dependencies:** `ntstatus.h`, `windef.h`, `winternl.h`; no external crypto library here (self-contained ARC4 logic).
- **Integration role:** Provides one of the `SystemFunction0xx` crypto helpers exported via `cryptsp.spec`.
- **Risks:** ARC4 is cryptographically weak/legacy; no parameter validation in `SystemFunction032`; `key->Length == 0` can cause invalid key-buffer access; in-place mutation can surprise callers.
- **Study notes:** `SystemFunction032` is symmetric (same operation for encrypt/decrypt), so call-site semantics determine intent.

## `sources/gaming/wine/dlls/cryptsp/crypt.c`
- **Purpose:** Implements MD4-based helper functions and simple comparison/stubbed signature check.
- **Important symbols:** `MD4_CTX`, `MD4Init/Update/Final` prototypes, `SystemFunction007`, `SystemFunction010` (`011` alias), `SystemFunction030` (`031` alias), `CheckSignatureInFile` (`035` alias), `WINE_DEFAULT_DEBUG_CHANNEL(crypt)`.
- **Dependencies:** Internal MD4 routines are declared but implemented elsewhere; uses Wine debug macros and NT status types.
- **Integration role:** Supplies NTLM-era primitives and compatibility exports expected by Windows consumers.
- **Risks:** MD4 is obsolete/weak; most functions assume valid pointers (minimal/null checks); `CheckSignatureInFile` is a stub that logs `FIXME` and returns `TRUE`, which can create security-behavior mismatches.
- **Study notes:** `SystemFunction010` ignores `unknown`; multiple exports map to the same implementation, so behavioral changes can impact several ordinals.

## `sources/gaming/wine/dlls/cryptsp/cryptsp.spec`
- **Purpose:** Export table for `cryptsp.dll`, defining calling conventions, forwards/imports, aliases, and stubs.
- **Important symbols/configuration:** Large set of `@ stdcall -import Crypt*` entries forwarded to `advapi32`; `SystemFunction0xx` exports mapped to local implementations; `SystemFunction033` marked `@ stub`.
- **Dependencies:** Heavy dependency on `advapi32` for CryptoAPI surface; local files only cover a subset of exports.
- **Integration role:** Central ABI contract: determines what external callers can invoke and where each call lands.
- **Risks:** ABI fragility if signatures/aliases diverge from Windows behavior; stubbed/unimplemented exports may break edge-case applications.
- **Study notes:** Treat this as the dispatch map when reverse-tracing behavior: alias chains (`009 -> 008`, `011 -> 010`, etc.) reduce unique code paths.

## `sources/gaming/wine/dlls/cryptsp/lmhash.c`
- **Purpose:** Implements LM/NTLM-era DES-based helper routines and challenge-response generation (`SystemFunction006/008/012/013/024/025` plus aliases).
- **Important symbols:** `SystemFunction001/002` (external DES ops), `DEShash`, `DESunhash`, `LMhash_Magic`, `LMhash`, and the `SystemFunction0xx` implementations.
- **Dependencies:** DES primitives are not defined here (declared extern); uses libc-style `strlen/memcpy/memset`; NT status/win types from headers.
- **Integration role:** Core local implementation for several legacy authentication transforms referenced by `cryptsp.spec`.
- **Risks:** Legacy LM/DES constructions are weak by modern standards; some functions lack full input validation (`SystemFunction006/024/025`); fixed-size assumptions (16-byte blocks, 7-byte DES key chunks) can fail badly if callers violate contract.
- **Study notes:** Key expansion patterns are explicit: `008` builds three 7-byte DES keys from a 16-byte hash, while `024/025` repeat a 4-byte key across 16 bytes before two-block DES processing.


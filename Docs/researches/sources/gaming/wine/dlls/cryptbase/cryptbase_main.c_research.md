# Research: sources/gaming/wine/dlls/cryptbase/cryptbase_main.c

Source group: `group-018576-e1a1d7fe9b6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/cryptbase/Makefile.in`
**Purpose**
- Declares the `cryptbase.dll` Wine module build inputs.

**Important symbols/configuration**
- `MODULE = cryptbase.dll`: names the produced DLL.
- `SOURCES`: only two translation units:
  - `cryptbase_main.c` (random/memory-encryption exports)
  - `des.c` (DES-based SystemFunction00x implementations)

**Dependencies**
- Implicitly depends on Wine’s DLL build system and symbol export mapping in `cryptbase.spec`.

**Integration role**
- Minimal build manifest: ties the export surface (`.spec`) to concrete implementations from the two C files.

**Risks**
- Very small source set means missing functionality likely appears as stubs rather than absent object files.
- No explicit conditional compilation knobs shown here; behavior differences must come from source/runtime, not build config.

**Study notes**
- Start module understanding from `cryptbase.spec` to map exported ordinals to these two source files.

---

### `sources/gaming/wine/dlls/cryptbase/cryptbase.spec`
**Purpose**
- Defines exported stdcall entry points and stubs for `cryptbase.dll`.

**Important symbols/configuration**
- Implemented exports:
  - `SystemFunction001`–`005`
  - `SystemFunction036`
  - `SystemFunction040`, `SystemFunction041`
- Stubbed/unimplemented exports:
  - `SystemFunction028`, `SystemFunction029`, `SystemFunction034`

**Dependencies**
- Export names/ABI must match Windows expectations for callers using these routines (often via advapi/LSA/ntsecapi compatibility paths).

**Integration role**
- Contract layer between Wine runtime and Windows-targeted apps; determines which APIs are callable and which currently no-op/missing.

**Risks**
- Stubbed functions can break software expecting real behavior.
- `SystemFunction040/041` are exported as implemented but are runtime stubs in C (return success), which is higher risk than explicit failure.

**Study notes**
- Track each export to implementation to classify: real crypto, compatibility behavior, or placeholder.

---

### `sources/gaming/wine/dlls/cryptbase/cryptbase_main.c`
**Purpose**
- Implements:
  - `SystemFunction036` (RtlGenRandom-like random bytes)
  - `SystemFunction040/041` (RtlEncryptMemory/RtlDecryptMemory placeholders)

**Important symbols/configuration**
- `random_cs` critical section + debug metadata: serializes access to shared random buffer state.
- `random_buf`, `random_len`, `random_pos`: cached entropy-like bytes from `NtQuerySystemInformation(SystemInterruptInformation)`.
- `MAX_CPUS = 256`: caps interrupt info collection.
- `fill_random_buffer()`: refills shared buffer; warns on NTSTATUS failure.
- `SystemFunction036(void *buffer, ULONG len)`:
  - loops copying from cached pool
  - refills as needed
  - sets `LastError = NTE_FAIL` on refill failure
  - returns `BOOLEAN`
- `SystemFunction040/041`:
  - log `FIXME`
  - return `STATUS_SUCCESS` without modifying memory.

**Dependencies**
- Wine/NT internals: `NtCurrentTeb()->Peb->NumberOfProcessors`, `NtQuerySystemInformation`, NTSTATUS constants.
- Threading primitives: `EnterCriticalSection`, `LeaveCriticalSection`.
- Error/reporting: `SetLastError`, Wine debug channel `crypt`.

**Integration role**
- Supplies compatibility APIs often used by Windows apps for random generation and protected-memory semantics.
- Currently only random API has substantive behavior.

**Risks**
- Entropy quality concern is explicitly acknowledged (`FIXME` comment): interrupt info may be insufficient/randomness assumptions weak.
- Global buffer + lock is safe for races but may become contention hot path for frequent random requests.
- Returning success in 040/041 with no encryption/decryption can create silent security and behavior regressions (apps may assume protected memory semantics).

**Study notes**
- Validate where `SystemFunction036` is consumed and whether callers rely on cryptographic-grade entropy.
- Treat 040/041 as functional gaps requiring either real implementation or explicit failure semantics.

---

### `sources/gaming/wine/dlls/cryptbase/des.c`
**Purpose**
- Implements DES-based `SystemFunction001`–`005`, including single-block operations, LM-hash helper, and a length-preserving ECB wrapper format.

**Important symbols/configuration**
- `struct ustring` (Length/MaximumLength/Buffer): local data container for variable buffers.
- DES tables/constants:
  - `InitialPermuteMap`, `FinalPermuteMap`
  - `KeyPermuteMap`, `KeyRotation`, `KeyCompression`
  - `DataExpansion`, `SBox`, `PBox`
- Bit macros: `CLRBIT`, `SETBIT`, `GETBIT`.
- Core routines:
  - `Permute`, `KeyShiftLeft`, `KeyShiftRight`, `sbox`, `xor`
  - `DEShash` (encrypt), `DESunhash` (decrypt)
- Exported functions:
  - `SystemFunction001`: DES encrypt 8-byte block with 7-byte key
  - `SystemFunction002`: DES decrypt block
  - `SystemFunction003`: DES hash using fixed magic `{'K','G','S','!','@','#','$','%'}` (LM-hash-related)
  - `SystemFunction004`: ECB-style encrypt with custom header block containing original length/version
  - `SystemFunction005`: reverse operation; checks revision marker `data.ui[1] == 1`

**Dependencies**
- NTSTATUS codes (`STATUS_SUCCESS`, `STATUS_UNSUCCESSFUL`, `STATUS_BUFFER_TOO_SMALL`, etc.).
- Standard memory ops (`memcpy`, `memset`).
- ABI coupling to `cryptbase.spec` exports.

**Integration role**
- Provides legacy crypto compatibility behavior expected by software that still calls these `SystemFunction00x` entry points.
- `004/005` add a module-specific framing convention (prepended DES-encrypted metadata block) beyond raw DES ECB blocks.

**Risks**
- DES/LM-related primitives are cryptographically obsolete and weak; acceptable for compatibility, not strong security.
- Null-check inconsistency:
  - `001/002` check `data` and `output` but not `key`.
  - `003` checks `output` but not `key`.
  - Could crash on null key pointers.
- `004/005` do not validate all structural assumptions of input ciphertext length before block operations; malformed buffers may cause out-of-bounds reads if caller contract is violated.
- Uses `unsigned int` in header union; width assumptions are effectively 32-bit and may be portability-sensitive (though Wine targets Windows-compatible ABI types nearby).

**Study notes**
- Distinguish “compatibility crypto” from “security crypto” in documentation and usage guidance.
- If hardening, prioritize pointer validation and stricter ciphertext length/block alignment checks in `004/005`.


## CHUNK Notes — `sources/gaming/wine/dlls/msvcirt/tests/msvcirt.c` (bytes 0–262144)

### Purpose
This chunk is the core compatibility test harness for Wine’s `msvcirt.dll` (old MSVC iostream runtime). It verifies ABI-level behavior of many C++ stream classes (`streambuf`, `filebuf`, `strstreambuf`, `stdiobuf`, `ios`, `ostream`, plus variants) against native behavior, including edge cases and historical quirks.

### Important symbols / configuration
- Type mirrors for C++ runtime internals:
  - `streambuf`, `filebuf`, `strstreambuf`, `stdiobuf`, `ios`, `ostream`, `istream`, `iostream`, `exception`, `logic_error`.
- Enum/flag models used throughout assertions:
  - `ios_io_state`, `ios_open_mode`, `ios_seek_dir`, `ios_flags`.
- Dynamic export binding:
  - `SET` / `SETNOFAIL` macros + `GetProcAddress`.
  - `init()` loads **different mangled names for 32-bit vs 64-bit** exports.
- Calling-convention bridge:
  - `__thiscall` emulation thunk on `__i386__` (`init_thiscall_thunk` + `call_funcN` macros).
- Global runtime symbols under test:
  - `ios` statics (`p_ios_maxbit`, `p_ios_statebuf`, etc.), predefined streams (`p_cin`, `p_cout`, `p_cerr`, `p_clog`), and locking helpers (`_mtlock`, `_mtunlock`).

### Dependencies
- Windows APIs: `LoadLibraryA`, `GetProcAddress`, `VirtualAlloc`, `CreateThread`, `CreateEventW`, synchronization primitives.
- CRT / POSIX-like file APIs: `_open`-family behavior via `_read`, `_write`, `_lseek`, `_tell`, `_unlink`, `fopen/fclose/fseek/ftell`.
- Wine test framework: `ok()`, `win_skip()` from `wine/test.h`.
- Runtime DLLs: `msvcrt.dll`, `msvcirt.dll`.

### Integration role
- Acts as a regression contract for Wine’s C++ iostream runtime emulation.
- Encodes expected native behavior for:
  - buffer pointer arithmetic and state transitions,
  - stream mode/seek/sync semantics,
  - lock behavior (including nested/conditional locking),
  - formatted output behavior under many `ios_flags` combinations,
  - corner cases (EOF handling, signed-char conversion, invalid modes, etc.).
- This chunk includes `init()` and large test bodies (`test_streambuf`, `test_filebuf`, `test_strstreambuf`, `test_stdiobuf`, `test_ios`, major parts of `test_ostream`, `test_ostream_print`, start of `test_ostream_withassign`/`test_ostrstream`).

### Risks / fragility points
- Very ABI-fragile:
  - hardcoded decorated symbol names and class layouts can break with compiler/runtime variation.
- Architecture-specific behavior:
  - custom `thiscall` thunk and pointer-size-specific expectations.
- Native divergence tolerance:
  - comments note cases that crash on native; some tests are conditionally skipped (`if (0)` blocks), signaling unstable behaviors.
- Potential UB-sensitive assertions:
  - direct pointer arithmetic across internal buffer fields and negative sizes/offset tests.
- Heavy reliance on global/shared state (`ios` statics), increasing ordering sensitivity.

### Study notes
- Good reference for old MSVC iostream internals and object memory layout expectations.
- `init()` is a useful map of exported mangled names for 32/64-bit `msvcirt`.
- `test_ostream_print` table is especially valuable: it systematically captures formatting semantics for char/string/int/float/double/pointer/streambuf under many flag combinations.
- This is only chunk 1/3; conclusions about end-to-end coverage (e.g., later stream classes or exception tests) require remaining chunks.

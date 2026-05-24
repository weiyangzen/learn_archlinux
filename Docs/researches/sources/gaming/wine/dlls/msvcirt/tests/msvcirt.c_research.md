# Research: sources/gaming/wine/dlls/msvcirt/tests/msvcirt.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/msvcirt/tests/msvcirt.c`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcirt/tests/msvcirt.c/chunk-8d4cef1d7c7a-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcirt/tests/msvcirt.c/chunk-8d4cef1d7c7a-00002-of-00003_research.md` |
| 3 | 524288-579305 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcirt/tests/msvcirt.c/chunk-8d4cef1d7c7a-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-8d4cef1d7c7a-00001-of-00003`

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

### Chunk 2: `chunk-8d4cef1d7c7a-00002-of-00003`

## `sources/gaming/wine/dlls/msvcirt/tests/msvcirt.c` (chunk `chunk-8d4cef1d7c7a-00002-of-00003`)

### Purpose
This chunk is a large compatibility/regression test block for legacy MSVC iostream classes in `msvcirt` (Wine): `ostrstream`, `ofstream`, `istream`, `istrstream`, `iostream`, `ifstream`, `strstream`, and `stdiostream`.  
It validates constructor/destructor/copy/assignment behavior, stream state transitions, buffer pointer invariants, file descriptor ownership, and formatted/unformatted extraction semantics.

### Important symbols and configuration
- Function-pointer based entrypoints: `p_*` symbols (for example `p_ifstream_open_ctor`, `p_istream_getdouble`, `p_strstream_ctor`), invoked via `call_funcN(...)`.
- State/flag constants:
  - `IOSTATE_goodbit`, `IOSTATE_badbit`, `IOSTATE_failbit`, `IOSTATE_eofbit`
  - `FLAGS_skipws`, `FLAGS_dec`, `FLAGS_oct`, `FLAGS_hex`, `FLAGS_uppercase`
  - `OPENMODE_in/out/app/ate/trunc`
  - `filebuf_text`, `filebuf_binary`, `SEEKDIR_*`
- Direct internal field checks on `ios`/`streambuf`/`filebuf`/`strstreambuf` internals (`sb`, `delbuf`, `tie`, `do_lock`, `base/eback/gptr/egptr/pbase/pptr/epptr`, `allocated`, `unbuffered`, `fd`, `close`).
- Extensive table-driven parser tests:
  - `test_istream_getint` and `test_istream_getdouble` define many tokenization/overflow/state edge cases.
  - `test_istream_read` drives typed extraction (`char`, `short`, `int`, float/double/long double, streambuf).

### Dependencies
- Wine test framework macros/helpers: `ok(...)`, `broken(...)`.
- C runtime/file APIs: `_open`, `_read`, `_write`, `_close`, `_tell`, `_unlink`, `fopen`.
- Dynamic function resolution/wrappers are assumed from earlier file context (not shown in this chunk).

### Integration role
This is a behavioral contract suite for Wine’s `msvcirt` implementation.  
It locks down ABI-visible and side-effect behavior expected by Windows binaries, including subtle legacy semantics (state-bit persistence, implicit open modes, fd ownership, and parsing quirks).

### Risks / fragility
- Very brittle by design: relies on exact internal layouts and sentinel patterns (`0xab`, `0xcd`).
- Includes architecture/version-dependent expectations (`ebuf/epptr` may be `buffer + 0x7fffffff` or `-1`).
- Contains known native crash paths guarded by `if (0)` comments; coverage intentionally skips UB/crashy cases.
- Monolithic scope increases maintenance cost and makes root-cause isolation harder.
- Some tests accept `broken(...)` variants (XP/2003), so behavior is intentionally non-uniform across environments.

### Study notes
- Read by subsystem:
  1. stream construction/copy/assignment invariants,
  2. buffer management (`setbuf`, attach/fd/close/open),
  3. extraction primitives (`get*`, `peek`, `ignore`, `read`, `seekg`, `tellg`, `sync`),
  4. numeric token parsers (`getint`, `getdouble`) via table cases.
- Track `state` transitions carefully; many assertions verify exact bitwise combinations after each call.
- This chunk ends mid-`test_stdiostream`/copy-ctor region, so final destructor/cleanup flow is incomplete in this view.

### Chunk 3: `chunk-8d4cef1d7c7a-00003-of-00003`

## `sources/gaming/wine/dlls/msvcirt/tests/msvcirt.c` (chunk `8d4cef1d7c7a-00003-of-00003`)

### Purpose
This chunk validates late-stage `msvcirt` runtime behavior around stream initialization, standard streams, `fstream`, exception objects, and CRT locking helpers. It is primarily ABI/behavior conformance testing (state bits, buffer ownership, fd semantics, and side effects), not algorithmic logic.

### Important symbols and configuration
- Stream lifecycle/ops under test (via function pointers):  
  `p_stdiostream_*`, `p_Iostream_init_ios_ctor`, `p_ios_sync_with_stdio`, `p_fstream_*`, `p_filebuf_is_open`, `p_ostream_print_*`, `p_istream_read_*`.
- Key state/flag constants asserted repeatedly:  
  `IOSTATE_goodbit`, `IOSTATE_eofbit`, `IOSTATE_failbit`, `FLAGS_skipws`, `FLAGS_unitbuf`, `FLAGS_stdio`, `OPENMODE_in`, `OPENMODE_out`, `filebuf_text`, `filebuf_binary`, `filebuf_openprot`.
- Global std stream objects: `p_cin`, `p_cout`, `p_cerr`, `p_clog`; sync guard `*p_ios_sunk_with_stdio`.
- Exception/locking APIs:  
  `p_exception_ctor/dtor/what`, `p_logic_error_ctor/dtor`, `p__mtlock`, `p__mtunlock`.

### Dependencies
- Windows threading/locking: `CreateThread`, `WaitForSingleObject`, `TryEnterCriticalSection`, `CloseHandle`.
- CRT/file APIs: `_read`, `_write`, `_lseek`, `_close`, `_unlink`, `stdin/stdout/stderr`.
- Test harness macros/helpers: `ok(...)`, `call_funcN(...)`, `START_TEST(...)`.
- Upstream init/teardown (outside this chunk): `init()`, `FreeLibrary(msvcrt/msvcirt)`.

### Integration role
- Serves as end-to-end contract checks for how `msvcirt` stream classes interact with CRT descriptors and C stdio.
- Confirms cross-layer behavior:
  - `sync_with_stdio` mutates stream flags/ties and swaps/normalizes buffering.
  - `fstream` integrates with `istream`/`ostream` operators and enforces open-mode access restrictions.
  - Stream state-bit transitions (`good/eof/fail`) on valid vs invalid operations.
- `START_TEST(msvcirt)` ordering shows this chunk is part of a broader matrix covering all major stream types.

### Risks and fragility points
- Highly implementation-specific assertions (buffer sizes like 80/512, exact flag combinations, `delbuf`/`do_lock` sentinels) can break across CRT variants.
- Uses poison patterns (`0xabababab`, `0xcdcdcdcd`) and checks untouched fields; sensitive to structure/layout/compiler differences.
- Some checks are explicitly platform-behavior aware (`if (0) /* crashes on native */`), signaling known divergence.
- Resource correctness depends on destructor paths; failures may leak fds and destabilize later tests.

### Study notes
- `test_std_streams()` is the key reference for default std stream contracts and post-`sync_with_stdio` normalization.
- `test_fstream()` is the densest behavior map:
  - ctor variants (`fd`, buffer, open),
  - `setbuf` success/fail cases,
  - attach/fd/rdbuf/setmode,
  - close/open semantics,
  - read/write mode enforcement.
- `test_exception()` documents minimal expected exception ABI (`what()` default and copied message ownership via `logic_error`).
- `test_mtlock_mtunlock()` verifies lock wrappers are real synchronization primitives (thread cannot enter before unlock).

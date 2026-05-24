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

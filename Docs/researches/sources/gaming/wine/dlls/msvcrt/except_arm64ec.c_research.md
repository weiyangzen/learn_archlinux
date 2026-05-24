# Research: sources/gaming/wine/dlls/msvcrt/except_arm64ec.c

Source group: `group-019176-57d33a5ffa5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msvcrt/dir.c`

- **Purpose:** Implements MSVCRT directory/drive/path APIs and `find*` file enumeration wrappers, with ANSI/Unicode and 32/64-bit structure variants.
- **Important symbols/configuration:**  
  `_chdir/_wchdir`, `_chdrive`, `_getcwd/_wgetcwd`, `_getdcwd/_wgetdcwd`, `_mkdir/_wmkdir`, `_rmdir/_wrmdir`, `_fullpath/_wfullpath`, `_splitpath[_s]/_wsplitpath[_s]`, `_makepath[_s]/_wmakepath_s`, `_searchenv[_s]/_wsearchenv_s`, `_findfirst/_findnext/_findclose` plus `32/64/i64/64i32` variants; conversion helpers like `msvcrt_fttofd*`.
- **Dependencies:** Win32 FS APIs (`FindFirstFile*`, `GetCurrentDirectoryW`, `GetFullPathNameW`, `CreateDirectoryW`, `RemoveDirectoryW`, `GetDiskFreeSpaceW`), NTDLL time conversion (`RtlTimeToSecondsSince1970`), msvcrt helpers (`msvcrt_set_errno`, UTF-8/WCHAR conversion helpers).
- **Integration role:** Core compatibility layer translating Win32 file system semantics into CRT ABI/data-structure contracts.
- **Risks:**  
  Potential truncation/size limits (`MAX_PATH`-bounded paths, some APIs explicitly note unsupported `count > MAX_PATH`), non-secure legacy APIs (`_makepath`, plain `strcpy/wcscpy`), and subtle behavior mismatches in errno mapping (`_findnext*` forces `ENOENT` on any `FindNextFile*` failure).
- **Study notes:**  
  Important pattern is “wide-char implementation first, ANSI wrapper second.” Structure-conversion helpers define observable ABI behavior (attribute normalization, timestamp conversion, 32 vs 64-bit size handling).

---

## `sources/gaming/wine/dlls/msvcrt/environ.c`

- **Purpose:** Manages CRT environment blocks (`_environ`/`_wenviron`), getenv/putenv APIs, and synchronization with process environment.
- **Important symbols/configuration:**  
  `env_init(unicode, modif)`, `env_set`, `env_get_index/wenv_get_index`, `getenv/_wgetenv`, `_putenv/_wputenv`, `_putenv_s/_wputenv_s`, `_dupenv_s/_wdupenv_s`, `getenv_s/_wgetenv_s`, `_get_environ/_get_wenviron`.
- **Dependencies:** Win32 env APIs (`GetEnvironmentStringsA/W`, `SetEnvironmentVariableW`), CRT alloc/string conversion, `_ENV_LOCK` locking, global pointers `MSVCRT__environ`, `MSVCRT__wenviron`, `MSVCRT___initenv`, `MSVCRT___winitenv`.
- **Integration role:** Bridges mutable CRT-local env arrays with process-level environment variables while preserving CRT pointer semantics.
- **Risks:**  
  Ownership transitions are delicate (init snapshot vs duplicated mutable arrays); partial allocation failure paths can leave asymmetry between narrow/wide env caches. Correct locking is critical for thread safety.
- **Study notes:**  
  Deletion is represented by `"NAME="` and mapped to `SetEnvironmentVariableW(name, NULL)`. Code intentionally skips shell-private vars beginning with `=`.

---

## `sources/gaming/wine/dlls/msvcrt/errno.c`

- **Purpose:** Implements `errno`/`_doserrno` storage and mapping, error-string APIs, and invalid parameter handler plumbing.
- **Important symbols/configuration:**  
  `msvcrt_set_errno`, `_errno`, `__doserrno`, `_get_errno/_set_errno`, `strerror/_strerror/strerror_s`, `perror/_wperror`, `_wcserror*`, `_invalid_parameter*`, `_set_invalid_parameter_handler`, thread-local invalid-parameter handler APIs for newer CRT versions.
- **Dependencies:** thread-local data (`msvcrt_get_thread_data()`), Win32 error constants, `RaiseException(STATUS_INVALID_CRUNTIME_PARAMETER)` for newer CRT versions.
- **Integration role:** Central error contract adapter: Win32 `GetLastError` domain -> C `errno` domain + per-thread reporting buffers.
- **Risks:**  
  Incomplete Windows-to-errno mapping defaults many codes to `EINVAL`; message table is static and finite, so unmapped errors collapse to “Unknown error”.
- **Study notes:**  
  `_invalid_parameter` has global and (for newer versions) thread-local override precedence, which affects how secure-CRT checks fail at runtime.

---

## `sources/gaming/wine/dlls/msvcrt/except.c`

- **Purpose:** Main exception/signal runtime for MSVCRT: C++ EH frame handling, SEH translation, signal dispatch, and platform-generic unwind logic (non-i386 C++ path plus shared logic).
- **Important symbols/configuration:**  
  `__CxxFrameHandler`, `cxx_frame_handler`, `find_catch_handler`, `find_catch_block`, `cxx_local_unwind`, `__CxxExceptionFilter`, `__CxxRegisterExceptionObject`/`__CxxUnregisterExceptionObject`, `__DestructExceptionObject`, `signal/raise`, `_XcptFilter`, `__C_specific_handler` (ARM/ARM64/x64 variants inside file), `_MSVCR_VER` gates for API surface.
- **Dependencies:** Windows SEH/unwind (`RtlUnwindEx`, dispatch contexts), `cppexcept.h` metadata/types, thread data state (`exc_record`, `ctx_record`, `processing_throw`, translator hooks), console control handler.
- **Integration role:** Core compatibility engine for VC++ EH semantics and CRT signal behavior on Wine.
- **Risks:**  
  File itself states incomplete nested exception/cleanup support; EH correctness depends on architecture helper files and precise metadata interpretation; many edge paths terminate process (`terminate`, `_exit`) on inconsistent state.
- **Study notes:**  
  Key conceptual flow: map instruction pointer -> try state -> choose catch by type info -> unwind -> invoke catch trampoline; separately map hardware exceptions to C signals with one-shot handler reset semantics.

---

## `sources/gaming/wine/dlls/msvcrt/except_arm.c`

- **Purpose:** ARM-specific low-level helper layer for calling catch/unwind handlers and executing exception filters with preserved nonvolatile register state.
- **Important symbols/configuration:**  
  ASM `call_exc_handler`, `call_catch_handler`, `call_unwind_handler`, `get_exception_pc`, `__C_ExecuteExceptionFilter`, `handle_fpieee_flt` stub.
- **Dependencies:** ARM SEH ABI details, `DISPATCHER_CONTEXT->NonVolatileRegisters`, shared EH logic from `except.c`.
- **Integration role:** Architecture glue used by generic EH code for correct register restoration when invoking language handlers.
- **Risks:**  
  `handle_fpieee_flt` is unimplemented (`FIXME`), so FP exception translation is incomplete on ARM.
- **Study notes:**  
  This file is mostly ABI mechanics; functional policy remains in `except.c`.

---

## `sources/gaming/wine/dlls/msvcrt/except_arm64.c`

- **Purpose:** ARM64-specific EH helper/trampoline implementation.
- **Important symbols/configuration:**  
  ARM64 ASM `call_exc_handler`, `_setjmp` alias to `_setjmpex`, `call_catch_handler`, `call_unwind_handler`, `get_exception_pc`, `__C_ExecuteExceptionFilter`, `handle_fpieee_flt` stub.
- **Dependencies:** ARM64 nonvolatile register save/restore conventions and dispatch context layout.
- **Integration role:** Enables generic MSVCRT C++ EH logic to execute handlers with correct ARM64 frame/register state.
- **Risks:**  
  FP exception path remains stubbed; behavior for `_fpieee_flt`-style consumers is limited.
- **Study notes:**  
  `get_exception_pc` adjusts PC when `ControlPcIsUnwound`, important for correct state-to-trylevel mapping.

---

## `sources/gaming/wine/dlls/msvcrt/except_arm64ec.c`

- **Purpose:** ARM64EC-specific EH bridge handling both ARM64EC and x64 code paths in hybrid binaries.
- **Important symbols/configuration:**  
  `call_handler_arm64`, `call_handler_x64`, `call_catch_handler`, `call_unwind_handler`, `get_exception_pc`, `__C_ExecuteExceptionFilter`, optional `__crtCapturePreviousContext` for specific CRT versions.
- **Dependencies:** `RtlIsEcCode`, ARM64X dispatch thunk (`__os_arm64x_dispatch_icall`), ARM64EC dispatch context extensions.
- **Integration role:** Mixed-ISA compatibility layer so same EH runtime can invoke handlers compiled for different instruction sets.
- **Risks:**  
  High ABI fragility; wrong EC/x64 path selection would be catastrophic. FP exception helper is still stubbed.
- **Study notes:**  
  This is the most platform-interop-sensitive exception helper in the set.

---

## `sources/gaming/wine/dlls/msvcrt/except_i386.c`

- **Purpose:** i386-specific full C++ EH/SEH implementation, including older `_except_handler3/4` and setjmp/longjmp unwind semantics.
- **Important symbols/configuration:**  
  `cxx_frame_handler` (i386 path), `call_catch_block`, nested catch handler, `_except_handler3`, `_except_handler4_common`, `_local_unwind2/_local_unwind4`, `_global_unwind2`, `_setjmp/_setjmp3/longjmp`, `_seh_longjmp_unwind*`, `_EH_prolog`, `handle_fpieee_flt` (partially implemented for specific opcode).
- **Dependencies:** i386 SEH chain (`NtCurrentTeb()->Tib.ExceptionList`), inline assembly stubs, `cppexcept` metadata.
- **Integration role:** Legacy-x86 compatibility backbone for VC exception model and CRT EH helper exports.
- **Risks:**  
  Several stubs/semi-stubs (`_except_handler2`, partial `_except_handler3`, opcode-limited FP handling), security-cookie validation in handler4 marked FIXME.
- **Study notes:**  
  This file carries legacy ABI behavior many binaries rely on; change risk is high due to assembly, frame layout, and old compiler contract emulation.

---

## `sources/gaming/wine/dlls/msvcrt/except_x86_64.c`

- **Purpose:** x86_64-specific EH support helpers and longjmp/unwind integration.
- **Important symbols/configuration:**  
  ASM `call_exc_handler`, `call_catch_handler`, `call_unwind_handler`, `get_exception_pc`, `longjmp` (non-PE build path), `_local_unwind`, `handle_fpieee_flt` stub, optional `__crtCapturePreviousContext`.
- **Dependencies:** Win64 unwind model (`RtlUnwind`, `RtlVirtualUnwind2`), shared EH logic in `except.c`.
- **Integration role:** Low-level execution primitives used by generic C++ EH runtime on x64.
- **Risks:**  
  FP exception helper unimplemented; longjmp behavior depends on unwind metadata correctness and frame value captured in `_JUMP_BUFFER`.
- **Study notes:**  
  Compared with i386, logic is slimmer because most control flow sits in shared `except.c` + OS unwind metadata.

---

## `sources/gaming/wine/dlls/msvcrt/exception_ptr.c`

- **Purpose:** Implements internal helpers backing `std::exception_ptr` behavior for supported MSVCR versions.
- **Important symbols/configuration:**  
  `__ExceptionPtrCreate/Destroy/Copy/Assign/Rethrow`, `__ExceptionPtrCurrentException`, `__ExceptionPtrCopyException`, `__ExceptionPtrCompare`, `__ExceptionPtrToBool`, `__ExceptionPtrSwap`, internal `exception_ptr_from_record`.
- **Dependencies:** `EXCEPTION_RECORD` cloning, `InterlockedIncrement/Decrement`, heap allocation, C++ exception metadata/copy helpers (`copy_exception`, `__DestructExceptionObject`).
- **Integration role:** Preserves exception objects across scopes/threads by reference-counted captured exception records.
- **Risks:**  
  Manual cloning/refcount lifecycle is sensitive; assumes copied exception object layout via `cxx_type_info` is valid and copyable.
- **Study notes:**  
  C++ exceptions are deep-copied (object duplicated) when captured; non-C++ exception records are still stored/rethrown via `RaiseException`.

---

## `sources/gaming/wine/dlls/msvcrt/exit.c`

- **Purpose:** Process/runtime termination control, atexit/onexit tables, abort/assert behavior, purecall handler, and error-mode handling.
- **Important symbols/configuration:**  
  `_exit`, `exit`, `_cexit/_c_exit`, `_onexit`, `MSVCRT_atexit`, `_crt_atexit`, `_crt_at_quick_exit`, `quick_exit`, table helpers (`initialize/register/execute_onexit_table`), `_amsg_exit`, `abort`, `_wassert/_assert`, `_set_error_mode`, `_set_abort_behavior`, `_set/_get_purecall_handler`, `_purecall`, `_register_thread_local_exe_atexit_callback`.
- **Dependencies:** Win32 process/UI APIs (`ExitProcess`, message box), CRT locks (`_EXIT_LOCK1`), internal critical section for onexit tables, optional CLR integration (`CorExitProcess`).
- **Integration role:** Coordinates orderly CRT shutdown callbacks and hard-fail paths across CRT version variants.
- **Risks:**  
  Callback ordering/ownership is concurrency-sensitive; shutdown paths intentionally bypass cleanup in some APIs (`_exit`, `quick_exit` semantics), and UI-based error reporting depends on app type/error mode.
- **Study notes:**  
  Two separate callback tables exist (`atexit` vs quick-exit). `call_atexit()` also invokes optional TLS atexit callback before standard table execution.


# Research: sources/security/openssl/util/platform_symbols/windows-symbols.txt

Source group: `group-027234-265af22e56a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/util/platform_symbols/unix-symbols.txt`

**Purpose**
- Curated UNIX-side symbol list for OpenSSL platform-symbol checks.
- Functions as a baseline/allowlist of external runtime symbols expected from system libc/libpthread/libdl/networking/syscall layers.

**Important symbols / configuration signals**
- Core C runtime and memory: `malloc`, `calloc`, `realloc`, `free`, `memcpy`, `memmove`, `memset`, `qsort`.
- File/stdio: `fopen`, `fopen64`, `fread`, `fwrite`, `fprintf`, `vsnprintf`, `stdin/stdout/stderr`.
- Networking: `socket`, `connect`, `accept`, `bind`, `listen`, `send*`, `recvfrom`, `getaddrinfo`, `getnameinfo`.
- Threading/sync: large `pthread_*` surface (mutex/cond/rwlock/TLS/thread lifecycle), `pthread_once`.
- Dynamic loading/introspection: `dlopen`, `dlsym`, `dlclose`, `dladdr`.
- Memory protection/locking: `mmap`, `mprotect`, `munmap`, `mlock`, `madvise`.
- Context/scheduling: `getcontext`, `setcontext`, `makecontext`, `_setjmp/_longjmp`, `nanosleep`, `poll`, `select`.
- Platform-specific/glibc-ish internals: `__errno_location`, `__ctype_*`, `__isoc23_strtol`, `__isoc99_sscanf`, `__xpg_strerror_r`, `__timezone`.
- Misc toolchain/runtime hooks: `_ITM_*`, `__gmon_start__`, `__cxa_*`.

**Dependencies implied**
- libc + libpthread + libdl + socket stack; likely also kernel/syscall ABI exposure.
- Reliance on some libc-implementation-specific symbols suggests glibc-oriented compatibility expectations.

**Integration role**
- Acts as a compatibility gate for which external UNIX symbols OpenSSL binaries/objects may reference.
- Helps detect unexpected new platform dependencies during build/release validation.

**Risks**
- libc drift risk: symbols like `__isoc23_strtol` can vary by distro/glibc version.
- Portability risk beyond glibc (musl/BSD libc) due to internal-symbol reliance.
- Security/code-quality risk from legacy APIs (`strcpy`, `strcat`, `sprintf`) if used unsafely in call sites.

**Study notes**
- Compare this list against current link maps/`nm -D` outputs to spot accidental dependency expansion.
- Track removals/additions of non-portable `__*` symbols first when debugging cross-distro failures.

---

## FILE: `sources/security/openssl/util/platform_symbols/windows-symbols.txt`

**Purpose**
- Curated Windows-side symbol baseline for OpenSSL platform-symbol validation.
- Enumerates allowed Win32/UCRT/VCRuntime/CryptoAPI/Winsock dependencies.

**Important symbols / configuration signals**
- Concurrency/runtime primitives: `CRITICAL_SECTION`, `SRWLock`, semaphores, TLS (`TlsAlloc/TlsGetValue/...`), fibers (`CreateFiberEx`, `SwitchToFiber`).
- Virtual memory/protection: `VirtualAlloc`, `VirtualFree`, `VirtualProtect`, `VirtualLock`.
- Crypto + cert store APIs: `CryptAcquireContextW`, `CryptGenRandom`, `CertOpenSystemStoreW`, `CertFindCertificateInStore`.
- Dynamic loading/system introspection: `LoadLibrary*`, `GetProcAddress`, `GetModuleHandle*`, `GetSystemInfo`.
- Console/I/O/error/eventing: `ReadConsole*`, `WriteFile`, `FormatMessageA`, `ReportEventW`.
- Winsock: `WSASocketA`, `WSAIoctl`.
- CRT/UCRT internal entry points: `__stdio_common_*`, `__acrt_iob_func`, `_beginthreadex`, `_wfopen`, `_stat64i32`, `__timezone`.
- C runtime/string set includes safer `_s` variants (`strcpy_s`, `strcat_s`, `strerror_s`) mixed with classic forms.

**Dependencies implied**
- Kernel32/NT runtime, UCRT/MSVCRT internals, Advapi/Crypt32, Winsock, and limited User32 (`MessageBoxW`).
- Tight coupling to Microsoft CRT internals and ABI details.

**Integration role**
- Defines expected external Windows symbol footprint, likely used by OpenSSL utility checks to prevent unintended dependency changes across builds/toolchains.

**Risks**
- CRT/internal symbol fragility across MSVC/UCRT version changes.
- ABI/toolchain mismatch risk when moving between Visual Studio generations.
- Mixed safe/unsafe C-string API presence may complicate secure-coding audits.

**Study notes**
- Validate list against produced import tables (`dumpbin /imports`) per toolchain version.
- Pay special attention to internal `__*`/`_crt_*` entries when upgrading compiler/runtime.


# Research: sources/security/openssl/ms/uplink-common.pl

Source group: `group-027029-4dff8a0caa2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/ms/applink.c`
- **Purpose:** Exports `OPENSSL_Applink()` from host app on Windows, returning a function-pointer table for CRT/file I/O bridging between app and OpenSSL.
- **Important symbols/config:** `APPLINK_*` index constants (`1..22`, `APPLINK_MAX`), `OPENSSL_ApplinkTable`, one-time init via `static int once`.
- **Dependencies:** `<stdio.h>`, `<io.h>`, `<fcntl.h>`; Windows CRT entry points (`_open`, `_read`, `_write`, `_lseek`, `_close`); compiler ABI attributes (`__cdecl`/`__stdcall`).
- **Integration role:** Producer side of the uplink contract; `uplink.c` dynamically looks up `OPENSSL_Applink` and consumes this table.
- **Risks:** Table index ABI must stay aligned with `uplink.h` macros and generated stubs; non-thread-safe one-time init pattern (benign in practice but unsynchronized); function-pointer casting/ABI mismatch risk on unusual toolchains.
- **Study notes:** `APPMACROS_ONLY` mode lets headers reuse constants without compiling runtime code; Borland-specific `_lseek` macro workaround hints at legacy compiler support constraints.

## `sources/security/openssl/ms/cmp.pl`
- **Purpose:** Binary file comparator used in build/test tooling.
- **Important symbols/config:** Chunk size `4096`, return code `$ret` (`0` equal, `1` different), reports first differing byte offset.
- **Dependencies:** Perl core (`sysread`, `unpack`, `binmode`), two input file args.
- **Integration role:** Utility script for deterministic file comparison in Windows-oriented OpenSSL build flows.
- **Risks:** Minimal error differentiation (EOF/read-error paths are compact); offset reporting depends on final buffered block logic and is tuned for first diff only.
- **Study notes:** Uses binary mode explicitly, so safe for CRLF-sensitive comparisons.

## `sources/security/openssl/ms/uplink-common.pl`
- **Purpose:** Shared Perl helper that extracts `APPLINK_MAX` from `applink.c` to size/generated uplink tables.
- **Important symbols/config:** `$N` = parsed `APPLINK_MAX`; script-relative resolution of `applink.c`.
- **Dependencies:** Perl runtime; readable neighboring `applink.c`.
- **Integration role:** Single source-of-truth bridge preventing hardcoded stub-count drift across arch-specific generators.
- **Risks:** Regex-based extraction is brittle to major formatting/name changes in `applink.c`; hard failure if exactly one match not found.
- **Study notes:** Embedded comment describes lazy-stub design: stubs self-dispatch through `OPENSSL_Uplink` until table entries are patched.

## `sources/security/openssl/ms/uplink-ia64.pl`
- **Purpose:** Generates IA-64 assembly implementing lazy uplink stubs and `OPENSSL_UplinkTable`.
- **Important symbols/config:** `$V=8` max arg count assumption; emits `lazy1..lazyN`, table header entry = `$N`.
- **Dependencies:** `uplink-common.pl`; Perl; IA-64 assembler syntax/toolchain.
- **Integration role:** Architecture-specific producer for `OPENSSL_UplinkTable` used by Windows IA-64 builds.
- **Risks:** Hardcoded calling-convention/register choreography is fragile; IA-64 path is legacy and likely under-tested.
- **Study notes:** Stub flow: call `OPENSSL_Uplink(table,index)` then reload/branch to patched target function pointer.

## `sources/security/openssl/ms/uplink-x86.pl`
- **Purpose:** Generates 32-bit x86 assembly stubs via OpenSSL perlasm.
- **Important symbols/config:** Requires `x86asm.pl`; emits `_lazyN` functions that call `OPENSSL_Uplink` then `jmp` through `OPENSSL_UplinkTable`.
- **Dependencies:** `uplink-common.pl`, `../crypto/perlasm/x86asm.pl`, Perl.
- **Integration role:** Build-time codegen for x86 uplink table/stubs.
- **Risks:** Depends on perlasm backend correctness; symbol naming/decoration sensitivity across assemblers.
- **Study notes:** Table layout mirrors other variants: entry 0 is max count, followed by lazy stub pointers.

## `sources/security/openssl/ms/uplink-x86_64.pl`
- **Purpose:** Generates Win64-capable x86_64 assembly stubs (through `x86_64-xlate.pl`) with unwind metadata.
- **Important symbols/config:** Optional `flavour`, output autodetection by extension, `_lazyN` stubs save/restore RCX/RDX/R8/R9 and stack space (`sub rsp,40`), emits `.pdata`/`.xdata`.
- **Dependencies:** `uplink-common.pl`, `../crypto/perlasm/x86_64-xlate.pl`, Perl.
- **Integration role:** Build-time generator for 64-bit Windows uplink trampoline table with exception/unwind compatibility.
- **Risks:** Calling-convention and unwind descriptors must stay exact; argument-save pattern assumes up to four register args are relevant across indirection.
- **Study notes:** Uses `@abi-omnipotent` typing and RIP-relative table addressing; explicit unwind info indicates SEH-awareness.

## `sources/security/openssl/ms/uplink.c`
- **Purpose:** Runtime resolver for uplink indirection on Windows: maps lazy table entries to host-provided `OPENSSL_Applink` implementations or fatal fallback.
- **Important symbols/config:** `OPENSSL_Uplink(volatile void **table, int index)`, static `apphandle`, `applinktable`, fatal `unimplemented()`, Unicode macro normalization, optional x86 inline-asm `LAZY(i)` table (up to 25).
- **Dependencies:** `windows.h`, `tchar.h`, `uplink.h`, `GetModuleHandle`, `GetProcAddress`, `TerminateProcess`, `OPENSSL_showfatal`.
- **Integration role:** Consumer side of `applink.c` contract; patches `OPENSSL_UplinkTable[index]` from lazy stub to real function pointer.
- **Risks:** Known non-MT-safe message buffer; volatile-based synchronization is weaker than explicit atomics; fatal termination on missing host hook; hardcoded x86 stub cap via `#if APPLINK_MAX > 25`.
- **Study notes:** Resolver failure modes are encoded into human-readable `msg` strings (`no host application`, `no OPENSSL_Applink`, `no ApplinkTable`), then function pointer remains `unimplemented`.

## `sources/security/openssl/ms/uplink.h`
- **Purpose:** Macro façade exposing typed `UP_*` calls that dispatch through `OPENSSL_UplinkTable`.
- **Important symbols/config:** Defines `APPMACROS_ONLY` before including `applink.c` to import `APPLINK_*` constants; macros like `UP_fprintf`, `UP_open`, `UP_read`, etc.
- **Dependencies:** `OPENSSL_UplinkTable[]` external definition; type aliases like `ossl_ssize_t`, `uintptr_t` expected from includer context.
- **Integration role:** Public-ish internal shim allowing OpenSSL code to call host CRT functions consistently through uplink indirection.
- **Risks:** Macro function-pointer casts are ABI/type fragile; compile failures if required integer/types are not included before this header.
- **Study notes:** This header is table-index ABI glue; any `APPLINK_*` reorder/addition requires coordinated updates across `applink.c`, uplink generators, and runtime table initialization.


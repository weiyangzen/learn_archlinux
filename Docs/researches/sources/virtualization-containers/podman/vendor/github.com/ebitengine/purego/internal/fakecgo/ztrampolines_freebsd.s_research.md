# Research: sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/ztrampolines_freebsd.s

Source group: `group-035242-91279c7b8445`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/abi_amd64.h`
- **Purpose:** Defines amd64 macros to bridge host C ABI to Go ABI0 for callback/trampoline entry/exit.
- **Important symbols/config:** `REGS_HOST_TO_ABI0_STACK`, `PUSH_REGS_HOST_TO_ABI0`, `POP_REGS_HOST_TO_ABI0`; split behavior for `GOOS_windows` vs SysV.
- **Dependencies/integration:** Used by amd64 assembly trampolines (`crosscall2`, threadentry) to preserve host callee-saved state before calling Go runtime entrypoints.
- **Risks/study notes:** ABI mismatch risk is high (register sets, DF flag, stack adjust symmetry); Windows path also preserves XMM6-15 and flags, SysV path is leaner and depends on frame-pointer compatibility.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/abi_arm64.h`
- **Purpose:** Arm64 save/restore helpers for host callee-saved GPR/FPR during host→Go transitions.
- **Important symbols/config:** `SAVE_R19_TO_R28`, `RESTORE_R19_TO_R28`, `SAVE_F8_TO_F15`, `RESTORE_F8_TO_F15`; macros do not adjust SP.
- **Dependencies/integration:** Consumed by arm64 assembly wrappers (`asm_arm64.s`, `trampolines_arm64.s`) which pre-allocate stack and invoke these macros.
- **Risks/study notes:** Callers must allocate exact stack space/offsets; macro uses `g` alias for R28 restoration, so wrong register assumptions break runtime state.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/abi_loong64.h`
- **Purpose:** Loong64 register spill/fill macros for host ABI to Go ABI0 handoff.
- **Important symbols/config:** `SAVE_/RESTORE_R22_TO_R31`, `SAVE_/RESTORE_F24_TO_F31`; note `g` is R22.
- **Dependencies/integration:** Used by Loong64 crosscall and threadentry trampolines to preserve callee-saved integer/FP registers.
- **Risks/study notes:** Offsets are caller-managed and SP-unadjusted; accidental overlap with local arg slots can corrupt callback args or `g`.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/abi_ppc64x.h`
- **Purpose:** PPC64 ABI bridge macros to stack/save/restore full host callee-saved state before entering Go.
- **Important symbols/config:** `SAVE_GPR/FPR/VR`, `SAVE_*_SIZE`, `SAVE_ALL_REG_SIZE`, `STACK_AND_SAVE_HOST_TO_GO_ABI`, `UNSTACK_AND_RESTORE_GO_TO_HOST_ABI`; requires 16-byte SP alignment.
- **Dependencies/integration:** Shared helper for PPC64 assembly; encapsulates LR/CR handling and frame layout assumptions for ELFv1/ELFv2/AIX-like rules.
- **Risks/study notes:** Most complex ABI surface here (GPR+FPR+vector+CR/LR); incorrect `extra` size/alignment or host ABI assumptions cause hard-to-debug crashes.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/asm_386.s`
- **Purpose:** `crosscall2` implementation for 386 C→Go callback path.
- **Important symbols/config:** Saves/restores `BP BX SI DI`; marshals `(fn,a,ctxt)` on stack; calls `runtime·cgocallback`.
- **Dependencies/integration:** Entry used by C/cgo-generated callback machinery when running fakecgo on 386.
- **Risks/study notes:** Must keep exact stack slot math (`$28-16`) and argument ordering; skipping `n` intentionally.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/asm_amd64.s`
- **Purpose:** amd64 `crosscall2` bridge from host ABI to Go callback ABI.
- **Important symbols/config:** Uses `PUSH/POP_REGS_HOST_TO_ABI0`, allocates 24-byte arg area, has Windows vs non-Windows register mapping.
- **Dependencies/integration:** Depends on `abi_amd64.h`; invokes `runtime·cgocallback`.
- **Risks/study notes:** Platform-specific arg registers (`DI/SI/CX` vs `CX/DX/R9`) must stay exact; bad stack cleanup breaks return path.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/asm_arm.s`
- **Purpose:** ARM32 `crosscall2` preserving C callee-saved regs and VFP state around Go callback.
- **Important symbols/config:** Saves R4-R12, LR, D8-D15; prepares args R0/R1/R3; calls `runtime·load_g` then `runtime·cgocallback`.
- **Dependencies/integration:** Bridge for hard-float ARM callback entry.
- **Risks/study notes:** Assumes hard-float ABI; frame arithmetic and push/pop ordering are fragile.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/asm_arm64.s`
- **Purpose:** arm64 `crosscall2` callback bridge.
- **Important symbols/config:** 24*8-byte frame; saves arg subset, callee-saved regs via `abi_arm64.h`, plus `(R29,R30)`.
- **Dependencies/integration:** Calls `runtime·load_g` and `runtime·cgocallback`; used when callbacks come from C ABI.
- **Risks/study notes:** Offset convention (“first arg at 8(RSP) in gc world”) is critical; any mismatch breaks callback argument decoding.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/asm_loong64.s`
- **Purpose:** Loong64 `crosscall2` entry shim.
- **Important symbols/config:** Allocates 23 slots, passes `(R4,R5,R7)` as `(fn,a,ctxt)`, preserves callee-saved integer/FP state.
- **Dependencies/integration:** Uses `abi_loong64.h`; calls `runtime·load_g` then `runtime·cgocallback`.
- **Risks/study notes:** Depends on correct calling convention (skip `R6` for `n`); restore order must mirror save order.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/asm_ppc64le.s`
- **Purpose:** PPC64LE `crosscall2` implementation optimized to avoid nosplit overflow.
- **Important symbols/config:** Saves LR/CR, TOC (`R2`), GPR/FPR only; `FIXED_FRAME=32`, `SAVE_SIZE=352`, omits vector-reg saves.
- **Dependencies/integration:** Uses `abi_ppc64x.h` GPR/FPR helpers; calls `runtime·load_g` and `runtime·cgocallback`.
- **Risks/study notes:** Deliberate deviation from full save set (no VR20-31) trades safety margin for stack size; maintainers should validate ABI guarantees for code paths touched.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/asm_riscv64.s`
- **Purpose:** riscv64 `crosscall2` callback bridge.
- **Important symbols/config:** Saves args `(X10,X11,X13)`, callee-saved ints (`X8/X9/X18..X26/g/X1`) and F regs (`F8,F9,F18..F27`), then restores.
- **Dependencies/integration:** Calls `runtime·load_g` and `runtime·cgocallback`.
- **Risks/study notes:** Frame size/slot indexing (`29*8`) must stay synchronized with save/restore sequences.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/asm_s390x.s`
- **Purpose:** s390x `crosscall2` implementation with standard C frame linkage.
- **Important symbols/config:** Saves R6-R15 in caller save area, allocates 96 bytes, preserves F8-F15, sets args from R2/R3/R5.
- **Dependencies/integration:** Calls `runtime·load_g` and `runtime·cgocallback`; restores registers and frame.
- **Risks/study notes:** Uses architecture-specific convention (register save area at `48(R15)`); frame math is ABI-sensitive.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/callbacks.go`
- **Purpose:** Exposes runtime/cgo-like exported symbols and function pointers via `go:linkname` for fakecgo mode.
- **Important symbols/config:** `_cgo_init`, `_cgo_thread_start`, `_cgo_notify_runtime_init_done`, `_cgo_pthread_key_created`, `_cgo_bindm`, `_set_crosscall2`; closure vars like `threadentry_call`.
- **Dependencies/integration:** Connects runtime expectations to fakecgo trampolines; closure indirection avoids race instrumentation issues on some builds.
- **Risks/study notes:** `go:linkname` contracts are brittle across Go versions; comments indicate unresolved TODO parity gaps with runtime/cgo.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/doc.go`
- **Purpose:** Package-level design/usage doc for fakecgo.
- **Important symbols/config:** Build tag `!cgo && (darwin || freebsd || linux || netbsd)`; `go:generate go run gen.go`.
- **Dependencies/integration:** Declares goal of mirroring runtime/cgo naming and serving as fallback when CGO is disabled.
- **Risks/study notes:** Documentation states limited support (notably no `c-archive`); useful baseline when triaging unsupported combinations.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/fakecgo.go`
- **Purpose:** Declares assembly-implemented low-level hooks used by Go code.
- **Important symbols/config:** `setg_trampoline(setg,G)` and `call5(fn,a1..a5)`.
- **Dependencies/integration:** Core abstraction for calling C symbols and setting TLS `g` without real cgo runtime.
- **Risks/study notes:** Signature correctness is critical; all generated wrappers rely on `call5` ABI behavior.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/freebsd.go`
- **Purpose:** Defines FreeBSD CRT-required globals when not linking normal crt0/cgo.
- **Important symbols/config:** `environ`, `__progname` via linkname/export directives; note requiring `-gcflags ...=-std`.
- **Dependencies/integration:** Prevents missing symbol issues in libc during fakecgo-based builds.
- **Risks/study notes:** Build flag caveat is operationally important; missing it can fail at link/load time.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/go_darwin.go`
- **Purpose:** Darwin-specific implementations of cgo init/thread startup/thread entry in pure Go.
- **Important symbols/config:** `_cgo_sys_thread_start`, `threadentry`, `x_cgo_init`, `setg_func`, `threadentry_trampolineABI0`; uses `pthread_get_stacksize_np`.
- **Dependencies/integration:** Uses `malloc/free`, pthread wrappers, `setg_trampoline`; participates in runtime bootstrap and thread creation.
- **Risks/study notes:** Direct runtime-adjacent logic (`stacklo`, TLS `setg`) is sensitive; TODOs mention iOS not supported.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/go_freebsd.go`
- **Purpose:** FreeBSD variants of startup/thread entry/init routines.
- **Important symbols/config:** Same structure as Linux; includes msan-era malloc workaround in `x_cgo_init`.
- **Dependencies/integration:** pthread wrappers + `setg_trampoline` + callback trampolines.
- **Risks/study notes:** Uses stacklo approximation from local variable address (commented as acceptable); potential divergence from upstream runtime behavior.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/go_libinit.go`
- **Purpose:** Shared runtime-initialization and thread-binding helpers.
- **Important symbols/config:** `runtime_init_cond/mu/done`, `x_cgo_notify_runtime_init_done`, `x_cgo_bindm`, `_cgo_try_pthread_create` retry loop.
- **Dependencies/integration:** Called by runtime-facing trampolines; relies on `call5` C wrappers and pthread primitives.
- **Risks/study notes:** Retry/backoff constants (`20` tries, ms sleep scaling) are policy choices; bindm assumes `pthread_setspecific` success.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/go_linux.go`
- **Purpose:** Linux-specific thread start and cgo init shims.
- **Important symbols/config:** `_cgo_sys_thread_start`, `threadentry`, `x_cgo_init`, `setg_func`; includes msan workaround block.
- **Dependencies/integration:** Same thread/bootstrap path as other OS files, with Linux symbol set in generated wrappers.
- **Risks/study notes:** Runtime bootstrap math for `g.stacklo` is subtle; failure path calls `abort()` directly.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/go_netbsd.go`
- **Purpose:** NetBSD-specific thread handling/init with signal-stack fix.
- **Important symbols/config:** `threadentry` disables inherited alt signal stack (`sigaltstack` + `SS_DISABLE`), then sets `g` and runs function.
- **Dependencies/integration:** Uses shared pthread init path plus NetBSD-only `sigaltstack` bindings.
- **Risks/study notes:** NetBSD signal stack behavior is an OS-specific pitfall; this file documents and patches that runtime interaction.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/go_setenv.go`
- **Purpose:** Runtime-exposed set/unset env wrappers.
- **Important symbols/config:** `x_cgo_setenv`, `x_cgo_unsetenv`; both `nosplit`/`norace`.
- **Dependencies/integration:** Called through trampolines registered as runtime `_cgo_setenv/_cgo_unsetenv`.
- **Risks/study notes:** Minimal logic; correctness depends on low-level `setenv/unsetenv` wrappers and ABI bridge.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/go_util.go`
- **Purpose:** Shared implementation of `_cgo_thread_start` high-level logic.
- **Important symbols/config:** `x_cgo_thread_start` allocates/copies `ThreadStart` manually via `unsafe.Slice` to avoid write barriers.
- **Dependencies/integration:** Calls OS-specific `_cgo_sys_thread_start`; uses `malloc` and `abort`.
- **Risks/study notes:** Manual pointer-word copy assumes plain-pointer layout and exact `ThreadStart` size semantics.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/iscgo.go`
- **Purpose:** Forces runtime to treat build as “cgo present.”
- **Important symbols/config:** `//go:linkname _iscgo runtime.iscgo`, initialized `true`.
- **Dependencies/integration:** Backup mechanism when dynamic function-pointer setup is unreliable.
- **Risks/study notes:** Hardwires runtime mode; if fakecgo wiring is incomplete, this can expose deeper runtime/cgo assumptions.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/libcgo.go`
- **Purpose:** Core type definitions mimicking minimal libc/pthread ABI surface.
- **Important symbols/config:** `size_t`, `sigset_t`, `pthread_attr_t`, `pthread_t`, `pthread_key_t`, `sighow` constants, `G`, `ThreadStart`.
- **Dependencies/integration:** Shared by all OS files and generated symbol wrappers.
- **Risks/study notes:** Fixed-size struct/array assumptions are architecture/OS sensitive; comments cite source links but future libc changes are a risk.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/libcgo_darwin.go`
- **Purpose:** Darwin definitions for pthread mutex/cond and initializers.
- **Important symbols/config:** `pthread_mutex_t`, `pthread_cond_t` opaque structs with magic `sig` initializers.
- **Dependencies/integration:** Supports `go_libinit.go` mutex/cond operations on Darwin.
- **Risks/study notes:** ABI layout constants are brittle against OS changes; `stack_t` intentionally unimplemented here.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/libcgo_freebsd.go`
- **Purpose:** FreeBSD pthread type aliases and initializer values.
- **Important symbols/config:** `pthread_cond_t/pthread_mutex_t` as `uintptr`, zero initializers.
- **Dependencies/integration:** Used by runtime init lock/cond code.
- **Risks/study notes:** Simplified representation depends on FreeBSD ABI expectations in called C functions.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/libcgo_linux.go`
- **Purpose:** Linux pthread type placeholders and initializer defaults.
- **Important symbols/config:** `pthread_cond_t` and `pthread_mutex_t` as `[48]byte`.
- **Dependencies/integration:** Enables calling pthread lock/cond APIs from pure Go via `call5`.
- **Risks/study notes:** Hardcoded object size may vary by libc/arch; build tags currently constrain expected targets.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/libcgo_netbsd.go`
- **Purpose:** NetBSD-specific pthread aliases plus concrete `stack_t` and `SS_DISABLE`.
- **Important symbols/config:** `stack_t{ss_sp, ss_flags, ss_size}`, `SS_DISABLE=0x004`.
- **Dependencies/integration:** Required for NetBSD `sigaltstack` handling in `go_netbsd.go`.
- **Risks/study notes:** `stack_t` layout must match libc/kernel expectation; source links are included for traceability.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/netbsd.go`
- **Purpose:** NetBSD CRT symbol definitions (`environ`, `__progname`, `__ps_strings`).
- **Important symbols/config:** `go:linkname` globals only.
- **Dependencies/integration:** Supplies process metadata symbols expected by libc when fakecgo replaces standard startup linkage.
- **Risks/study notes:** Missing/incorrect symbol export here can break dynamic loader/libc behavior early.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/setenv.go`
- **Purpose:** Publishes runtime `_cgo_setenv` and `_cgo_unsetenv` entry pointers to trampolines.
- **Important symbols/config:** Linknames `x_cgo_setenv_trampoline`, `x_cgo_unsetenv_trampoline` to runtime symbols.
- **Dependencies/integration:** Ties runtime env mutation hooks to fakecgo Go implementations via assembly shim.
- **Risks/study notes:** Pure wiring file; sensitive to symbol names and runtime internal API stability.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/trampolines_386.s`
- **Purpose:** i386 trampoline set converting C ABI calls into Go-callable entrypoints and vice versa.
- **Important symbols/config:** `x_cgo_*_trampoline`, `threadentry_trampoline`, `setg_trampoline`, `call5`; explicit stack-offset comments.
- **Dependencies/integration:** Dispatches through function-pointer vars (`x_cgo_*_call`) defined in Go; used when fakecgo exposes runtime hooks.
- **Risks/study notes:** Heavy manual stack offset logic around frame size/prologue; easy source of off-by-4 regressions.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/trampolines_amd64.s`
- **Purpose:** amd64 trampoline suite for runtime hook entry and generic `call5`.
- **Important symbols/config:** Uses function-pointer indirection vars, `PUSH_REGS_HOST_TO_ABI0` in `threadentry_trampoline`, 16-byte stack alignment in `call5`.
- **Dependencies/integration:** Connects C-calling runtime hooks to Go functions and provides Go→C function call primitive.
- **Risks/study notes:** Explicitly zeroes X15 before ABIInternal call; stack alignment and preserved BP handling are critical for C callees.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/trampolines_arm.s`
- **Purpose:** ARM32 trampoline equivalents for runtime hook bridging and `call5`.
- **Important symbols/config:** Writes args into stack slots expected by Go ABI0; `call5` keeps AAPCS 8-byte alignment and passes 5th arg via stack.
- **Dependencies/integration:** Uses Go-side function-pointer dispatch vars (`x_cgo_*_call`, `threadentry_call`).
- **Risks/study notes:** Stack/register conventions differ from arm64; alignment bugs here can silently corrupt calls.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/trampolines_arm64.s`
- **Purpose:** arm64 trampolines for C→Go runtime hooks and Go→C `call5`.
- **Important symbols/config:** Simple register-compatible dispatch (`R0-R7`), plus full register-save `threadentry_trampoline` using `abi_arm64.h`.
- **Dependencies/integration:** Central glue for fakecgo on arm64; uses closure-dispatched Go funcs.
- **Risks/study notes:** `threadentry_trampoline` forcibly sets `R0=0` after call (TODO comment); return-value semantics deserve verification.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/trampolines_loong64.s`
- **Purpose:** Loong64 runtime-hook trampolines and `call5`.
- **Important symbols/config:** Uses `R23` temporary, stack-slot argument staging for Go calls, register-save in `threadentry_trampoline`.
- **Dependencies/integration:** Depends on `abi_loong64.h` and Go function-pointer variables.
- **Risks/study notes:** `call5` stores return from `R4`; correctness hinges on Loong64 ABI return-register choice.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/trampolines_ppc64le.s`
- **Purpose:** PPC64LE trampolines for both C→Go and Go→C directions under ELFv2 frame rules.
- **Important symbols/config:** Repeated LR/CR save/restore pattern, 32-byte linkage frames, `setg_trampoline` special handling with `runtime·load_g`, `call5` uses `CTR`.
- **Dependencies/integration:** Bridges runtime hooks and C symbol invocation while respecting PPC64LE ABI contracts.
- **Risks/study notes:** Most subtle file after `abi_ppc64x.h`; comments document two frame patterns and R0 zeroing expectations critical for Go assembly correctness.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/trampolines_riscv64.s`
- **Purpose:** riscv64 trampolines for runtime hooks and `call5`.
- **Important symbols/config:** Uses `X5` temp, argument remap from Go FP slots to `X10..X14`, simple C→Go wrappers.
- **Dependencies/integration:** Connects generated symbol wrappers and Go runtime hook implementations.
- **Risks/study notes:** Minimalist implementation; must preserve riscv64 ABI expectations for return in `X10`.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/zsymbols.go`
- **Purpose:** Generated core wrappers for libc/pthread functions plus linkname-resolved ABI0 symbol pointers.
- **Important symbols/config:** Wrapper funcs (`malloc`, `pthread_*`, etc.), `*_ABI0` vars via `go:linkname`, ubiquitous `call5`.
- **Dependencies/integration:** Primary API layer consumed by `go_*` implementation files for libc/pthread operations.
- **Risks/study notes:** Generated file should not be hand-edited; wrapper signatures and argument widths must exactly match C functions.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/zsymbols_darwin.go`
- **Purpose:** Generated Darwin-specific dynamic imports and wrappers.
- **Important symbols/config:** `go:cgo_import_dynamic` bindings to `/usr/lib/libSystem.B.dylib`; wrappers for `pthread_self`, `pthread_get_stacksize_np`, `pthread_attr_setstacksize`.
- **Dependencies/integration:** Extends base `zsymbols.go` with Darwin-only calls used by `go_darwin.go`.
- **Risks/study notes:** Hardcoded library path and symbol names are platform-coupled.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/zsymbols_freebsd.go`
- **Purpose:** FreeBSD dynamic symbol imports and wrappers for missing base calls.
- **Important symbols/config:** Imports from `libc.so.7` and `libpthread.so`; wraps `pthread_attr_getstacksize` and `pthread_attr_destroy`.
- **Dependencies/integration:** Used by FreeBSD init path (`x_cgo_init` stack sizing / attr cleanup).
- **Risks/study notes:** Library sonames are explicit; ABI/soname drift can break resolution.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/zsymbols_linux.go`
- **Purpose:** Linux dynamic imports and wrappers for pthread attr helpers.
- **Important symbols/config:** Imports from `libc.so.6` and `libpthread.so.0`; wrappers mirror FreeBSD set.
- **Dependencies/integration:** Supports Linux startup/init path.
- **Risks/study notes:** Hardcoded sonames assume glibc-style environment.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/zsymbols_netbsd.go`
- **Purpose:** NetBSD dynamic imports plus wrappers including `sigaltstack`.
- **Important symbols/config:** Adds `sigaltstackABI0`, `pthread_attr_getstacksize/destroy`.
- **Dependencies/integration:** Required by NetBSD `threadentry` signal-stack disable step.
- **Risks/study notes:** Extra syscall bridge broadens failure surface compared to other OS files.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/ztrampolines_darwin.s`
- **Purpose:** Generated tiny assembly stubs exposing imported Darwin symbols for `go:linkname`.
- **Important symbols/config:** `_pthread_self`, `_pthread_get_stacksize_np`, `_pthread_attr_setstacksize` jump to `purego_*`.
- **Dependencies/integration:** Needed because direct `go:linkname` to C functions is not possible.
- **Risks/study notes:** Mechanical but required glue; symbol naming must match generated Go files.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/ztrampolines_freebsd.s`
- **Purpose:** FreeBSD stub jumps for pthread attr helper symbols.
- **Important symbols/config:** `_pthread_attr_getstacksize`, `_pthread_attr_destroy` → `purego_*`.
- **Dependencies/integration:** Complements `zsymbols_freebsd.go`.
- **Risks/study notes:** Pure generated indirection layer; breakage usually indicates generation/toolchain mismatch.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/ztrampolines_linux.s`
- **Purpose:** Linux stub jumps for pthread attr helper symbols.
- **Important symbols/config:** Same two stubs as FreeBSD variant.
- **Dependencies/integration:** Complements `zsymbols_linux.go`.
- **Risks/study notes:** Minimal but essential for symbol linkage.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/ztrampolines_netbsd.s`
- **Purpose:** NetBSD stubs for `sigaltstack` and pthread attr helper imported symbols.
- **Important symbols/config:** `_sigaltstack`, `_pthread_attr_getstacksize`, `_pthread_attr_destroy`.
- **Dependencies/integration:** Supports NetBSD-specific generated wrappers.
- **Risks/study notes:** Incorrect stub names would surface as unresolved linkname targets.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/internal/fakecgo/ztrampolines_stubs.s`
- **Purpose:** Cross-OS generated stubs for common libc/pthread symbols used by fakecgo.
- **Important symbols/config:** Jumps for `_malloc`, `_free`, `_setenv`, `_pthread_*`, etc.
- **Dependencies/integration:** Shared foundation used by `zsymbols.go` linkname pointers.
- **Risks/study notes:** Broad blast radius: any symbol mismatch here affects all fakecgo runtime interactions with libc/pthread.


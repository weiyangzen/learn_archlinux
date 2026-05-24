# Research: sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/syscall_sysv_stackargs.go

Source group: `group-035237-4dd20faef079`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/.gitignore`
- **Purpose:** Ignore editor backup files (`*~`) in this vendored module.
- **Key config/symbols:** Single glob pattern `*~`.
- **Dependencies/integration:** No runtime impact; repo hygiene only.
- **Risks/study notes:** Minimal risk; confirms upstream includes lightweight ignore policy.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/LICENSE`
- **Purpose:** Apache-2.0 license text for PureGo distribution and reuse.
- **Key config/symbols:** Standard Apache sections (copyright, patent grant, NOTICE handling, warranty disclaimer).
- **Dependencies/integration:** Governs legal use of vendored code inside Podman source tree.
- **Risks/study notes:** Redistribution/modification must preserve notices and license terms; verify NOTICE requirements when repackaging.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/README.md`
- **Purpose:** High-level design and support matrix for calling C without cgo.
- **Key config/symbols:** Tier1/Tier2 platform table, `RegisterFunc`, `Dlopen/Dlsym`, `CGO_ENABLED` caveats, fakecgo flags.
- **Dependencies/integration:** Explains linkage with runtime/cgo-derived code, fakecgo, architecture-specific ABI paths.
- **Risks/study notes:** Important constraints on float/arch support and struct ABI behavior; this is the main orientation doc for debugging portability issues.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/abi_amd64.h`
- **Purpose:** Assembly macros to bridge host ABI and Go ABI0 on amd64.
- **Key config/symbols:** `PUSH_REGS_HOST_TO_ABI0`, `POP_REGS_HOST_TO_ABI0`, `REGS_HOST_TO_ABI0_STACK`, Windows vs SysV branches.
- **Dependencies/integration:** Used by callback trampolines and ABI-crossing assembly.
- **Risks/study notes:** Register save/restore mismatch is catastrophic; Windows path includes XMM6–XMM15 and flags handling.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/abi_arm64.h`
- **Purpose:** ARM64 macros for saving/restoring callee-saved GPR/FPR sets during ABI transitions.
- **Key config/symbols:** `SAVE_R19_TO_R28`, `SAVE_F8_TO_F15`, restore counterparts.
- **Dependencies/integration:** Included by ARM64 callback assembly.
- **Risks/study notes:** Caller must pre-allocate stack space; macros do not adjust SP.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/abi_loong64.h`
- **Purpose:** Loong64 ABI transition save/restore macros.
- **Key config/symbols:** `SAVE_R22_TO_R31`, `SAVE_F24_TO_F31`, note `g` is `R22`.
- **Dependencies/integration:** Used in Loong64 callback/ABI bridge assembly.
- **Risks/study notes:** Same manual-stack-space requirement; wrong offsets corrupt runtime state.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/cgo.go`
- **Purpose:** Force runtime cgo initialization when `CGO_ENABLED=1` on Unix-like targets.
- **Key config/symbols:** Build tag `cgo && (darwin || freebsd || linux || netbsd)`, blank imports `runtime/cgo` and `internal/cgo`.
- **Dependencies/integration:** Ensures TLS and runtime hooks expected by foreign libraries are initialized.
- **Risks/study notes:** Missing this path can break frameworks needing cgo runtime setup despite pure-Go calls.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/dlerror.go`
- **Purpose:** Error type wrapper for dlopen-family failures.
- **Key config/symbols:** `type Dlerror struct { s string }`, `Error() string`.
- **Dependencies/integration:** Returned by `Dlopen`, `Dlsym`, `Dlclose` on Unix.
- **Risks/study notes:** Unix-only type; callers need platform-conditional handling vs Windows APIs.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/dlfcn.go`
- **Purpose:** Core Unix dynamic-loader wrappers and symbol binding.
- **Key config/symbols:** `fnDlopen/fnDlsym/fnDlerror/fnDlclose`, `RegisterFunc` in `init`, `//go:linkname` stubs.
- **Dependencies/integration:** Depends on `dlfcn_stubs.s` and OS-specific `cgo_import_dynamic` symbol exports.
- **Risks/study notes:** ABI/linkname path is fragile across toolchain changes; `Dlclose` error semantics rely on C return convention being correctly mapped.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/dlfcn_android.go`
- **Purpose:** Android-specific `dl*` wrappers using internal cgo helper package.
- **Key config/symbols:** Arch-conditional constants (`RTLD_*`) computed via `is32bit/is64bit`.
- **Dependencies/integration:** Delegates to `internal/cgo` implementations.
- **Risks/study notes:** Constant derivation is subtle and ABI-sensitive; validate against bionic headers when upgrading.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/dlfcn_darwin.go`
- **Purpose:** Darwin constants and symbol import directives for libSystem `dl*`.
- **Key config/symbols:** `RTLD_*` constants, `//go:cgo_import_dynamic` entries including `purego_error`.
- **Dependencies/integration:** Feeds `dlfcn_stubs.s` jumps and syscall assembly errno capture.
- **Risks/study notes:** Hardcoded library path and pseudo-handle value assumptions should track macOS ABI docs.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/dlfcn_freebsd.go`
- **Purpose:** FreeBSD `RTLD_*` constants.
- **Key config/symbols:** `intSize`-dependent `RTLD_DEFAULT`, fixed lazy/now/global/local constants.
- **Dependencies/integration:** Used by cross-platform APIs for consistent constants.
- **Risks/study notes:** Relies on header compatibility across FreeBSD versions.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/dlfcn_linux.go`
- **Purpose:** Linux (non-Android) `RTLD_*` constants.
- **Key config/symbols:** Build tag `!android`, glibc-style values.
- **Dependencies/integration:** Backing constants for `Dlopen` calls.
- **Risks/study notes:** Musl/glibc differences are usually compatible here, but worth confirming on non-glibc distros.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/dlfcn_netbsd.go`
- **Purpose:** NetBSD `RTLD_*` constants.
- **Key config/symbols:** `intSize`-dependent `RTLD_DEFAULT`.
- **Dependencies/integration:** Shared API constant layer.
- **Risks/study notes:** Recently added (2025 copyright); portability path may be newer/less battle-tested.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/dlfcn_nocgo_freebsd.go`
- **Purpose:** No-cgo FreeBSD dynamic imports.
- **Key config/symbols:** `//go:cgo_import_dynamic purego_* ... "libc.so.7"`.
- **Dependencies/integration:** Supplies symbol targets for `dlfcn_stubs.s` in fakecgo mode.
- **Risks/study notes:** Library SONAME pinning (`libc.so.7`) can break on ABI major changes.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/dlfcn_nocgo_linux.go`
- **Purpose:** No-cgo Linux dynamic imports for `dl*`.
- **Key config/symbols:** Imports from `libdl.so.2`, plus blank import dynamic `_ _` workaround.
- **Dependencies/integration:** Required for cgo-disabled loader operations via stubs.
- **Risks/study notes:** Comments note output/DT_NEEDED quirks across arch; linker behavior should be regression-tested.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/dlfcn_nocgo_netbsd.go`
- **Purpose:** No-cgo NetBSD dynamic imports.
- **Key config/symbols:** `dl*` imported from `libc.so`.
- **Dependencies/integration:** Supports NetBSD cgo-disabled path.
- **Risks/study notes:** Simpler mapping but relies on libc exporting full `dl*` API.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/dlfcn_playground.go`
- **Purpose:** Stub implementations for `faketime`/playground builds.
- **Key config/symbols:** Build tag `faketime`, `errors.New("...not supported...")`.
- **Dependencies/integration:** Prevents unsupported runtime linking in playground constraints.
- **Risks/study notes:** Clear failure mode; callers should expect and handle these errors in test-like environments.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/dlfcn_stubs.s`
- **Purpose:** Assembly jump stubs from Go-visible symbols to imported `purego_*` dynamic symbols.
- **Key config/symbols:** `TEXT dlopen/dlsym/dlerror/dlclose` with `JMP`.
- **Dependencies/integration:** Bridges linknamed vars in `dlfcn.go` to actual imported functions.
- **Risks/study notes:** Tiny but critical indirection layer; build tags tightly scope supported environments.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/func.go`
- **Purpose:** Core FFI engine (`RegisterFunc`/`RegisterLibFunc`) mapping Go function signatures to C ABI calls.
- **Key config/symbols:** `RegisterFunc`, `addValue`, register counters, struct support gates, Darwin ARM64 stack packing helpers, `sync.Pool` for syscall args.
- **Dependencies/integration:** Uses reflection, runtime `cgocall`, per-arch `addStruct/getStruct`, callback creation, string conversion helpers.
- **Risks/study notes:** Highest complexity/risk area: ABI mismatch, struct padding assumptions, lifetime rules, float/arch edge cases; key file for correctness audits.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/gen.go`
- **Purpose:** Generation hook for callback trampoline table.
- **Key config/symbols:** `//go:generate go run wincallback.go`.
- **Dependencies/integration:** Produces `zcallback_*` assembly files.
- **Risks/study notes:** Generated artifacts must stay in sync with `maxCB` and callback entry-size logic.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/go_runtime.go`
- **Purpose:** Link runtime `cgocall` into package.
- **Key config/symbols:** `//go:linkname runtime_cgocall runtime.cgocall`.
- **Dependencies/integration:** Central execution bridge for low-level syscall trampolines.
- **Risks/study notes:** Relies on runtime internals; potential breakage across Go runtime changes.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/is_ios.go`
- **Purpose:** Compile-time guard forbidding iOS + `!cgo` builds.
- **Key config/symbols:** sentinel `_PUREGO_REQUIRES_CGO_ON_IOS`.
- **Dependencies/integration:** Fails build intentionally if unsupported mode selected.
- **Risks/study notes:** Explicitly documents product limitation and avoids silent runtime faults.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/nocgo.go`
- **Purpose:** Enable fake cgo runtime wiring when `CGO_ENABLED=0` on Unix-like platforms.
- **Key config/symbols:** build tag `!cgo`, blank import `internal/fakecgo`.
- **Dependencies/integration:** Hooks runtime variables (`iscgo`, init hooks, env hooks) via linkname in fakecgo package.
- **Risks/study notes:** Critical for non-cgo correctness; fake runtime parity with real cgo must be maintained.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/struct_386.go`
- **Purpose:** Explicitly disable struct arg/return support on 386.
- **Key config/symbols:** panic stubs for `addStruct/getStruct` and bundling helpers.
- **Dependencies/integration:** Satisfies interface surface expected by shared calling code.
- **Risks/study notes:** Intentional limitation; if struct support is needed on 386 this file is starting point.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/struct_amd64.go`
- **Purpose:** amd64 struct ABI packing/unpacking for arguments and returns.
- **Key config/symbols:** `getStruct`, `addStruct`, `_SSE/_INTEGER` classification, `placeStack`, `tryPlaceRegister`.
- **Dependencies/integration:** Called from `func.go` during call setup/teardown.
- **Risks/study notes:** ABI classification bugs cause subtle data corruption; stack-copy path intentionally preserves padding semantics.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/struct_arm.go`
- **Purpose:** ARM32 struct support with simplified behavior.
- **Key config/symbols:** Pointer-based pass for many structs, TODO comments for proper EABI handling.
- **Dependencies/integration:** Hooks into common struct pathway.
- **Risks/study notes:** Marked simplifications may diverge from strict ARM ABI; higher risk for complex struct interop.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/struct_arm64.go`
- **Purpose:** ARM64 struct ABI implementation (including Darwin-specific stack packing behavior).
- **Key config/symbols:** `isHFA`, `isHVA`, `placeRegistersDarwin`, `bundleStackArgs`, `collectStackArgs`, `copyStruct8ByteChunks`.
- **Dependencies/integration:** Main struct logic for arm64 in `RegisterFunc`.
- **Risks/study notes:** Complex and platform-conditional; Darwin packed-stack handling is especially error-prone and high-value test target.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/struct_loong64.go`
- **Purpose:** Loong64 struct marshaling/unmarshaling.
- **Key config/symbols:** register-vs-pointer split at 16 bytes, `_FLOAT/_INT` classification.
- **Dependencies/integration:** Used by core call path for loong64 targets.
- **Risks/study notes:** Newer arch support; verify against upstream ABI docs and mixed-field structs.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/struct_ppc64le.go`
- **Purpose:** PPC64LE struct handling for returns and small-aggregate passing.
- **Key config/symbols:** `placeSmallAggregatePPC64LE`, stack fallback pointer, HFA checks via `isAllSameFloat`.
- **Dependencies/integration:** Supports newer ppc64le syscall/callback assembly paths.
- **Risks/study notes:** Endianness/slot interpretation and float aggregate rules are key correctness areas.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/struct_riscv64.go`
- **Purpose:** RISCV64 struct marshaling logic.
- **Key config/symbols:** `placeSmallAggregateRISCV64`, NaN-boxing note for float32 in FPRs.
- **Dependencies/integration:** Coupled to riscv64 syscall trampoline register contracts.
- **Risks/study notes:** Float register encoding details are ABI-sensitive; must be tested with mixed float/int struct cases.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/struct_s390x.go`
- **Purpose:** s390x struct marshaling.
- **Key config/symbols:** small aggregate register reconstruction and stack pointer return for large structs.
- **Dependencies/integration:** Works with s390x-specific syscall/callback big-endian handling.
- **Risks/study notes:** Big-endian effects are easy to mis-handle; verify with sub-word field layouts.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/sys_386.s`
- **Purpose:** Linux i386 callable trampoline (`syscall15X`) to invoke foreign C function pointers.
- **Key config/symbols:** 32-arg stack setup, x87 return capture into `f1`, `syscall15XABI0` symbol export.
- **Dependencies/integration:** Invoked via `runtime_cgocall` using `syscall15Args`.
- **Risks/study notes:** Hand-unrolled stack writes and x87 return handling are brittle; critical for 32-bit float correctness.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/sys_amd64.s`
- **Purpose:** Unix amd64 trampoline and callback entry bridge.
- **Key config/symbols:** argument register loads, stack spill for a7-a15, Darwin errno fetch (`purego_error`), `callbackasm1`.
- **Dependencies/integration:** Used by `syscall_sysv.go` and callback compilation pipeline.
- **Risks/study notes:** ABI transition macros from `abi_amd64.h` are central; callback index derivation depends on entry size math.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/sys_arm.s`
- **Purpose:** Linux ARM32 trampoline for foreign calls.
- **Key config/symbols:** R0-R3 integer arg regs, stack spill for a5+, VFP loads/stores, BLX via raw `WORD`.
- **Dependencies/integration:** Bound to 32-bit `syscall15Args` layout.
- **Risks/study notes:** Thumb interworking and manual opcode emission are fragile; ABI compliance should be validated on hard-float targets.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/sys_arm64.s`
- **Purpose:** ARM64 syscall trampoline across Unix/Windows targets.
- **Key config/symbols:** loads F0-F7, R0-R8 (with `arm64_r8`), stack a9-a15, Darwin errno path.
- **Dependencies/integration:** Core call engine for arm64 paths in `RegisterFunc`.
- **Risks/study notes:** Hidden return pointer in R8 path must stay aligned with struct-return logic in Go code.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/sys_loong64.s`
- **Purpose:** Loong64 Linux trampoline for C calls.
- **Key config/symbols:** R4-R11 integer regs, F0-F7 float regs, a9-a15 stack spill.
- **Dependencies/integration:** Used by loong64 syscall bridge.
- **Risks/study notes:** Relatively new architecture support; regression tests should emphasize mixed arg types and return registers.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/sys_ppc64le.s`
- **Purpose:** PPC64LE ELFv2 trampoline.
- **Key config/symbols:** frame layout with back chain/LR/TOC/param save area, R3-R10 + F1-F8 arg mapping.
- **Dependencies/integration:** Paired with `struct_ppc64le.go` and stackargs callback model.
- **Risks/study notes:** TOC/LR preservation is mandatory on PPC64LE; frame-size/offset mistakes are high impact.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/sys_riscv64.s`
- **Purpose:** RISCV64 Linux trampoline.
- **Key config/symbols:** a0-a7 (`X10-X17`), fa0-fa7 (`F10-F17`), explicit callee-saved/restored regs.
- **Dependencies/integration:** Feeds syscall results back into shared struct.
- **Risks/study notes:** ABI register usage is explicit; stack alignment and RA preservation are key correctness points.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/sys_s390x.s`
- **Purpose:** s390x ELF ABI trampoline.
- **Key config/symbols:** integer regs R2-R6, float regs F0/F2/F4/F6, STMG/LMG save-restore pattern.
- **Dependencies/integration:** Supports s390x call path (currently with cgo caveat in build tags elsewhere).
- **Risks/study notes:** Big-endian ABI and register-save conventions are strict; strong candidate for architecture-specific test coverage.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/sys_unix_386.s`
- **Purpose:** i386 callback trampoline stage (`callbackasm1`) from C into Go callback dispatcher.
- **Key config/symbols:** copies up to 64 stack args, constructs `callbackArgs`, calls `crosscall2`.
- **Dependencies/integration:** Works with generated `zcallback_386.s` and `callbackWrap` in Go.
- **Risks/study notes:** Large manual copy block is error-prone; stack layout assumptions must track `callbackMaxFrame`.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/sys_unix_arm.s`
- **Purpose:** ARM callback bridge from C ABI to Go callback handler.
- **Key config/symbols:** saves R0-R3 + F0-F7, builds `callbackArgs`, calls `crosscall2`.
- **Dependencies/integration:** Used with generated ARM callback entry table.
- **Risks/study notes:** Hard-float assumptions are explicit; mismatch with soft-float environments would fail.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/sys_unix_arm64.s`
- **Purpose:** ARM64 Unix callback bridge with ABI transition safety.
- **Key config/symbols:** register snapshot of R0-R7/F0-F7, save of R27/R30, `callbackWrap_call` invocation.
- **Dependencies/integration:** Uses `abi_arm64.h`; consumed by callback entry stubs.
- **Risks/study notes:** Special handling for assembler-clobbered callee-saved registers is important and easy to regress.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/sys_unix_loong64.s`
- **Purpose:** Loong64 callback bridge.
- **Key config/symbols:** captures F0-F7 + R4-R11, saves R30/LR, constructs `callbackArgs`.
- **Dependencies/integration:** Works with callback dispatcher and generated entry table.
- **Risks/study notes:** Similar fragility to other arch callback stubs; register-save correctness is central.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/sys_unix_ppc64le.s`
- **Purpose:** PPC64LE callback bridge under ELFv2 ABI constraints.
- **Key config/symbols:** custom frame with `stackArgs` pointer in `callbackArgs`, R11 callback index input.
- **Dependencies/integration:** Requires `syscall_sysv_stackargs.go` extended `callbackArgs`.
- **Risks/study notes:** NOSPLIT/frame-budget discussion indicates tight stack constraints; offset mistakes could be subtle.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/sys_unix_riscv64.s`
- **Purpose:** RISCV64 callback bridge.
- **Key config/symbols:** captures X10-X17/F10-F17, stores callback index from X7, invokes `crosscall2`.
- **Dependencies/integration:** Paired with riscv64 callbackasm table and Go `callbackWrap`.
- **Risks/study notes:** Frame placement to keep reg args contiguous with stack args is a key design detail.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/sys_unix_s390x.s`
- **Purpose:** s390x callback bridge.
- **Key config/symbols:** callback index in R0, saves R6-R15, stores separate `stackArgs` pointer.
- **Dependencies/integration:** Uses stackargs-enabled `callbackArgs` shape for Linux s390x.
- **Risks/study notes:** Big-endian and saved-register recovery from caller frame are critical correctness points.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/syscall.go`
- **Purpose:** Public `SyscallN` and 64-bit-ish shared syscall argument struct (non-386/arm).
- **Key config/symbols:** `maxArgs=15`, `syscall15Args`, `Set`, `CDecl` marker type.
- **Dependencies/integration:** Front door for raw pointer-based calls when typed reflection path isn’t used.
- **Risks/study notes:** Documented limitation for mixed int/float signatures; callers must obey unsafe pointer lifetime rules.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/syscall_32bit.go`
- **Purpose:** 32-bit variant of `SyscallN`/arg-struct.
- **Key config/symbols:** `maxArgs=32`, expanded `a1..a32` and `f1..f16`.
- **Dependencies/integration:** Required by 386/arm trampolines which pass most args on stack.
- **Risks/study notes:** API still calls `syscall_syscall15X` signature with 15 explicit params while carrying extra slots via struct internals; worth tracing carefully during debugging.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/syscall_cgo_linux.go`
- **Purpose:** Fallback Linux implementation for unsupported GOARCHs when cgo is enabled.
- **Key config/symbols:** build tag excludes known native arches; delegates to `internal/cgo.Syscall15X`; panics for `NewCallback`.
- **Dependencies/integration:** Keeps package usable on fringe architectures with reduced feature set.
- **Risks/study notes:** Callback unsupported; portability depends on internal/cgo behavior.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/syscall_sysv.go`
- **Purpose:** Main SysV-family syscall/callback orchestration for supported Unix targets.
- **Key config/symbols:** `syscall15XABI0`, `syscall_syscall15X`, `NewCallback`, `compileCallback`, `callbackWrap`, `callbackasmAddr`, `maxCB=2000`.
- **Dependencies/integration:** Central integration point tying assembly trampolines, runtime cgocall, reflection callback dispatch.
- **Risks/study notes:** Most cross-arch subtlety lives here (frame interpretation, big-endian handling, Darwin packed stack, callback table indexing).

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/syscall_sysv_others.go`
- **Purpose:** Default `callbackArgs` struct for platforms without separate stack-args pointer.
- **Key config/symbols:** fields `index`, `args`, `result`; `stackFrame() -> nil`.
- **Dependencies/integration:** Consumed by `callbackWrap` generically.
- **Risks/study notes:** Build tag excludes ppc64le/s390x Linux special cases.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/syscall_sysv_stackargs.go`
- **Purpose:** Extended `callbackArgs` for Linux ppc64le/s390x where stack args are non-contiguous.
- **Key config/symbols:** adds `stackArgs unsafe.Pointer`, `stackFrame()` accessor.
- **Dependencies/integration:** Enables architecture-specific callback assembly to pass separate stack area pointer.
- **Risks/study notes:** Struct layout must exactly match assembly writers/readers.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/syscall_windows.go`
- **Purpose:** Windows syscall/callback implementation using stdlib `syscall`.
- **Key config/symbols:** `syscall.Syscall15`, `NewCallback` vs `NewCallbackCDecl`, `loadSymbol` via `GetProcAddress`.
- **Dependencies/integration:** Windows counterpart to SysV pathways; no Unix dlfcn dependency.
- **Risks/study notes:** Correct `CDecl` positioning remains required; Windows ABI differences are intentionally handled in stdlib delegation.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/zcallback_386.s`
- **Purpose:** Generated callback jump table for 386 Linux (2000 entries).
- **Key config/symbols:** Repeated `MOVL $index, CX; JMP callbackasm1(SB)` blocks.
- **Dependencies/integration:** Address arithmetic in `callbackasmAddr` and `maxCB` in Go must stay synchronized with this generated table.
- **Risks/study notes:** Generated file size is large by design; do not hand-edit. Regenerate when callback capacity/entry format changes.


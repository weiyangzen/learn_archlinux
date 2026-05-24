# Research: sources/security/libcap/libcap/cap_names.header

Source group: `group-026768-67496af9508e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/libcap/libcap/.gitignore`
- Purpose: Ignores generated build artifacts, generated headers/tables, test binaries, pkg-config outputs, and temporary loader/magic objects.
- Important entries: `cap_names.h`, `cap_names.list.h`, `_caps_output.gperf`, `libcap.so*`, `libpsx.so*`, `loader.txt`, `cap_magic.o`, `psx_magic.o`.
- Integration role: Keeps source tree clean despite heavy code generation and dual static/shared builds.
- Risks: If generated file names change and ignore list is not updated, repository noise and accidental commits increase.
- Study notes: Correlate this with `Makefile` generation rules to understand full derived-file lifecycle.

### `sources/security/libcap/libcap/Makefile`
- Purpose: Primary build/install/test orchestration for `libcap` and optional `libpsx`.
- Important symbols/config: `SHARED`, `PTHREADS`, `USE_GPERF`, `LIBTITLE`, `VERSION/MINOR`, `MAGIC=-Wl,-e,__so_start`, `-fPIC`, `_LIBPSX_PTHREAD_LINKAGE`.
- Dependencies: `../Make.Rules`; kernel UAPI header (`include/uapi/linux/capability.h`); tools `gperf`, `objcopy`, `ld`, `ar`, `ranlib`, `sed`, `egrep`.
- Integration role: Generates capability-name tables, builds static/shared libs, creates `.pc` files, installs headers/libs/symlinks, runs basic tests.
- Risks: Complex conditional paths (shared/threaded/gperf) can silently diverge; custom linker/entrypoint behavior is fragile across toolchains/distros.
- Study notes: Trace the generated chain `capability.h -> cap_names.list.h -> _makenames -> cap_names.h` first; then inspect shared-library “executable” path (`empty`/`loader.txt`/`cap_magic.o`).

### `sources/security/libcap/libcap/_makenames.c`
- Purpose: Build-time generator that emits `cap_names.h` from `cap_names.list.h`.
- Important symbols/config: `list[]` include trick, `recalloc()`, output macros `__CAP_BITS`, `__CAP_NAME_SIZE`, `LIBCAP_CAP_NAMES`.
- Dependencies: Generated `cap_names.list.h`; stdlib/string I/O.
- Integration role: Establishes capability index-to-name table and size constants used throughout parsing/formatting.
- Risks: Assumes index list integrity; malformed/duplicate indices could produce sparse or inconsistent tables.
- Study notes: Output format directly feeds `libcap.h` include expectations and `cap_text.c` name lookups.

### `sources/security/libcap/libcap/cap_alloc.c`
- Purpose: Allocation/init/dup/free primitives for core libcap object types (`cap_t`, `cap_iab_t`, `cap_launch_t`, tagged strings).
- Important symbols/config: constructor `_libcap_initialize`, `_cap_max_bits`, `_cap_alloc_s` tag/magic envelope, `CAP_*_MAGIC`, alignment/offset checks.
- Dependencies: `libcap.h`, kernel `capget/capset` behavior, internal lock macros.
- Integration role: Memory/type safety backbone; nearly all public APIs rely on `good_cap_*` and `cap_free`.
- Risks: `cap_free` relies on pointer arithmetic + magic tags; misuse or corruption yields EINVAL or undefined behavior edges.
- Study notes: Understand lock/unlock patterns in `cap_dup`/`cap_iab_dup` and launcher-owned IAB/chroot cleanup semantics.

### `sources/security/libcap/libcap/cap_extint.c`
- Purpose: Serialize/deserialize internal capability sets to portable external binary form.
- Important symbols/config: external magic (`CAP_EXT_MAGIC`), `cap_ext_struct`, `_cap_size_locked`, minimum export width behavior.
- Dependencies: `libcap.h` structures/constants; assumes caller provides valid length for plain `cap_copy_int`.
- Integration role: Enables ABI-stable capability exchange/storage outside process memory representation.
- Risks: `cap_copy_int()` explicitly warns it can crash on garbage input; prefer `cap_copy_int_check()` where length is available.
- Study notes: Endianness handled via byte packing order in loops rather than host-struct copy.

### `sources/security/libcap/libcap/cap_file.c`
- Purpose: Get/set file capabilities through xattrs (`security.capability`) for fd/path APIs.
- Important symbols/config: `_fcaps_load`, `_fcaps_save`, VFS revisions 1/2/3, rootid namespace handling, `FIXUP_32BITS`.
- Dependencies: xattr syscalls, `stat/open` variants, kernel VFS cap structs/macros from `<sys/capability.h>`.
- Integration role: Bridges `cap_t` and on-disk file capability encoding, including namespace owner (`rootid`) support.
- Risks: TOCTOU-sensitive path flows are carefully mitigated with `O_PATH` + `/proc/self/fd`; still subtle and platform-dependent.
- Study notes: Check validation rules for effective/permitted/inheritable consistency and unsupported high bits rejection.

### `sources/security/libcap/libcap/cap_flag.c`
- Purpose: Bit-level capability and IAB manipulation/comparison helpers.
- Important symbols/config: `cap_get_flag/set_flag`, `cap_clear(_flag)`, `cap_compare`, `cap_fill(_flag)`, `cap_iab_*` vector ops.
- Dependencies: `libcap.h` bit macros, lock macros, `cap_dup/cap_iab_dup`.
- Integration role: Core mutation/query layer used by higher-level process/file/text APIs.
- Risks: API returns EINVAL on many invalid combinations; callers must validate ranges/set enums to avoid silent logic errors.
- Study notes: Deadlock avoidance pattern appears repeatedly: duplicate one operand instead of dual-locking live objects.

### `sources/security/libcap/libcap/cap_names.header`
- Purpose: Header/template prelude for gperf-generated name lookup table.
- Important symbols/config: `struct __cap_token_s`, declaration of `__cap_lookup_name`.
- Dependencies: Used with generated `cap_names.list.h` and `gperf` pipeline in `Makefile`.
- Integration role: Enables optional fast symbol lookup path in `cap_text.c` when `INCLUDE_GPERF_OUTPUT` is enabled.
- Risks: Template/lookup signature drift would break compile-time integration with generated source.
- Study notes: Minimal but critical contract between build-time codegen and runtime parser.

### `sources/security/libcap/libcap/cap_proc.c`
- Purpose: Process capability management, capability modes, ambient/bounding/secbits, UID/GID transition helpers, launcher/fork-exec wrapper, IAB process application.
- Important symbols/config: syscall indirection (`syscaller_s`), `_libcap_overrode_syscalls`, `cap_set_mode/get_mode`, `cap_setuid/setgroups`, `cap_launch`.
- Dependencies: `syscall`, `prctl`, `capget/capset`, `fork/execve`, optional libpsx override.
- Integration role: Main runtime control plane for privilege transitions with thread-aware semantics.
- Risks: Security-critical ordering and rollback paths are complex; partial failures may leave changed kernel state despite cleanup attempts.
- Study notes: Focus on `_cap_set_mode`, `_cap_iab_set_proc`, and `_cap_launch` error-communication pipe protocol.

### `sources/security/libcap/libcap/cap_syscalls.c`
- Purpose: Weak default hook for syscall override loading (`psx_load_syscalls`).
- Important symbols/config: weak symbol, sets `_libcap_overrode_syscalls = 0` in default case.
- Dependencies: `libcap.h`; overridden by strong symbol in `libpsx` when linked.
- Integration role: Switches libcap between direct libc wrappers and psx-mediated syscall paths.
- Risks: Link-order/visibility issues could unexpectedly select wrong implementation.
- Study notes: Small file, high integration impact; verify final symbol resolution in produced binaries.

### `sources/security/libcap/libcap/cap_test.c`
- Purpose: Self-test binary covering bit search, flag operations, text buffer assumptions, alloc/free guards, and selected prctl behavior.
- Important symbols/config: tests `test_cap_bits`, `test_cap_flags`, `test_short_bits`, `test_alloc`, `test_prctl`.
- Dependencies: public libcap APIs and internal macro behavior (`_binary_search`, `__CAP_NAME_SIZE` assumptions).
- Integration role: Basic regression smoke test for library internals and API contracts.
- Risks: Limited coverage for many security-sensitive paths; not a comprehensive correctness/security suite.
- Study notes: Useful map of intended edge-case behavior (invalid pointers, NULL compares, cap bound error semantics).

### `sources/security/libcap/libcap/cap_text.c`
- Purpose: Parse/render capability and IAB textual formats; name/index conversions; `/proc`-based IAB retrieval helpers.
- Important symbols/config: `_cap_names`, optional gperf lookup, `cap_from_text`, `cap_to_text`, `cap_iab_{to,from}_text`, `cap_proc_root`, `cap_iab_get_pid`.
- Dependencies: generated `cap_names.h`/lookup output, `libcap.h`, stdio parsing, `/proc/<pid>/status` format.
- Integration role: Human-facing and config-facing representation layer; also process-inspection fallback for IAB where no syscall exists.
- Risks: Parser complexity + mutable global proc root (`_cap_proc_dir`) can create thread-safety and parsing edge-case hazards.
- Study notes: Understand grammar (`all`, `+/-/=`, `eip`, IAB prefixes `! ^ %`) and histogram-based canonicalization strategy.

### `sources/security/libcap/libcap/empty.c`
- Purpose: Minimal executable used to extract runtime loader (`.interp`) via `objcopy`.
- Important symbols/config: trivial `main`.
- Dependencies: Build pipeline only.
- Integration role: Supports generation of `loader.txt` consumed by `cap_magic.o`/`psx_magic.o`.
- Risks: Toolchain/objcopy assumptions around `.interp` section availability.
- Study notes: Not runtime library logic; purely build-time helper.

### `sources/security/libcap/libcap/execable.c`
- Purpose: Implements executable entry behavior for shared `libcap.so` when invoked directly.
- Important symbols/config: `SO_MAIN`, `summary()` comparing `CAP_LAST_CAP` vs `cap_max_bits()`, CLI flags `--help/--usage/--summary`.
- Dependencies: `execable.h`, public libcap APIs (`cap_get_mode`, `cap_to_name`, etc.).
- Integration role: Diagnostic/self-describing shared object mode, aligned with Makefile’s custom entrypoint.
- Risks: Depends on generated/accurate capability tables; output can mislead if build/runtime mismatch is unusual.
- Study notes: Complements comments in Makefile about “libcap keeps up with torvalds tree”.

### `sources/security/libcap/libcap/execable.h`
- Purpose: Macro/header framework that makes shared objects directly executable with custom `__so_start`.
- Important symbols/config: `.interp` injection (`SHARED_LOADER`), `SO_MAIN` macro, `/proc/self/cmdline` argv parsing, optional x86 arg alignment.
- Dependencies: libc stdio/alloc; Linux `/proc`.
- Integration role: Shared by both `execable.c` and `psx_exec.c` to provide standalone library invocation.
- Risks: Non-portable Linux-specific behavior; manual argv reconstruction and custom entry logic are fragile ABI territory.
- Study notes: Critical to understand with linker flags `-e,__so_start` and magic object generation.

### `sources/security/libcap/libcap/libcap.h`
- Purpose: Central internal header: compatibility checks, core structs, lock primitives, magic validation, helper macros, semi-public prototypes.
- Important symbols/config: version gating (`_LIBCAP_CAPABILITY_VERSION`), `struct _cap_struct`, `struct cap_iab_s`, `struct cap_launch_s`, `good_cap_*`, `_binary_search`.
- Dependencies: `<sys/capability.h>` kernel/user ABI details; generated `cap_names.h`.
- Integration role: Defines invariants and contracts across all compilation units.
- Risks: Any mismatch with kernel headers or alignment assumptions can break ABI/behavior severely.
- Study notes: Treat as source of truth for memory layout and synchronization model.

### `sources/security/libcap/libcap/libcap.pc.in`
- Purpose: `pkg-config` template for `libcap`.
- Important symbols/config: `Libs: -lcap`, `Libs.private: @deps@`, include/lib prefix variables.
- Dependencies: Makefile `sed` substitution.
- Integration role: Downstream build integration metadata.
- Risks: Wrong substituted paths/deps propagate integration failures to consumers.
- Study notes: Compare generated `.pc` in install artifacts when diagnosing link issues.

### `sources/security/libcap/libcap/libpsx.pc.in`
- Purpose: `pkg-config` template for `libpsx` with whole-archive/pthread linking guidance.
- Important symbols/config: explicit `-Wl,--whole-archive -lpsx ... -lpthread`.
- Dependencies: Makefile substitution and optional `PTHREADS` build path.
- Integration role: Ensures consumers link psx semantics correctly, preserving syscall override behavior.
- Risks: Aggressive linker flags may be sensitive to toolchain differences or consumer link ordering.
- Study notes: Key for reproducing POSIX-thread-aware security syscall behavior in client binaries.

### `sources/security/libcap/libcap/psx_exec.c`
- Purpose: Executable entry behavior for shared `libpsx.so` when invoked directly.
- Important symbols/config: `SO_MAIN`, prints version/license/info URL.
- Dependencies: `execable.h` and `LIBRARY_VERSION` define at compile time.
- Integration role: Mirror of `execable.c` for psx library identity/testing.
- Risks: Minimal runtime risk; primarily informational path.
- Study notes: Confirms shared-object executable infrastructure is reused across both libraries.


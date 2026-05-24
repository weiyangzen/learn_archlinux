# Research: sources/base-system/zstd/contrib/linux-kernel/btrfs-extract-benchmark.sh

Source group: `group-009564-96261b2d6624`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/zstd/contrib/linux-kernel/.gitignore`
- Purpose: Keep generated kernel import artifacts under `lib/zstd` tracked while ignoring build products.
- Important symbols/configuration: `!lib/zstd`, `!lib/zstd/*` unignore those paths; `*.o`, `*.a` ignore object/static archive outputs.
- Dependencies: Git ignore semantics only.
- Integration role: Supports clean diffs when generating/importing zstd kernel files.
- Risks: Pattern scope is broad for `*.o`/`*.a`; could hide accidental artifacts anywhere under this subtree.
- Study notes: Validate whether generated files outside `lib/zstd` should also be unignored.

## `sources/base-system/zstd/contrib/linux-kernel/Makefile`
- Purpose: Main automation entry for generating Linux-kernel-compatible zstd sources, testing them, and importing into a Linux tree.
- Important symbols/configuration: `libzstd`, `import`, `import-upstream`, `test`, `clean`; heavy `freestanding.py` transform flags (`-D...`, `-U...`, include rewrites, symbol rewrites, `ZSTD_LINUX_KERNEL`, `ZSTD_DISABLE_ASM`).
- Dependencies: `../freestanding_lib/freestanding.py`, upstream `../../lib`, local wrapper/module files, Linux tree path via `LINUX ?= $(HOME)/repos/linux`, test harness under `test`.
- Integration role: Canonical bridge from upstream zstd layout/API to kernel constraints and Kbuild layout (`linux/lib/zstd`, `linux/include/linux`).
- Risks: Transform flags can drift from upstream assumptions; manual file moves/copies are brittle; deleting `huf_decompress_amd64.S` can mask architecture-specific regressions.
- Study notes: Compare generated output and diffs each upgrade; track why each macro override exists and whether upstream changes made it obsolete.

## `sources/base-system/zstd/contrib/linux-kernel/README.md`
- Purpose: Human procedure for upgrading/importing zstd into Linux kernel.
- Important symbols/configuration: Step sequence (`make libzstd`, `make test`, `make import`, cross-arch testing, LKML submission).
- Dependencies: Make targets and Linux kernel repo.
- Integration role: Governance/process doc complementing automation.
- Risks: Procedure relies on maintainer discipline for sanity checks and upstream-backport reconciliation.
- Study notes: Treat as release checklist; ensure CI actually enforces as many steps as possible.

## `sources/base-system/zstd/contrib/linux-kernel/btrfs-benchmark.sh`
- Purpose: Benchmark Btrfs compression/decompression behavior across mount compression modes.
- Important symbols/configuration: `BENCHMARK_DIR="$HOME/silesia/"`, `N=10`, `mount -t btrfs $@ /dev/sda3 /mnt/btrfs`, copy loop, ratio via `df` vs `du`.
- Dependencies: `sudo`, Btrfs tooling, `/dev/sda3`, `/mnt/btrfs`, `silesia` dataset.
- Integration role: Performance/regression measurement support for zstd kernel integration decisions.
- Risks: Hardcoded device/mount paths and root ops are dangerous; old benchmark environment (Ubuntu 14.04 VM) limits modern comparability; no statistical automation.
- Study notes: Parameterize device/mount/dataset and capture repeated-run stats if reused today.

## `sources/base-system/zstd/contrib/linux-kernel/btrfs-extract-benchmark.sh`
- Purpose: Benchmark tarball copy, extract, and read performance on Btrfs under compression settings.
- Important symbols/configuration: `BENCHMARK_FILE="linux-4.11.6.tar"`, ratio measured before/after extraction, remounts to reduce cache influence.
- Dependencies: `sudo`, Btrfs mount/device, tar, benchmark tarball in `$HOME`.
- Integration role: Adds extraction/read workload perspective beyond raw copy compression.
- Risks: Same hardcoded privileged environment risks; benchmark corpus/version is dated; approximation method may include metadata overhead.
- Study notes: Useful for workload realism (archive workflows), but needs modernization for current kernels/hardware.

## `sources/base-system/zstd/contrib/linux-kernel/decompress_sources.h`
- Purpose: Aggregate all decompression `.c` sources into one translation unit for kernel decompressor integration.
- Important symbols/configuration: `#define ZSTD_DISABLE_ASM 1`; direct `#include` of common/decompress source files and `zstd_decompress_module.c`.
- Dependencies: Generated/available source files under `common/` and `decompress/`.
- Integration role: Feeds `lib/decompress_unzstd.c` style inclusion model used in kernel boot/decompression paths.
- Risks: Unity-build style inclusion can hide symbol/link assumptions; forced ASM disable may reduce performance; include order becomes correctness-critical.
- Study notes: Track this when upstream file split/renames happen; verify with boot-time decompressor tests.

## `sources/base-system/zstd/contrib/linux-kernel/linux.mk`
- Purpose: Kbuild fragment declaring zstd kernel objects and their per-module source object lists.
- Important symbols/configuration: `obj-$(CONFIG_ZSTD_COMPRESS|DECOMPRESS|COMMON)` and `zstd_{compress,decompress,common}-y` file lists.
- Dependencies: Kernel Kbuild, corresponding `.c` files generated/copied into `lib/zstd`.
- Integration role: Compiles zstd as 3 logical kernel modules/components with shared common layer.
- Risks: File list drift vs generated tree causes build breaks; module split implies symbol-export dependency ordering expectations.
- Study notes: Validate this file after every upstream source set change.

## `sources/base-system/zstd/contrib/linux-kernel/linux_zstd.h`
- Purpose: Kernel-facing zstd API wrapper exposing curated functionality from upstream zstd for in-kernel users.
- Important symbols/configuration: Type aliases (`zstd_*` to `ZSTD_*`), workspace-bound/init APIs, single-pass/streaming APIs, dictionary APIs, frame inspection, external sequence producer hooks.
- Dependencies: `<linux/types.h>`, `<linux/zstd_errors.h>`, `<linux/zstd_lib.h>`, and exported functions from module sources.
- Integration role: Stable kernel-style contract decoupling callers from direct upstream symbol export/layout.
- Risks: Wrapper API must stay synchronized with implementation exports and upstream semantic changes (e.g., pledged size semantics).
- Study notes: Cross-check each declaration against exported symbol in `zstd_compress_module.c`/`zstd_decompress_module.c`.

## `sources/base-system/zstd/contrib/linux-kernel/mem.h`
- Purpose: Kernel-adapted memory/endian/unaligned access utility layer used by zstd internals.
- Important symbols/configuration: `MEM_STATIC`, typedefs (`U8/U32/U64` etc.), `MEM_read/write*`, LE/BE helpers, swaps via `swab32/swab64`, arch width checks.
- Dependencies: Linux headers (`unaligned.h`, `compiler.h`, `swab.h`, `types.h`) and local `debug.h`.
- Integration role: Replaces libc/platform memory primitives with kernel-safe equivalents.
- Risks: Relies on `__LITTLE_ENDIAN` define and kernel unaligned macros; portability assumptions must match target arch configs.
- Study notes: Key file for correctness on mixed-endian or strict-alignment architectures.

## `sources/base-system/zstd/contrib/linux-kernel/squashfs-benchmark.sh`
- Purpose: Benchmark SquashFS compression/decompression timings and size ratios with selectable compressor options.
- Important symbols/configuration: `mksquashfs` invocation with `$@`, benchmark root image dir and output squashfs path, decompression proxy via `tar -c` from mounted fs.
- Dependencies: `sudo`, `mksquashfs`, squashfs mount support, prepared benchmark directory.
- Integration role: Measures zstd behavior in filesystem image creation/read scenarios.
- Risks: Requires privileged operations; “decompression” metric is indirect; no automated repeat/variance tracking.
- Study notes: Good comparative harness, but should be wrapped with repeatable run metadata collection.

## `sources/base-system/zstd/contrib/linux-kernel/zstd_common_module.c`
- Purpose: Export common zstd/FSE/HUF symbols shared by compressor and decompressor modules.
- Important symbols/configuration: `EXPORT_SYMBOL_GPL` for `FSE_readNCount`, `HUF_readStats*`, `ZSTD_isError`, `ZSTD_getErrorName`, `ZSTD_getErrorCode`; `MODULE_LICENSE("Dual BSD/GPL")`.
- Dependencies: `common/huf.h`, `common/fse.h`, `common/zstd_internal.h`, kernel module APIs.
- Integration role: Shared symbol provider reducing duplication across module split.
- Risks: Symbol export surface and licensing (`GPL` exports) constrain consumers; `#undef ZSTD_isError` indicates macro/function name collision sensitivity.
- Study notes: Understand kernel symbol dependency graph before altering exports.

## `sources/base-system/zstd/contrib/linux-kernel/zstd_compress_module.c`
- Purpose: Implement and export kernel wrapper APIs for zstd compression (single-pass, streaming, dictionaries, advanced sequence producer features).
- Important symbols/configuration: `ZSTD_FORWARD_IF_ERR`, `zstd_cctx_init`, workspace bound helpers, static context init APIs, ext sequence producer registration, `pledged_src_size==0` mapped to `ZSTD_CONTENTSIZE_UNKNOWN`.
- Dependencies: kernel headers, `common/zstd_deps.h`, `common/zstd_internal.h`, `compress/zstd_compress_internal.h`, upstream zstd API symbols.
- Integration role: Core compressor implementation behind `linux_zstd.h` API and Kbuild `CONFIG_ZSTD_COMPRESS`.
- Risks: Semantic translation layer can diverge from upstream API behavior; static-workspace APIs require exact size accounting; many exported entrypoints expand kernel ABI surface.
- Study notes: Focus review on parameter mapping and error propagation correctness.

## `sources/base-system/zstd/contrib/linux-kernel/zstd_decompress_module.c`
- Purpose: Implement and export kernel wrapper APIs for zstd decompression plus shared error helpers.
- Important symbols/configuration: `zstd_is_error`, `zstd_get_error_*`, static and dynamic dctx/ddict lifecycle, stream APIs, frame inspection exports.
- Dependencies: kernel headers, `common/zstd_deps.h`, upstream zstd decompression API.
- Integration role: Decompressor side of `linux_zstd.h`, and provider of common error wrappers used by other parts.
- Risks: `zstd_init_dstream()` ignores `max_window_size` (casts to void), so caller expectations depend on underlying static stream behavior; API/ABI drift risk with upstream.
- Study notes: Confirm whether ignored `max_window_size` is intentional/safe for all kernel users.

## `sources/base-system/zstd/contrib/linux-kernel/zstd_deps.h`
- Purpose: Provide kernel-specific replacements for libc dependencies required by zstd core, with conditional feature blocks.
- Important symbols/configuration: `ZSTD_memcpy/memmove/memset` builtins; optional blocks `ZSTD_DEPS_NEED_MALLOC`, `..._MATH64`, `..._ASSERT`, `..._IO`, `..._STDINT`; malloc stubs intentionally return `NULL`.
- Dependencies: Linux headers (`limits.h`, `stddef.h`, `math64.h`, `kernel.h`, `printk.h`) and compile-time feature macros from zstd sources.
- Integration role: Compatibility shim enabling freestanding/kernel builds without libc.
- Risks: malloc stubs can cause runtime failures if codepaths unexpectedly allocate; conditional macro contract must stay aligned with upstream zstd `NEED_*` expectations.
- Study notes: Critical when enabling new upstream features that may introduce new dependency hooks.


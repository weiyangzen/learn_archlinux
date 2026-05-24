# Research: sources/base-system/exfatprogs/exfat2img/exfat2img.c

Source group: `group-002020-a966485510f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/exfatprogs/exfat2img/Android.bp](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/exfat2img/Android.bp)
- Purpose: Android Soong build rule for the `exfat2img` executable.
- Important symbols/configuration: `cc_binary { name: "exfat2img" }`, single source `exfat2img.c`, shared defaults via `exfatprogs-defaults`, static link to `libexfat`.
- Dependencies: Soong (`cc_binary`), module defaults defined elsewhere, `libexfat` static library.
- Integration role: Makes this utility available in Android builds from the same source used by non-Android build systems.
- Risks: Behavior/flags inherited from `exfatprogs-defaults` are implicit; if defaults diverge from Autotools flags, runtime behavior may differ across platforms.
- Study notes: Compare final compiler/linker flags emitted by Soong vs `Makefile.am` to catch portability drift.

### [sources/base-system/exfatprogs/exfat2img/Makefile.am](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/exfat2img/Makefile.am)
- Purpose: Autotools build definition for installing `exfat2img` as an sbin program.
- Important symbols/configuration: `AM_CFLAGS` (`-Wall -Wextra`, generated `config.h`, include path, `-fno-common`), `exfat2img_LDADD` uses static archive `lib/libexfat.a`, `sbin_PROGRAMS = exfat2img`, `exfat2img_SOURCES = exfat2img.c`.
- Dependencies: Autoconf/Automake toolchain, generated `config.h`, top-level `libexfat.a`.
- Integration role: Linux/Unix packaging path for the same utility; explicit static linkage keeps tool self-contained against project lib changes.
- Risks: Hardcoded static archive path couples build layout; `-fno-common` can expose duplicate symbol issues when upstream code changes.
- Study notes: Validate whether downstream distros prefer shared lib linking and whether this rule is intentionally static for recovery tooling.

### [sources/base-system/exfatprogs/exfat2img/exfat2img.c](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/exfat2img/exfat2img.c)
- Purpose: CLI utility to dump selected exFAT filesystem content to an image output, with a special streamed format for stdout and restore path from stdin back to a block device.
- Important symbols/configuration:
  - Stream header: `struct exfat2img_hdr`, `EI_MAGIC`.
  - Cluster commands: `EI_CC_COPY_1/2`, `EI_CC_SKIP_1/2` (copy/skip runs).
  - Core state: `struct exfat2img`, `struct exfat_stat`.
  - Key flows: `create_exfat2img`, `dump_root`, `dump_filesystem`, `dump_to_stdout`, `restore_from_stdin`, `main`.
  - CLI contract: `exfat2img <device> [image-file]` or `-o`; `in_path == "-"` triggers restore mode.
- Dependencies:
  - Internal exfat libs/headers: `libexfat.h`, `exfat_ondisk.h`, `exfat_fs.h`, `exfat_dir.h`.
  - POSIX I/O/syscalls: `open/read/write/pwrite/lseek/fsync/close`.
  - Directory iteration and inode handling from libexfat (`exfat_de_iter_*`, bitmap helpers, cluster conversions).
- Integration role:
  - Produces two output styles:
    - Regular file mode: writes at filesystem offsets (boot/FAT areas + dumped directory/metadata regions).
    - Stdout mode: writes custom header + run-length-like cluster command stream for sparse transfer.
  - Restore mode consumes that stream and writes to target block device.
- Risks:
  - `read_stream` checks `errno != -EAGAIN/-EINTR`; errno values are positive, so retry logic is likely wrong under interrupted/nonblocking reads.
  - `free_exfat2img` closes FDs only when field is nonzero; fd `0` is treated as “not open,” which can leak or skip close in edge cases.
  - Non-stdout path explicitly `close(ei.out_fd)` then cleanup may close again (double-close risk).
  - Restore parser trusts `cc_clu_count` from input with minimal sanity checks; malformed streams could cause offset/cluster arithmetic issues.
  - Tool focuses on metadata/directories plus selected structures, not an obvious full-file-data backup in normal file mode; misuse risk if treated as complete image backup.
- Study notes:
  - Verify intended backup completeness against project docs/tests (especially regular file mode semantics).
  - Check whether any companion tooling consumes the stdout header/CC format besides `restore_from_stdin`.
  - Add/inspect fuzz or negative tests around malformed CC streams and interrupted reads.


# Research: sources/base-system/util-linux/libfdisk/samples/mkpart-fullspec.c

Source group: `group-009251-46384555ca9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/libfdisk/samples/Makemodule.am`

- **Purpose**
  - Registers two libfdisk sample binaries as Automake `check_PROGRAMS`: `sample-fdisk-mkpart` and `sample-fdisk-mkpart-fullspec`.
  - Centralizes shared compile/link flags for sample programs.

- **Important symbols/config**
  - `check_PROGRAMS += ...`: builds samples in test/check context (not necessarily installed tools).
  - `sample_fdisk_cflags = $(AM_CFLAGS) -I$(ul_libfdisk_incdir)`: ensures libfdisk headers resolve.
  - `sample_fdisk_ldadd = $(LDADD) libfdisk.la`: links libfdisk plus project default libs.
  - Per-target `*_SOURCES`, `*_LDADD`, `*_CFLAGS` wire each sample C file and add `libcommon.la`.

- **Dependencies**
  - Build-time: Automake variables/macros from util-linux build system.
  - Link-time: `libfdisk.la`, `libcommon.la`.

- **Integration role**
  - Exposes runnable examples that double as lightweight integration checks for libfdisk APIs during `make check`.

- **Risks**
  - If `ul_libfdisk_incdir` or library targets are renamed/moved, sample builds silently break in CI/test stages.
  - Samples tied to internal `libcommon.la` may be less portable outside util-linux tree.

- **Study notes**
  - Good entry point to see which sample programs are considered canonical by maintainers.
  - `check_PROGRAMS` implies these are validated artifacts, useful for API behavior baselines.

---

## `sources/base-system/util-linux/libfdisk/samples/mkpart-fullspec.c`

- **Purpose**
  - Non-interactive sample that creates a disk label and partitions from explicit triplets: `<partno,start,size>` (or `-,start,size` for default partition number).

- **Important symbols/config**
  - `ask_callback(...)`: handles libfdisk Ask-API messages (`INFO`, `WARNX`, `WARN`) for logging only.
  - CLI options:
  - `--label/-x` (default `dos`)
  - `--device/-d` (required)
  - `--help/-h`
  - Core flow:
  - `fdisk_new_context`, `fdisk_assign_device`, `fdisk_create_disklabel`
  - `fdisk_disable_dialogs(cxt, 1)` to enforce non-interactive behavior
  - Per argument: parse with `sscanf`, populate `fdisk_partition`, then `fdisk_add_partition`
  - Final commit via `fdisk_write_disklabel`
  - MBR-special logic:
  - If adding partition 4 (or inferred 4th) and more args remain, sets type `05` (extended) via `fdisk_label_parse_parttype`.

- **Dependencies**
  - util-linux internal helpers: `c.h`, `nls.h`, `strutils.h`, `xalloc.h`.
  - libfdisk public API (`libfdisk.h`).
  - POSIX/glibc APIs (`getopt_long`, `setlocale`, stdio/errno handling).

- **Integration role**
  - Demonstrates “full specification” partition creation path for consumers who must control exact sector start/size and partition numbering.

- **Risks**
  - Destructive by design: always creates new disklabel then writes it.
  - Minimal input validation beyond parse success; no explicit alignment/range sanity checks in sample.
  - Error mapping uses `errno = -rc` before `errx`, which may not reflect all libfdisk error semantics uniformly.
  - MBR type `05` assumption may not fit all DOS/extended conventions.

- **Study notes**
  - Shows 1-based user part numbers translated to libfdisk 0-based (`set_partno(partno - 1)`).
  - Good reference for forcing non-interactive partitioning with explicit geometry.
  - Compare with `mkpart.c` for default-driven behavior and size parsing abstractions.

---

## `sources/base-system/util-linux/libfdisk/samples/mkpart.c`

- **Purpose**
  - Non-interactive sample that creates partitions primarily from size tokens (`<size> ...`), with optional default “rest of space” token `-`.

- **Important symbols/config**
  - `ask_callback(...)`: same Ask-API logging pattern as fullspec sample.
  - CLI options:
  - `--label/-x` (default `dos`)
  - `--device/-d` (required)
  - `--nopartno/-p` (avoid explicit partno assignment)
  - `--grain/-g` (custom alignment grain via `fdisk_save_user_grain`)
  - `--help/-h`
  - Core flow:
  - Initialize context/partition, assign device, create label, get `sectorsize`
  - For each size arg:
  - default start/end/partno set to “follow default”
  - numeric size parsed by `strtosize_or_err`, converted bytes→sectors (`size / sectorsize`)
  - `-` means let end follow default (fill remaining space)
  - MBR-special behavior:
  - unless `--nopartno`, sets explicit part number (`n`) to avoid primary/logical prompt
  - for 4th partition slot (`n == 3`) with more partitions pending, sets type `05` extended
  - Add partition and finally `fdisk_write_disklabel`.

- **Dependencies**
  - Same internal util-linux helper headers and libfdisk APIs as above.
  - Relies on `strtosize_or_err` for human-readable size parsing (e.g., `2M`).

- **Integration role**
  - Practical sample for scripted partition layout generation with simpler inputs than fullspec; highlights alignment and DOS-specific branch handling.

- **Risks**
  - Destructive (new label + write).
  - Integer truncation risk if `size` is not sector-aligned (`size / sectorsize` truncates remainder).
  - `--nopartno` on DOS may reintroduce libfdisk decision points; behavior can vary with defaults.
  - Assumes `isdigit(*str)` for size-token detection; unconventional prefixes may be rejected unexpectedly.

- **Study notes**
  - Useful pattern for “size-first” APIs: set defaults, override only intended fields.
  - `grain` hook is key for understanding user alignment control in libfdisk workflows.
  - Contrasts with fullspec sample: here geometry is partly delegated to libfdisk defaults.


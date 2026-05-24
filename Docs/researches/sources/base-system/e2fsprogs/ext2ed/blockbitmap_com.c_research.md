# Research: sources/base-system/e2fsprogs/ext2ed/blockbitmap_com.c

Source group: `group-001513-cbb4276c392b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/ext2ed/COPYRIGHT`
- **Purpose**: Declares `ext2ed` under **GNU GPL v2** and includes full license text.
- **Important items**: Explicit project notice by Gadi Oxman (Aug 1995); GPL redistribution/modification obligations; no-warranty clauses.
- **Dependencies/Integration**: Legal metadata consumed by packaging/distribution processes, not runtime code.
- **Risks**: Any downstream redistribution that omits source-offer/license terms can violate GPL.
- **Study notes**: Treat as authoritative licensing baseline for this subcomponent.

### `sources/base-system/e2fsprogs/ext2ed/Makefile.in`
- **Purpose**: Build/install rules for `ext2ed`, manpage, config, and docs.
- **Important symbols/config**: `PROGS=ext2ed`, `LIBS=-lncurses $(LIBEXT2FS)`, source/object lists, `DOCS`, install paths (`$(sbindir)`, `$(root_sysconfdir)`, `$(datadir)`), substitution targets for `ext2ed.8`/`ext2ed.conf`.
- **Dependencies**: e2fsprogs build macros (`@MCONFIG@`), ncurses, libext2fs, sgmltools for docs.
- **Integration role**: Hooks `ext2ed` into e2fsprogs-style configure/build/install workflow.
- **Risks**: Toolchain drift (sgmltools), legacy assumptions, manual dependency maintenance.
- **Study notes**: Check top-level make recursion: README says this dir is not built by default.

### `sources/base-system/e2fsprogs/ext2ed/README`
- **Purpose**: Maintainer context, limitations, operational warnings.
- **Important points**: Not default-built; major constraints: **>2GB unsupported**, **little-endian assumptions**; intended mainly for controlled ext2 corruption/testing.
- **Dependencies/config**: Mentions ncurses/readline behavior, config file at `/var/lib/ext2ed/ext2ed.conf` (historical path), mounted FS caution.
- **Integration role**: Defines support stance and expected usage boundaries.
- **Risks**: Users may treat tool as general-purpose editor despite explicit “not recommended”.
- **Study notes**: Historical layering (1995 original + 2001 updates + e2fsprogs integration note).

### `sources/base-system/e2fsprogs/ext2ed/blockbitmap_com.c`
- **Purpose**: Type-specific commands for ext2 block bitmap navigation/display/edit.
- **Important symbols**: `block_bitmap_info.entry_num/group_num`; commands `entry/next/prev/allocate/deallocate/show`; helpers `allocate_block`, `deallocate_block`.
- **Dependencies**: Global state in `ext2ed.h`, ncurses windows, `dispatch`, `file_system_info.super_block.s_blocks_per_group`, shared `type_data.u.buffer`.
- **Integration role**: Accessed via group descriptor command `blockbitmap`; mutates in-memory bitmap for later `writedata`.
- **Risks**: Weak input validation (`atol`, negative-to-unsigned behavior via command chaining), no journaling semantics, direct bit flips can corrupt FS.
- **Study notes**: Bit operations are LSB-first per byte; status line computes global block with group offset + `s_first_data_block`.

### `sources/base-system/e2fsprogs/ext2ed/dir_com.c`
- **Purpose**: Directory-mode traversal, listing, entry editing, inode following, relative `cd`.
- **Important symbols**: `init_dir_info`, `search_dir_entries` callback engine, actions (`action_name`, `action_entry_num`, `action_show`), `file_info/first_file_info`, global `name_search`.
- **Dependencies**: `file_block_to_global_block`, inode conversion helpers, ncurses, dispatcher-based command composition (`remember`, `followinode`, `dir`, etc.).
- **Integration role**: Extends inode mode (`dir` command) with directory-entry-aware operations while preserving parent inode in `type_data`.
- **Risks**: Complex path recursion/symlink flow; only fast symlinks (`i_size <= 60`) supported; editable `rec_len/name_len/name` can easily produce invalid dir layout.
- **Study notes**: Core abstraction is callback scan over variable-length dir entries; this pattern drives count/search/show.

### `sources/base-system/e2fsprogs/ext2ed/disk.c`
- **Purpose**: Centralized raw I/O guard layer (`low_read`, `low_write`) plus change logging.
- **Important symbols/config**: `write_access`, `AllowChanges`, `LogChanges`, `LogFile`, `device_handle`, `device_offset`.
- **Dependencies**: stdio seek/read/write, ncurses error output, global filesystem size checks, `type_data`.
- **Integration role**: All file/block/object reads and writes funnel here; enforces write-mode gating and optional audit trail.
- **Risks**: Uses `fseek`/`long` path, reinforcing 2GB/4GB-era limits; checks for `fread/fwrite == -1` are non-idiomatic; log allocation path has minor robustness issues.
- **Study notes**: `load_type_data` also updates dynamic type length for `ext2_dir_entry` from `rec_len`.

### `sources/base-system/e2fsprogs/ext2ed/ext2.descriptors`
- **Purpose**: Descriptor schema source parsed at runtime into editable/viewable object definitions.
- **Important symbols**: Struct definitions for ext2 core metadata (`ext2_super_block`, `ext2_inode`, `ext2_group_desc`), placeholder types `file`, `dir`, `block_bitmap`, `inode_bitmap`, dx node structs.
- **Dependencies**: Consumed by `set_struct_descriptors` parser in `init.c`; parser is simple and struct-keyword driven.
- **Integration role**: Drives generic `show/set` field mapping and type command registration.
- **Risks**: Parser fragility against complex C syntax; duplicated/repeated fields in long dx structs may be intentional padding but are error-prone.
- **Study notes**: This file is both data model and partial compatibility shim, not compiled C.

### `sources/base-system/e2fsprogs/ext2ed/ext2_com.c`
- **Purpose**: ext2-wide navigation commands (`super`, `group`, absolute `cd`).
- **Important symbols**: `type_ext2___super`, `type_ext2___group`, `type_ext2___cd`.
- **Dependencies**: `file_system_info` offsets, `dispatch`, parser helpers.
- **Integration role**: High-level entry points that compose lower-level commands for fast movement through FS structures.
- **Risks**: Command chaining depends on correct current state and descriptor registration.
- **Study notes**: Global `cd` is intentionally absolute-path-only and delegates most work to type-specific commands.

### `sources/base-system/e2fsprogs/ext2ed/ext2ed.8.in`
- **Purpose**: Manpage template with configure-time substitutions.
- **Important config**: `@E2FSPROGS_*@`, `@root_sysconfdir@`, `@datadir@`; warns not to use on mounted FS; documents 2GB bug.
- **Dependencies**: Generated by `SUBSTITUTE_UPTIME` in make.
- **Integration role**: User-facing operational and file-location documentation.
- **Risks**: Path examples (`/usr/bin/ext2ed`) may diverge from actual install target (`sbindir` in Makefile).
- **Study notes**: Reflects historical docs packaging (PS files).

### `sources/base-system/e2fsprogs/ext2ed/ext2ed.conf.in`
- **Purpose**: Runtime configuration template.
- **Important options**: `Ext2Descriptors`, `AlternateDescriptors`, `LogFile`, `LogChanges`, `AllowChanges`, `AllowMountedRead`, `ForceExt2`, `Default*`, `ForceDefault`.
- **Dependencies**: Parsed by `process_configuration_file` in `init.c`.
- **Integration role**: Governs safety posture and fallback geometry when superblock is corrupt/unreadable.
- **Risks**: Unsafe combinations (`AllowChanges on` + operator error) can irreversibly modify disks.
- **Study notes**: Defaults are conservative on detection override (`ForceExt2 off`, `ForceDefault off`).

### `sources/base-system/e2fsprogs/ext2ed/ext2ed.h`
- **Purpose**: Shared types, globals, constants, and cross-module prototypes.
- **Important symbols**: Command/descriptor structs, `struct_type_data`, `file_system_info`, `file_info`, remember stack, window globals, command callback type `PF`, mode/status constants (`ABORT/CONTINUE/FOUND`).
- **Dependencies**: `ext2fs/ext2_fs.h`, `ncurses`, `sys/stat.h`.
- **Integration role**: Contract surface binding all modules (UI, parser, ext2 operations, disk I/O).
- **Risks**: Heavy global mutable state; compile-time `DEBUG` enabled; duplicated `HEX/TEXT` defines.
- **Study notes**: Understanding this header is prerequisite for tracing command dispatch and state transitions.

### `sources/base-system/e2fsprogs/ext2ed/file_com.c`
- **Purpose**: File-mode block navigation/view/edit/write for regular file inodes.
- **Important symbols**: `init_file_info`, `type_file___*` commands, `file_show_hex/text`, block mapping chain (`file_block_to_global_block`, `return_indirect/dindirect/tindirect`).
- **Dependencies**: inode in `type_data`, `low_read/low_write`, ext2 block indirection constants.
- **Integration role**: Invoked from inode mode (`file` command) to inspect payload blocks.
- **Risks**: Minimal guardrails on content edits; reliance on legacy integer widths; no sparse/extent-era semantics.
- **Study notes**: Navigation distinguishes intra-block byte offset vs file block index cleanly.

### `sources/base-system/e2fsprogs/ext2ed/general_com.c`
- **Purpose**: Core command implementations always available (help, set, setdevice, setoffset, show, remember/recall, write mode toggles, etc.).
- **Important symbols/config**: `set_*` typed field writers, `hex_set`, command tables (`general_commands`, `ext2_commands`), mount checks.
- **Dependencies**: descriptor metadata from `init.c`, disk I/O layer, ncurses UI, global config flags.
- **Integration role**: Command backbone and default behavior; extensible via type overrides.
- **Risks**: `recall` prints `current_type->name` without null check in message path; heavy dispatch recursion can hide state transitions.
- **Study notes**: Generic `set/show` behavior is descriptor-driven, enabling non-hardcoded structure editing.

### `sources/base-system/e2fsprogs/ext2ed/group_com.c`
- **Purpose**: Group descriptor navigation and related jumps (inode table, bitmaps, backup copies).
- **Important symbols**: `group_info.copy_num/group_num`; commands `entry/next/prev/gocopy/show/inode/blockbitmap/inodebitmap/setactivecopy`.
- **Dependencies**: superblock geometry, `type_data.u.t_ext2_group_desc`, dispatcher.
- **Integration role**: Central hub between superblock and per-group metadata areas.
- **Risks**: Copy-offset arithmetic assumes classic layout; writing active copy can propagate bad metadata.
- **Study notes**: `setactivecopy` copies current descriptor into main copy via state swap and redisplay.

### `sources/base-system/e2fsprogs/ext2ed/init.c`
- **Purpose**: Startup/shutdown, config parse, descriptor parse, command registration, FS detection, signal wiring.
- **Important symbols/config**: `init`, `prepare_to_close`, `process_configuration_file`, `set_file_system_info`, `fill_type_commands`, `type_table`.
- **Dependencies**: config template semantics, ncurses/readline init, ext2fs helpers (`ext2fs_blocks_count`, `ext2fs_div64_ceil`).
- **Integration role**: Bootstraps all runtime state and feature availability.
- **Risks**: Descriptor parser is simplistic; exits on unknown field type; hard stop for FS size > 2GB.
- **Study notes**: This file defines the dynamic type-command binding model used across the app.

### `sources/base-system/e2fsprogs/ext2ed/inode_com.c`
- **Purpose**: Inode-mode navigation/show plus transitions to file/dir/group contexts.
- **Important symbols**: `type_ext2_inode___show/next/prev/entry/group/file/dir`; conversion helpers `inode_offset_to_group_num`, `inode_offset_to_inode_num`, `inode_num_to_inode_offset`.
- **Dependencies**: group descriptor reads, inode layout constants, time formatting, mode macros (`S_IS*`).
- **Integration role**: Primary metadata inspection node between group descriptors and content views.
- **Risks**: Group lookup scans descriptors linearly; integer assumptions and bounds logic are legacy-era.
- **Study notes**: `show` enriches raw fields with decoded permissions, flags, timestamps, and special inode labeling.

### `sources/base-system/e2fsprogs/ext2ed/inodebitmap_com.c`
- **Purpose**: Inode bitmap equivalent of block bitmap operations.
- **Important symbols**: `inode_bitmap_info`, commands `entry/next/prev/allocate/deallocate/show`, helpers `allocate_inode/deallocate_inode`.
- **Dependencies**: shared bitmap buffer in `type_data`, superblock `s_inodes_per_group`, ncurses.
- **Integration role**: Reached from group descriptor `inodebitmap`; supports allocation-bit manipulation.
- **Risks**: Same direct-bit-twiddling corruption risk; range parsing via `atol` has weak error handling.
- **Study notes**: Logic mirrors `blockbitmap_com.c`; useful for comparative auditing.

### `sources/base-system/e2fsprogs/ext2ed/main.c`
- **Purpose**: Program entrypoint, CLI arg handling (`-w`), command loop/parser, dispatch engine, tokenization, completion, debug internal error hook.
- **Important symbols**: global runtime state definitions; `dispatch`; `parse_word`; readline/non-readline parser variants.
- **Dependencies**: init/cleanup APIs, ncurses input, optional readline/history, signal-driven redraw.
- **Integration role**: Control plane tying UI input to command callback tables with override precedence (type > ext2 > general).
- **Risks**: `parse_word` lexical rules are narrow (`' '`..`'z'`), can mis-handle unusual bytes; global state coupling is high.
- **Study notes**: Dispatch precedence is key to understanding command overriding behavior across modes.

### `sources/base-system/e2fsprogs/ext2ed/super_com.c`
- **Purpose**: Superblock display plus backup-copy navigation and activation.
- **Important symbols**: `type_ext2_super_block___show/gocopy/setactivecopy`, `super_info.copy_num`.
- **Dependencies**: `ext2fs_*_count` helpers, superblock fields, time formatting, dispatcher.
- **Integration role**: Superblock-focused diagnostics and repair-oriented copy promotion.
- **Risks**: Copy math uses block-group spacing assumptions; promoting corrupt copy to main can worsen state.
- **Study notes**: `show` adds semantic decoding (percentages, block size text, state/errors, creator OS) on top of generic field dump.

### `sources/base-system/e2fsprogs/ext2ed/win.c`
- **Purpose**: ncurses window/pad lifecycle, rendering refresh, pagination, resize handling.
- **Important symbols**: `show_pad_info`, windows (`title_win`, `show_win`, `command_win`, `show_pad`), `redraw_all`, terminal attribute preservation.
- **Dependencies**: ncurses APIs, termios, ioctl `TIOCGWINSZ`, version metadata.
- **Integration role**: Presentation layer consumed by all command modules for output.
- **Risks**: Tight coupling to terminal behavior; manual cursor/page math can desync under edge resizes.
- **Study notes**: Uses large pad (`SHOW_PAD_LINES`) to emulate near-infinite scroll; resizing path explicitly repositions windows.


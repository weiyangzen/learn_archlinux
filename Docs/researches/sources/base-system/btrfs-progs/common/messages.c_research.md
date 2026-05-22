# Research: sources/base-system/btrfs-progs/common/messages.c

- Purpose: Runtime message emission backend with verbosity filtering, common error string helpers, and `%pV` compatibility handling.
- Important symbols/config: `pr_verbose`, `pr_stderr`, `error_msg`, `__btrfs_printf`, `btrfs_no_printk`, verbosity gate `should_print` based on global `bconf.verbose`.
- Dependencies: `messages.h` macros/types and global config from command layer.
- Integration role: Common logging path used broadly by btrfs-progs for user-visible status/errors.
- Risks: Message level choices affect script/user expectations; wrong level can hide needed diagnostics or produce noisy output.
- Study notes: Contains fallback path when libc lacks custom printf modifier registration (`PV_WORKAROUND`).

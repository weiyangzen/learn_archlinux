# Research: sources/base-system/util-linux/bash-completion/copyfilerange

Source group: `group-009232-2ac4c5742d07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/bash-completion/Makemodule.am`
- **Purpose/Integration:** Automake fragment that conditionally installs bash completion scripts for util-linux tools based on `BUILD_*` feature flags.
- **Symbols/Deps:** Uses `dist_bashcompletion_DATA`, `INSTALL_DATA_HOOKS`, and install hooks for aliases (`lastb`, `runuser`); depends on configure-generated `BUILD_*` vars.
- **Risks/Study:** Large manual list can drift from built binaries; hook logic creates symlink/copy behavior differences worth testing in split-package builds.

### `sources/base-system/util-linux/bash-completion/addpart`
- **Purpose/Integration:** Completion for `addpart`, guiding device, partition index, start, and length positions.
- **Symbols/Deps:** `_addpart_module`, positional `COMP_CWORD` logic, `lsblk -pnro name`.
- **Risks/Study:** Partition-number completion is explicitly TODO (`FIXME`), so UX is partially stubbed.

### `sources/base-system/util-linux/bash-completion/bits`
- **Purpose/Integration:** Option-only completion for `bits`.
- **Symbols/Deps:** `_bits_module`; static option list (`--width`, `--mask`, etc.); no runtime probes.
- **Risks/Study:** No value completions for option arguments, so guidance is minimal beyond flag names.

### `sources/base-system/util-linux/bash-completion/blkdiscard`
- **Purpose/Integration:** Completes `blkdiscard` options and block-device target.
- **Symbols/Deps:** Numeric placeholder completion for `--offset/--length/--step`; device list from `lsblk`.
- **Risks/Study:** Uses generic placeholders (`num`) rather than validated units/ranges.

### `sources/base-system/util-linux/bash-completion/blkid`
- **Purpose/Integration:** Rich completion for `blkid` including output mode, tags, tokens, labels/UUIDs, and devices.
- **Symbols/Deps:** Multi-value completion (`nospace`) for `--usages`/`--match-types`; probes `/proc/filesystems`, kernel modules, `/dev/disk/by-*`.
- **Risks/Study:** Runtime filesystem/module probing may be slow or incomplete in containers/chroots.

### `sources/base-system/util-linux/bash-completion/blkpr`
- **Purpose/Integration:** Completes persistent-reservation operations for `blkpr`.
- **Symbols/Deps:** Enumerates `--command`, `--type`, `--flag`; block devices from `lsblk`.
- **Risks/Study:** Numeric fields are placeholders (`num`), not constrained formats (e.g., key width).

### `sources/base-system/util-linux/bash-completion/blkzone`
- **Purpose/Integration:** Subcommand-aware completion for zoned block commands (`report`, `reset`).
- **Symbols/Deps:** Branches by previous token/subcommand; device fallback via `lsblk`.
- **Risks/Study:** Only `report/reset` are modeled; if CLI grows, completion can lag.

### `sources/base-system/util-linux/bash-completion/blockdev`
- **Purpose/Integration:** Completion for `blockdev` command/flags plus inline device suggestions.
- **Symbols/Deps:** Builds `DEVS` from `lsblk`; static `OPTS`; value hints for `--setbsz`, `--setra`, `--setfra`.
- **Risks/Study:** Device list merged with options may produce noisy candidate ordering.

### `sources/base-system/util-linux/bash-completion/cal`
- **Purpose/Integration:** Flag completion for `cal`.
- **Symbols/Deps:** Static long-option set including color modes.
- **Risks/Study:** No positional/date argument completion.

### `sources/base-system/util-linux/bash-completion/cfdisk`
- **Purpose/Integration:** Completes `cfdisk` options and device targets.
- **Symbols/Deps:** Color-mode completion; device completion via `lsblk`.
- **Risks/Study:** Contains likely typo in help guard (`'h'` vs `'-h'`).

### `sources/base-system/util-linux/bash-completion/chcpu`
- **Purpose/Integration:** Completes CPU hotplug/configuration operations.
- **Symbols/Deps:** Reads `/sys/devices/system/cpu/{online,offline}`; expands CPU ranges via `sed` + `eval`.
- **Risks/Study:** `eval` on transformed sysfs text is fragile; range parsing should be reviewed for safety.

### `sources/base-system/util-linux/bash-completion/chfn`
- **Purpose/Integration:** Completes `chfn` flags and user names.
- **Symbols/Deps:** Static options; usernames from `compgen -u`.
- **Risks/Study:** Short-option handling (`-u`, `-v`) may reflect command-specific semantics; verify against current manpage.

### `sources/base-system/util-linux/bash-completion/chmem`
- **Purpose/Integration:** Completes memory hotplug options and size/range arguments.
- **Symbols/Deps:** Static flags plus fallback tokens (`size range blockrange`).
- **Risks/Study:** Generic value tokens may not match strict accepted syntax.

### `sources/base-system/util-linux/bash-completion/choom`
- **Purpose/Integration:** Completion for OOM score adjust utility.
- **Symbols/Deps:** Adjust range `{-1000..1000}`; PIDs from `/proc`.
- **Risks/Study:** Brace expansion in `compgen -W` may depend on shell behavior; verify actual expansion outcome.

### `sources/base-system/util-linux/bash-completion/chrt`
- **Purpose/Integration:** Completes scheduler/policy flags, pid mode, and command fallback.
- **Symbols/Deps:** Detects `--pid` anywhere in argv; uses `/proc` PIDs, otherwise `compgen -c`.
- **Risks/Study:** Ambiguous positional semantics (`-p` mode vs command mode) can still mis-suggest.

### `sources/base-system/util-linux/bash-completion/chsh`
- **Purpose/Integration:** Completion for `chsh` options, shells, and usernames.
- **Symbols/Deps:** Uses `$1 -l` to query shells (invoked command path); `compgen -u`.
- **Risks/Study:** Reliance on `$1` assumes completer is bound to actual binary invocation name.

### `sources/base-system/util-linux/bash-completion/col`
- **Purpose/Integration:** Option completion for `col`.
- **Symbols/Deps:** Static option list; numeric placeholder for `--lines`.
- **Risks/Study:** No file/stdin argument assistance.

### `sources/base-system/util-linux/bash-completion/colcrt`
- **Purpose/Integration:** Completes `colcrt` options and file inputs.
- **Symbols/Deps:** Static flags + filename completion (`compopt -o filenames`).
- **Risks/Study:** Straightforward; low maintenance risk.

### `sources/base-system/util-linux/bash-completion/colrm`
- **Purpose/Integration:** Completes minimal `colrm` args (`startcol`, `endcol`) and options.
- **Symbols/Deps:** Positional `COMP_CWORD` branching.
- **Risks/Study:** Placeholder words are descriptive only; not numeric validation.

### `sources/base-system/util-linux/bash-completion/column`
- **Purpose/Integration:** Extensive completion for `column` table/tree and formatting options.
- **Symbols/Deps:** Many option-arg branches; file completion fallback.
- **Risks/Study:** Duplicate branch pattern (`-O` appears twice) suggests minor maintenance inconsistency.

### `sources/base-system/util-linux/bash-completion/copyfilerange`
- **Purpose/Integration:** Completes options and directory paths for `copyfilerange`.
- **Symbols/Deps:** Static flags; uses `compgen -d`.
- **Risks/Study:** Directory-only completion may be too restrictive if regular files are valid operands.

### `sources/base-system/util-linux/bash-completion/coresched`
- **Purpose/Integration:** Subcommand-driven completion for `coresched` (`get/new/copy`).
- **Symbols/Deps:** Uses positional completion style (`$1/$2/$3`), PID sorting from `/proc`, `compopt -o nosort`.
- **Risks/Study:** Nonstandard use of completion parameters can be brittle versus typical `COMP_WORDS` handling.

### `sources/base-system/util-linux/bash-completion/ctrlaltdel`
- **Purpose/Integration:** Completes mode argument (`hard`/`soft`) for `ctrlaltdel`.
- **Symbols/Deps:** Positional check `COMP_CWORD -eq 1`.
- **Risks/Study:** Minimal implementation; low complexity.

### `sources/base-system/util-linux/bash-completion/delpart`
- **Purpose/Integration:** Completion for deleting partition entries (device + partition number).
- **Symbols/Deps:** Device list from `lsblk`; partition numbers from `/sys/block/<dev>/*/partition`.
- **Risks/Study:** Sysfs path assumptions may fail for mapper/md device naming layouts.

### `sources/base-system/util-linux/bash-completion/dmesg`
- **Purpose/Integration:** Completes `dmesg` filters, files, facility/level/time formats.
- **Symbols/Deps:** Static option matrix with targeted value sets; filename completion for log-file options.
- **Risks/Study:** Option set is large and version-sensitive; may drift as upstream adds/removes flags.

### `sources/base-system/util-linux/bash-completion/eject`
- **Purpose/Integration:** Completes `eject` modes/options and removable device targets.
- **Symbols/Deps:** Speed values from `eject --listspeed`; removable detection via `/sys/class/block/*/removable`.
- **Risks/Study:** Manual path splitting with `IFS='/'` is fragile; has TODO for slot discovery.

### `sources/base-system/util-linux/bash-completion/enosys`
- **Purpose/Integration:** Completion for `enosys` options, dump file, and PID target mode.
- **Symbols/Deps:** Uses helper `_pids`; fallback contains unreachable/unused filename/user completion tail.
- **Risks/Study:** Control flow suggests dead code and possible inconsistent intent.

### `sources/base-system/util-linux/bash-completion/exch`
- **Purpose/Integration:** Minimal option + filename completion for `exch`.
- **Symbols/Deps:** Static `--help/--version`; file completion.
- **Risks/Study:** Very thin UX, but low maintenance burden.

### `sources/base-system/util-linux/bash-completion/fadvise`
- **Purpose/Integration:** Completes `fadvise` advice mode, numeric ranges, and file operands.
- **Symbols/Deps:** Static advice list and option list.
- **Risks/Study:** Contains likely typo `willneeded` (expected `willneed`) worth validating.

### `sources/base-system/util-linux/bash-completion/fallocate`
- **Purpose/Integration:** Completion for range-manipulation flags and file targets.
- **Symbols/Deps:** Static option list; placeholders for bytes-based args.
- **Risks/Study:** Does not guide mutually exclusive flag combinations.

### `sources/base-system/util-linux/bash-completion/fdformat`
- **Purpose/Integration:** Completes floppy format options and `/dev/fd*` targets.
- **Symbols/Deps:** Dynamic `DEVS` via shell glob.
- **Risks/Study:** Loop syntax (`for I in echo /dev/fd*`) looks odd and may not behave as intended.

### `sources/base-system/util-linux/bash-completion/fdisk`
- **Purpose/Integration:** Rich `fdisk` completion for output columns, units, geometry, color, and device args.
- **Symbols/Deps:** Multi-value `--output` completion; `lsblk` for devices.
- **Risks/Study:** Help/version guard includes `-V` mapped to `--list` token (possibly mistaken branch case).

### `sources/base-system/util-linux/bash-completion/fincore`
- **Purpose/Integration:** Completes fincore output fields and file operands.
- **Symbols/Deps:** Multi-value `--output`; file completion defaults to root when empty.
- **Risks/Study:** Column names may change across versions; needs sync with tool output.

### `sources/base-system/util-linux/bash-completion/findfs`
- **Purpose/Integration:** Completes `LABEL=`, `UUID=`, `PARTLABEL=`, `PARTUUID=` selectors.
- **Symbols/Deps:** Harvests values from `lsblk -rpno`.
- **Risks/Study:** Unquoted assembly of `findable` can split labels containing spaces.

### `sources/base-system/util-linux/bash-completion/findmnt`
- **Purpose/Integration:** High-coverage completer for `findmnt` filters, outputs, and source/target queries.
- **Symbols/Deps:** Uses self-query (`$1 -rno ...`), `/proc/*/mountinfo`, arrays/maps for mount options.
- **Risks/Study:** Runtime probing is heavy; lots of context-sensitive branches can desync with CLI evolution.

### `sources/base-system/util-linux/bash-completion/flock`
- **Purpose/Integration:** Completes lock mode flags, timeout/code args, command mode, and file target.
- **Symbols/Deps:** Uses `compgen -c` for `--command`; file completion otherwise.
- **Risks/Study:** Some `flock` syntaxes with FD numbers are not explicitly guided.

### `sources/base-system/util-linux/bash-completion/fsck`
- **Purpose/Integration:** Generic `fsck` option and block-device completion.
- **Symbols/Deps:** Short-option focused; device list via `lsblk`.
- **Risks/Study:** Primarily ext-style options; may not fit non-ext fsck frontends.

### `sources/base-system/util-linux/bash-completion/fsck.cramfs`
- **Purpose/Integration:** Completes cramfs checker flags, extract directory, and device target.
- **Symbols/Deps:** Directory completion for `--extract`; `lsblk` fallback.
- **Risks/Study:** Function name contains dot (`_fsck.cramfs_module`) which is unusual in shell identifiers.

### `sources/base-system/util-linux/bash-completion/fsck.minix`
- **Purpose/Integration:** Option + block-device completion for `fsck.minix`.
- **Symbols/Deps:** Static option list; device list from `lsblk`.
- **Risks/Study:** No argument-specific completions for options expecting values.

### `sources/base-system/util-linux/bash-completion/fsfreeze`
- **Purpose/Integration:** Completes freeze/unfreeze options and likely mountpoint targets.
- **Symbols/Deps:** Mountpoints from `findmnt` filtered to known fs types.
- **Risks/Study:** Hardcoded fs-type list may exclude valid freeze-capable filesystems.

### `sources/base-system/util-linux/bash-completion/fstrim`
- **Purpose/Integration:** Completes trim options, numeric args, and mounted device targets.
- **Symbols/Deps:** Reads mount table via `findmnt`; extracts source/target with `awk`.
- **Risks/Study:** Only `/dev`-backed mounts are suggested; misses loop/remote cases.

### `sources/base-system/util-linux/bash-completion/getino`
- **Purpose/Integration:** Completes namespace inode query flags and PID targets.
- **Symbols/Deps:** Uses shared helper `_pids`.
- **Risks/Study:** Mostly flag-based; no validation of mutual exclusivity or required combos.

### `sources/base-system/util-linux/bash-completion/getopt`
- **Purpose/Integration:** Completes `getopt` long options and key argument placeholders.
- **Symbols/Deps:** Static list (`--longoptions`, `--shell`, etc.).
- **Risks/Study:** Formatting in `OPTS` has extra spaces/newlines; may introduce odd completion artifacts.

### `sources/base-system/util-linux/bash-completion/hardlink`
- **Purpose/Integration:** Completes dedup/hardlinking options and directory operands.
- **Symbols/Deps:** Rich static option set with regex/method/reflink enums.
- **Risks/Study:** Only directory completion at end may hide file-level invocation patterns.

### `sources/base-system/util-linux/bash-completion/hexdump`
- **Purpose/Integration:** Completes display format/color/offset options and file input.
- **Symbols/Deps:** Static option set; value placeholders for format/length/skip.
- **Risks/Study:** `--color=` completion gives prefix only; no explicit value suggestions unless prior-arg path used.

### `sources/base-system/util-linux/bash-completion/hwclock`
- **Purpose/Integration:** Completes many `hwclock` operation/mode options and file/date args.
- **Symbols/Deps:** File completion for `--rtc/--adjfile`; placeholder values for epoch/date params.
- **Risks/Study:** Broad surface; likely sensitive to util-linux version differences.

### `sources/base-system/util-linux/bash-completion/ionice`
- **Purpose/Integration:** Completes class/classdata plus pid/pgid/uid selectors for `ionice`.
- **Symbols/Deps:** Extracts PGID/PID/UID from `/proc` using `awk/stat`.
- **Risks/Study:** Runtime parsing of `/proc/*/stat` can be noisy/perf-heavy on large systems.

### `sources/base-system/util-linux/bash-completion/ipcmk`
- **Purpose/Integration:** Completes IPC object creation options and simple argument placeholders.
- **Symbols/Deps:** Static options for SysV/POSIX shm/msg/sem modes.
- **Risks/Study:** Mostly placeholders (`size`, `name`) with little concrete value assistance.

### `sources/base-system/util-linux/bash-completion/ipcrm`
- **Purpose/Integration:** Completes IDs/keys/names for removing SysV/POSIX IPC objects.
- **Symbols/Deps:** Dynamic lists via `lsipc` queries per resource type.
- **Risks/Study:** `--all=` completion triggers only when current token is exactly `=`; may miss common typing flow.

### `sources/base-system/util-linux/bash-completion/ipcs`
- **Purpose/Integration:** Option completion for IPC status utility.
- **Symbols/Deps:** Static options; special handling for `--id`.
- **Risks/Study:** No dynamic completion of actual IPC IDs despite tool capability.

### `sources/base-system/util-linux/bash-completion/irqtop`
- **Purpose/Integration:** Completes `irqtop` reporting/sorting/output fields.
- **Symbols/Deps:** Multi-column output completion; static enums for sort/cpu-stat.
- **Risks/Study:** Some arguments intentionally left free-form (threshold/cpulist), so validation support is limited.

### `sources/base-system/util-linux/bash-completion/isosize`
- **Purpose/Integration:** Completes divisor/help/version and ISO file path.
- **Symbols/Deps:** Filename completion fallback.
- **Risks/Study:** Minimal; no value checks for numeric divisor.

### `sources/base-system/util-linux/bash-completion/last`
- **Purpose/Integration:** Completes `last`/`lastb` options, time format, and username targets.
- **Symbols/Deps:** Bound to both commands in `complete` line.
- **Risks/Study:** Time-related options use generic `number` placeholder, not date syntax hints.

### `sources/base-system/util-linux/bash-completion/lastlog2`
- **Purpose/Integration:** Completes `lastlog2` DB/admin options.
- **Symbols/Deps:** Static arg enums for journal mode and operation fields.
- **Risks/Study:** No file completion for `--database/--import` even though placeholders imply paths.

### `sources/base-system/util-linux/bash-completion/ldattach`
- **Purpose/Integration:** Completes line-discipline names, serial flags, and device files.
- **Symbols/Deps:** Static discipline list + `/dev/*` filename completion.
- **Risks/Study:** Hardcoded discipline names may diverge from kernel-supported set.

### `sources/base-system/util-linux/bash-completion/logger`
- **Purpose/Integration:** Completes syslog/journald options including host/port/priority/socket.
- **Symbols/Deps:** Reads `/etc/services`, `/proc/net/unix`, hostname generator.
- **Risks/Study:** Priority expansion syntax may be too broad/awkward for practical selection.

### `sources/base-system/util-linux/bash-completion/look`
- **Purpose/Integration:** Completes lookup string and optional dictionary file.
- **Symbols/Deps:** Uses system dictionary `/usr/share/dict/words` and command `look` for prefix expansion.
- **Risks/Study:** Dynamic first-arg completion can be expensive for broad prefixes.

### `sources/base-system/util-linux/bash-completion/losetup`
- **Purpose/Integration:** Context-aware completion for detach/associate/list/output and file backing.
- **Symbols/Deps:** Self-query via `$1 --output ...`; loop devices from `/dev/loop*`.
- **Risks/Study:** Depends on command output format and header stripping logic (`awk NR>1`).

### `sources/base-system/util-linux/bash-completion/lsblk`
- **Purpose/Integration:** Full-featured completion for `lsblk` columns, include/exclude major nums, sort, properties.
- **Symbols/Deps:** Big `LSBLK_COLS_ALL`; probes `/sys/dev/block`, self-query via `$1 -pnro name`.
- **Risks/Study:** Column list can drift as upstream adds/removes columns.

### `sources/base-system/util-linux/bash-completion/lsclocks`
- **Purpose/Integration:** Completes `lsclocks` query/report options and clock selectors.
- **Symbols/Deps:** Dynamic clock list from tool output and `/dev/ptp*`/`/dev/rtc*`; uses `_pids`.
- **Risks/Study:** Missing `local` declarations for some vars (`clocks`) may leak shell state.

### `sources/base-system/util-linux/bash-completion/lscpu`
- **Purpose/Integration:** Completes `lscpu` options, especially `--extended=` column subsets.
- **Symbols/Deps:** Comma-list completion with `nospace`; static extended column list.
- **Risks/Study:** Extended columns are architecture/version dependent.

### `sources/base-system/util-linux/bash-completion/lsfd`
- **Purpose/Integration:** Completes `lsfd` output/filter/pid/inet options.
- **Symbols/Deps:** Dynamic column list from `lsfd --list-columns`; PID list from `/proc`.
- **Risks/Study:** Uses bare `lsfd` command instead of `$1`, which may break for renamed wrapper paths.

### `sources/base-system/util-linux/bash-completion/lsipc`
- **Purpose/Integration:** Completes IPC listing switches and output columns.
- **Symbols/Deps:** Static option/column sets with multi-value column completion.
- **Risks/Study:** Large mixed column list (for different resource types) may suggest irrelevant fields.

### `sources/base-system/util-linux/bash-completion/lsirq`
- **Purpose/Integration:** Completes IRQ listing options including output/sort and input source.
- **Symbols/Deps:** Multi-value output columns; static sort values.
- **Risks/Study:** `--input` suggests placeholder text rather than actual file paths.

### `sources/base-system/util-linux/bash-completion/lslocks`
- **Purpose/Integration:** Completes lock-report options and PID/column filters.
- **Symbols/Deps:** Parses `/proc/locks` PID field via `awk $(NF-3)`.
- **Risks/Study:** Assumes lock line layout; comment documents known variability.

### `sources/base-system/util-linux/bash-completion/lslogins`
- **Purpose/Integration:** Completes account-report flags, groups/logins, output columns, and file options.
- **Symbols/Deps:** Uses `getent passwd/group`, multi-column completion.
- **Risks/Study:** Dense static option list may age quickly as `lslogins` evolves.

### `sources/base-system/util-linux/bash-completion/lsmem`
- **Purpose/Integration:** Completes memory-report options, column sets, sysroot paths.
- **Symbols/Deps:** Enumerated `--annotate`/`--summary` values and output columns.
- **Risks/Study:** Output columns are kernel/utility-version sensitive.

### `sources/base-system/util-linux/bash-completion/lsns`
- **Purpose/Integration:** Completes namespace listing options, type filters, pid task selector, output columns.
- **Symbols/Deps:** Uses `/proc` PIDs and static namespace types.
- **Risks/Study:** Option list includes duplicate `--list-columns`; minor maintenance noise.

### `sources/base-system/util-linux/bash-completion/mcookie`
- **Purpose/Integration:** Completes `mcookie` options and file path for entropy source.
- **Symbols/Deps:** Static options with max-size placeholder.
- **Risks/Study:** No non-option argument support (command likely option-centric anyway).

### `sources/base-system/util-linux/bash-completion/mesg`
- **Purpose/Integration:** Completes `mesg` verbosity/help flags and `y|n` mode.
- **Symbols/Deps:** Simple static completions.
- **Risks/Study:** None significant.

### `sources/base-system/util-linux/bash-completion/mkfs`
- **Purpose/Integration:** Completes generic `mkfs` type and block devices.
- **Symbols/Deps:** Filesystem types from `/sbin/mkfs.*` and `/usr/sbin/mkfs.*`; devices from `lsblk`.
- **Risks/Study:** Hardcoded search dirs may miss distro-specific paths.

### `sources/base-system/util-linux/bash-completion/mkfs.bfs`
- **Purpose/Integration:** Completes BFS formatter options and target devices.
- **Symbols/Deps:** Static flags + device completion.
- **Risks/Study:** Value hints are placeholders only.

### `sources/base-system/util-linux/bash-completion/mkfs.cramfs`
- **Purpose/Integration:** Completes cramfs creation options and device target.
- **Symbols/Deps:** Mixed short/long option list; file completion for image option.
- **Risks/Study:** Help/version short-only guard (`-h|-V`) may miss long forms in prev-arg branch.

### `sources/base-system/util-linux/bash-completion/mkfs.minix`
- **Purpose/Integration:** Completes Minix fs creation options and devices.
- **Symbols/Deps:** Has value completion for inode/name-length/badblocks file.
- **Risks/Study:** No explicit help/version guard branch; still functionally acceptable.

### `sources/base-system/util-linux/bash-completion/mkswap`
- **Purpose/Integration:** Completes swap creation options and devices.
- **Symbols/Deps:** UUID generation via `uuidgen -r`; placeholders for byte-sized args.
- **Risks/Study:** Runtime UUID generation each completion invocation may be surprising/noisy.

### `sources/base-system/util-linux/bash-completion/more`
- **Purpose/Integration:** Completes `more` options, `+number`/`+/pattern` forms, and files.
- **Symbols/Deps:** Static flags plus special `+*` handling.
- **Risks/Study:** Pattern forms are hints only, not context-aware.

### `sources/base-system/util-linux/bash-completion/mount`
- **Purpose/Integration:** Completes mount options, fs types/labels/UUIDs/namespaces, and path operands.
- **Symbols/Deps:** Reads kernel fs modules, `/proc/filesystems`, `lsblk`, `lsns`.
- **Risks/Study:** Type list creation uses unquoted globals (`TYPE_COLS`) and can accumulate stale values if reused.

### `sources/base-system/util-linux/bash-completion/mountpoint`
- **Purpose/Integration:** Completes `mountpoint` flags and filesystem paths.
- **Symbols/Deps:** Filename completion defaults to root.
- **Risks/Study:** Straightforward; low risk.

### `sources/base-system/util-linux/bash-completion/namei`
- **Purpose/Integration:** Completes diagnostic display options and file paths for `namei`.
- **Symbols/Deps:** Static options + filename completion.
- **Risks/Study:** No special handling for multiple path args; generic fallback is adequate.

### `sources/base-system/util-linux/bash-completion/newgrp`
- **Purpose/Integration:** Completes `newgrp` options, group names, and command mode.
- **Symbols/Deps:** Uses regex on `COMP_WORDS` to detect `-c`; group completion via `compgen -g`.
- **Risks/Study:** Pattern `"-?-c"` matching in words string is brittle for complex argv ordering.

### `sources/base-system/util-linux/bash-completion/nsenter`
- **Purpose/Integration:** Completes namespace-entry options, target PID, and file path arguments.
- **Symbols/Deps:** Uses `/proc` PID list and filename fallback.
- **Risks/Study:** `-S/-G` branch includes suspicious token `follow` in `COMPREPLY`, likely bug.

### `sources/base-system/util-linux/bash-completion/partx`
- **Purpose/Integration:** Completes partition table operations (`--add/--delete/...`) and output/type args.
- **Symbols/Deps:** Type list from `partx --list-types`; devices from `lsblk`.
- **Risks/Study:** `--nr` intentionally free-form; no range syntax guidance.

### `sources/base-system/util-linux/bash-completion/pg`
- **Purpose/Integration:** Completes pager flags, `+number/+pattern`, and file names.
- **Symbols/Deps:** Static short-option style.
- **Risks/Study:** Legacy command; completion likely stable but low-priority.

### `sources/base-system/util-linux/bash-completion/pipesz`
- **Purpose/Integration:** Advanced stateful completion for `pipesz`, including repeatability, exclusivity, and wrapped-command mode.
- **Symbols/Deps:** Internal option metadata arrays (`SOPTS/LOPTS/AOPTS/...`), `_command_offset`, filename/FD/size modes.
- **Risks/Study:** Most complex script in set; high regression risk if CLI changes due manual parser logic.

### `sources/base-system/util-linux/bash-completion/pivot_root`
- **Purpose/Integration:** Completes the two directory operands for `pivot_root`.
- **Symbols/Deps:** Positional directory completion for `COMP_CWORD` 1 and 2.
- **Risks/Study:** No option completion beyond help/version.

### `sources/base-system/util-linux/bash-completion/prlimit`
- **Purpose/Integration:** Completes `prlimit` output fields, pid selection, resource-assignment options, and command fallback.
- **Symbols/Deps:** Multi-value `--output`; PIDs from `/proc`; command completion via `compgen -c`.
- **Risks/Study:** Resource `--foo=` values are not validated; comments note FIXME.

### `sources/base-system/util-linux/bash-completion/raw`
- **Purpose/Integration:** Completes `raw` options and `/dev/raw/*` devices.
- **Symbols/Deps:** Device glob-based suggestions.
- **Risks/Study:** `raw` utility may be absent/deprecated on many systems.

### `sources/base-system/util-linux/bash-completion/readprofile`
- **Purpose/Integration:** Completes profiling options and map/profile file paths.
- **Symbols/Deps:** Static flag set; filename completion for file args.
- **Risks/Study:** Kernel profiling interfaces are niche/legacy; low practical usage.

### `sources/base-system/util-linux/bash-completion/rename`
- **Purpose/Integration:** Completes expression/replacement positionally, then file targets.
- **Symbols/Deps:** Static options; positional `COMP_CWORD` logic.
- **Risks/Study:** Does not account for variant semantics across different `rename` implementations.

### `sources/base-system/util-linux/bash-completion/renice`
- **Purpose/Integration:** Completes pgrp/pid/user/priority for `renice`.
- **Symbols/Deps:** PGIDs from `ps`, PIDs from `/proc`, users from `compgen -u`.
- **Risks/Study:** Priority brace range expansion behavior should be verified.

### `sources/base-system/util-linux/bash-completion/resizepart`
- **Purpose/Integration:** Completes device, partition number, and final length token for `resizepart`.
- **Symbols/Deps:** Sysfs partition lookup like `delpart`.
- **Risks/Study:** Bug: sets `COMPREPLY="length"` (string) instead of array assignment syntax.

### `sources/base-system/util-linux/bash-completion/rev`
- **Purpose/Integration:** Completes `rev` options and file operands.
- **Symbols/Deps:** Static option set + filenames.
- **Risks/Study:** Minimal and stable.

### `sources/base-system/util-linux/bash-completion/rfkill`
- **Purpose/Integration:** Completes rfkill subcommands, output columns, and target ids/types.
- **Symbols/Deps:** Dynamic targets from `rfkill --output=id,type`.
- **Risks/Study:** Target parsing may produce two-column tokens that split unexpectedly on whitespace.

### `sources/base-system/util-linux/bash-completion/rtcwake`
- **Purpose/Integration:** Completes wake mode/date/device/time options.
- **Symbols/Deps:** Modes from `rtcwake --list-modes`; RTC devices from `/sys/class/rtc`.
- **Risks/Study:** Device suggestions are bare names (e.g., `rtc0`) not full `/dev/rtc0` paths.

### `sources/base-system/util-linux/bash-completion/script`
- **Purpose/Integration:** Completes `script` logging/format options, command mode, and files.
- **Symbols/Deps:** Supports `--timing=` style token handling; `compgen -c` for command arg.
- **Risks/Study:** Mixed key/value option handling can be fragile around `=` typing.

### `sources/base-system/util-linux/bash-completion/scriptlive`
- **Purpose/Integration:** Completes live replay options and related file inputs/commands.
- **Symbols/Deps:** Command completion for `--command`; file completion fallback.
- **Risks/Study:** Numeric params use generic `digit` hint only.

### `sources/base-system/util-linux/bash-completion/scriptreplay`
- **Purpose/Integration:** Completes replay streams/modes/delay options and timing/log files.
- **Symbols/Deps:** Static stream enums; file completion fallback.
- **Risks/Study:** No semantic pairing checks among `--timing/--log-*` combinations.

### `sources/base-system/util-linux/bash-completion/setarch`
- **Purpose/Integration:** Completes personality names, flags, pid/show mode, and wrapped command.
- **Symbols/Deps:** Fetches personalities via `$1 --list`; `/proc` for `--pid`.
- **Risks/Study:** Uses undeclared `pprev`; works in bash but style inconsistency can hide bugs.

### `sources/base-system/util-linux/bash-completion/setpgid`
- **Purpose/Integration:** Completes `setpgid` flags and command target.
- **Symbols/Deps:** Static options + `compgen -c`.
- **Risks/Study:** Minimal guidance for positional pid/pgid args.

### `sources/base-system/util-linux/bash-completion/setpriv`
- **Purpose/Integration:** Rich completion for privilege/capability/uid/gid/security settings and wrapped command.
- **Symbols/Deps:** Dynamic caps from `setpriv --list-caps`, users/groups via `getent`, multi-value list handling.
- **Risks/Study:** Several TODO/FIXME placeholders (SELinux/AppArmor/Landlock) and complex combinatorics.

### `sources/base-system/util-linux/bash-completion/setsid`
- **Purpose/Integration:** Completes basic `setsid` flags and wrapped command.
- **Symbols/Deps:** Static options + `compgen -c`.
- **Risks/Study:** Straightforward.

### `sources/base-system/util-linux/bash-completion/setterm`
- **Purpose/Integration:** Extensive completion for terminal control options and their value domains.
- **Symbols/Deps:** Reads terminfo tree and console device count; many enumerated value branches.
- **Risks/Study:** Most branch-heavy after `pipesz`; duplicates in option list and complex value logic merit tests.

### `sources/base-system/util-linux/bash-completion/sfdisk`
- **Purpose/Integration:** Comprehensive completion for `sfdisk` actions, output columns, color modes, and devices.
- **Symbols/Deps:** Uses `lsblk`, multi-value output completion, file completion for backup file.
- **Risks/Study:** Large static option set likely to drift with upstream CLI.

### `sources/base-system/util-linux/bash-completion/su`
- **Purpose/Integration:** Shared completion for `su` and `runuser`.
- **Symbols/Deps:** Uses `prog="${COMP_WORDS[0]}"` to include `--user` only for `runuser`; users/groups/shells dynamic.
- **Risks/Study:** Fallback sets `filenames` yet returns usernames, option mismatch but usually harmless.

### `sources/base-system/util-linux/bash-completion/swaplabel`
- **Purpose/Integration:** Completes swap label/uuid options and file operand.
- **Symbols/Deps:** Static options; UUID completion branch uses single-quoted command substitution literal.
- **Risks/Study:** Likely bug: `$(command uuidgen)` is quoted literally, so no actual UUID generation.

### `sources/base-system/util-linux/bash-completion/swapoff`
- **Purpose/Integration:** Completes swapoff options and active swap targets by name/UUID/LABEL.
- **Symbols/Deps:** Queries `swapon --show=...` for dynamic candidates.
- **Risks/Study:** Relies on `swapon` output availability/format.

### `sources/base-system/util-linux/bash-completion/swapon`
- **Purpose/Integration:** Completes swapon options, output columns, swap label/uuid selectors, and swap devices.
- **Symbols/Deps:** Pulls swap metadata from `lsblk`; multi-value `--show` handling.
- **Risks/Study:** Uses `compgen -fW` in fallback; combined file/word mode can produce odd ordering.

### `sources/base-system/util-linux/bash-completion/taskset`
- **Purpose/Integration:** Completes cpu-list/pid modes and command mode for `taskset`.
- **Symbols/Deps:** CPU ranges from `/sys/devices/system/cpu/online` via `sed`+`eval`; PIDs from `/proc`.
- **Risks/Study:** Same `eval`-based range expansion risk as `chcpu`.

### `sources/base-system/util-linux/bash-completion/tunelp`
- **Purpose/Integration:** Completes printer tuning options with value enums and device paths.
- **Symbols/Deps:** Static options; file completion defaulting near `/dev/lp`.
- **Risks/Study:** Legacy command; device patterns may be outdated on modern systems.

### `sources/base-system/util-linux/bash-completion/uclampset`
- **Purpose/Integration:** Completes clamp setting flags, optional pid mode, and wrapped command.
- **Symbols/Deps:** Scans `COMP_WORDS` for `--pid` to switch to PID completion.
- **Risks/Study:** Does not complete clamp numeric parameters; option-only guidance.

### `sources/base-system/util-linux/bash-completion/ul`
- **Purpose/Integration:** Completes `ul` options, terminal names, and file input.
- **Symbols/Deps:** Terminfo scan for terminal names.
- **Risks/Study:** Terminfo path assumption may vary across distributions.

### `sources/base-system/util-linux/bash-completion/umount`
- **Purpose/Integration:** Completes umount options and smart mountpoint candidates (absolute, `~`, relative).
- **Symbols/Deps:** Helper `_umount_points_list` uses `findmnt` + `awk` escaping logic; fallback to filenames.
- **Risks/Study:** Complex escaping/rewriting logic is sensitive to shell quoting and unusual path chars.

### `sources/base-system/util-linux/bash-completion/unshare`
- **Purpose/Integration:** Advanced parser-like completion for `unshare` plus passthrough completion for wrapped command after options.
- **Symbols/Deps:** Uses `_init_completion`, `_command_offset`, `_filedir`; classifies options by arg behavior (`OPTARGOPTS/REQARGOPTS/...`).
- **Risks/Study:** High complexity; best candidate for regression tests on option parsing/offset detection.

### `sources/base-system/util-linux/bash-completion/utmpdump`
- **Purpose/Integration:** Completes `utmpdump` flags and file paths.
- **Symbols/Deps:** Static options + filename completion.
- **Risks/Study:** Low complexity.

### `sources/base-system/util-linux/bash-completion/uuidd`
- **Purpose/Integration:** Completes daemon control options and path/numeric args for `uuidd`.
- **Symbols/Deps:** File completion for pid/socket; placeholder values for timeout/count.
- **Risks/Study:** Some branches unnecessarily set filename mode for numeric placeholders.

### `sources/base-system/util-linux/bash-completion/uuidgen`
- **Purpose/Integration:** Completes UUID generation mode flags and namespace/name/count args.
- **Symbols/Deps:** Static options including v6/v7/time/random modes.
- **Risks/Study:** Namespace suggestions include both `@x500` and `@x.500`; verify actual accepted aliases.

### `sources/base-system/util-linux/bash-completion/uuidparse`
- **Purpose/Integration:** Completes `uuidparse` output-column selection and report format options.
- **Symbols/Deps:** Multi-value output completion for `UUID/VARIANT/TYPE/TIME`.
- **Risks/Study:** No UUID input argument completion (left free-form).

### `sources/base-system/util-linux/bash-completion/waitpid`
- **Purpose/Integration:** Completes wait options and PID targets.
- **Symbols/Deps:** Uses shared `_pids` helper for non-option token.
- **Risks/Study:** `--count` has no argument suggestions despite likely numeric input.

### `sources/base-system/util-linux/bash-completion/wall`
- **Purpose/Integration:** Completes broadcast options, group names, timeout, and optional message file.
- **Symbols/Deps:** Group completion via `compgen -A group`; filename fallback.
- **Risks/Study:** Straightforward; low risk.

### `sources/base-system/util-linux/bash-completion/wdctl`
- **Purpose/Integration:** Completes watchdog inspection/control flags, output columns, and device paths.
- **Symbols/Deps:** Static flag-name enums and multi-value output completion.
- **Risks/Study:** Device completion is broad (`/dev/` prefix) and may suggest unrelated nodes.

### `sources/base-system/util-linux/bash-completion/whereis`
- **Purpose/Integration:** Completes `whereis` mode flags, search-path directories, and command names.
- **Symbols/Deps:** Directory completion for `-B/-M/-S`; command completion otherwise.
- **Risks/Study:** Primarily short-option oriented; acceptable for stable CLI.

### `sources/base-system/util-linux/bash-completion/wipefs`
- **Purpose/Integration:** Completes wipe/list options, output columns, fs types, offsets, and devices.
- **Symbols/Deps:** Filesystem signatures from `blkid -k`; device targets via `lsblk`.
- **Risks/Study:** `--backup` suggests directories only; actual expected path semantics should be confirmed.

### `sources/base-system/util-linux/bash-completion/write`
- **Purpose/Integration:** Completes `write` recipient user then tty.
- **Symbols/Deps:** Users from `users`; tty from `w -h <user>`.
- **Risks/Study:** First completion uses single-quoted command substitution literal (`'$(command users)'`), likely bug (no runtime expansion).

### `sources/base-system/util-linux/bash-completion/zramctl`
- **Purpose/Integration:** Completes zram control/list options, algorithms, output columns, and `/dev/zram*` paths.
- **Symbols/Deps:** Static algorithm set and column list; filename completion default.
- **Risks/Study:** Algorithm list is kernel-dependent and may be incomplete on some systems.




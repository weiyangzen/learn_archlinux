# Research: sources/base-system/libarchive/tar/bsdtar_platform.h

Source group: `group-003678-f66f477ce9dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/libarchive/tar/CMakeLists.txt`
- **Purpose:** Build definition for `bsdtar` CLI and its tests when `ENABLE_TAR` is on.
- **Important symbols/config:** `bsdtar_SOURCES`, `ENABLE_TAR_SHARED`, `ENABLE_INSTALL`, `bsdtar_MANS`; Windows adds `bsdtar_windows.c/h`.
- **Dependencies:** Links to `archive` or `archive_static` plus `ADDITIONAL_LIBS`; includes shared frontend sources from `../libarchive_fe`.
- **Integration role:** Controls whether tar frontend is built, linked statically/dynamically, installed, and test subdir inclusion.
- **Risks:** Static build requires `LIBARCHIVE_STATIC` compile definition; source list/manual list drift can silently omit files/docs.
- **Study notes:** Start here to understand build toggles before tracing runtime behavior.

### FILE: `sources/base-system/libarchive/tar/bsdtar.1`
- **Purpose:** Canonical user-facing contract for `tar`/`bsdtar` behavior, modes, options, env vars, security model, compatibility.
- **Important symbols/config:** Modes `c/r/t/u/x`; key env vars `TAR_READER_OPTIONS`, `TAR_WRITER_OPTIONS`, `TAPE`, `TZ`; security options `-P`, `-U`, `-k`.
- **Dependencies:** References `libarchive` capabilities and external compressors (`gzip`, `xz`, `zstd`, etc.).
- **Integration role:** Documents option semantics implemented across `bsdtar.c`, `cmdline.c`, `read.c`, `write.c`, `util.c`.
- **Risks:** Doc/implementation drift is possible (many aliases, platform-specific defaults, legacy compatibility behavior).
- **Study notes:** Treat as expected behavior baseline; verify edge cases against code (especially ownership/perms/security flags).

### FILE: `sources/base-system/libarchive/tar/bsdtar.c`
- **Purpose:** Main program entry; initializes state, parses all options, validates mode/option combinations, dispatches to mode handlers.
- **Important symbols/config:** `struct bsdtar` initialization, `SECURITY` extract defaults, `vcs_files[]`, signal-based progress (`need_report`), mode dispatch (`tar_mode_c/r/t/u/x`).
- **Dependencies:** `bsdtar_getopt`, creation-set API, libarchive match APIs, `lafe_err` error path, substitution/passphrase helpers.
- **Integration role:** Central coordinator connecting parser, policy defaults, and execution modules.
- **Risks:** Complex flag interactions; many mode-gated options; mutates `--owner/--group` argument strings in-place (splits at `:`); behavior depends on platform/root.
- **Study notes:** Read in order: defaults → option switch → sanity checks (`only_mode`) → mode call.

### FILE: `sources/base-system/libarchive/tar/bsdtar.h`
- **Purpose:** Shared internal interface/state definition for all tar frontend translation units.
- **Important symbols/config:** `struct bsdtar`, `OPTFLAG_*` bitfield, long-option enum (`OPTION_*`), function prototypes for mode and utility layers.
- **Dependencies:** Pulls `bsdtar_platform.h`; forward-declares libarchive-related opaque structs and creation-set API.
- **Integration role:** Contract boundary between parser (`cmdline.c`), control (`bsdtar.c`), I/O paths (`read.c`/`write.c`), and helpers (`util.c`/`subst.c`).
- **Risks:** Large shared mutable state increases coupling; flag-space and enum growth must stay synchronized with parser/manpage.
- **Study notes:** Map each struct field to writer/read path usage to understand lifecycle and invariants.

### FILE: `sources/base-system/libarchive/tar/bsdtar_platform.h`
- **Purpose:** First-include portability shim for platform config, headers, and compatibility macros.
- **Important symbols/config:** `PLATFORM_CONFIG_H`/`config.h` selection, system vs local `archive.h`, `DIRENT_NAMLEN`, nanosecond stat macros, `__LA_NORETURN`.
- **Dependencies:** Autoconf-style `HAVE_*` defines; optional Windows header bridge.
- **Integration role:** Normalizes platform differences so core files stay mostly platform-agnostic.
- **Risks:** Wrong/missing `config.h` or stale feature macros can change behavior at compile time in non-obvious ways.
- **Study notes:** Check this first when platform-specific behavior appears inconsistent.

### FILE: `sources/base-system/libarchive/tar/bsdtar_windows.c`
- **Purpose:** Windows-specific path and `chdir` handling with long-path support and Win32→`errno` mapping.
- **Important symbols/config:** `permissive_name()` (`\\?\` path conversion), `__tar_chdir`, `__tar_dosmaperr`, `doserrors[]`.
- **Dependencies:** Win32 APIs (`SetCurrentDirectoryW`, `GetFullPathNameW`, `MultiByteToWideChar`, `GetLastError`).
- **Integration role:** Backing implementation for `chdir` macro remap in `bsdtar_windows.h`.
- **Risks:** Path canonicalization and UNC/device handling are subtle; mapping table may miss newer Win32 errors.
- **Study notes:** Use this when debugging Windows-only failures around `-C`, deep paths, or errno values.

### FILE: `sources/base-system/libarchive/tar/bsdtar_windows.h`
- **Purpose:** Windows compatibility header that remaps libc/platform gaps.
- **Important symbols/config:** `geteuid() -> 0`, `chdir -> __tar_chdir`, `strdup/getcwd` remaps, `S_ISREG/S_ISBLK` fallbacks.
- **Dependencies:** `<windows.h>`, `<direct.h>`, CRT headers; included via `bsdtar_platform.h`.
- **Integration role:** Makes shared code compile/run on native Windows without pervasive `#ifdef`s.
- **Risks:** Behavioral differences from POSIX assumptions (notably `geteuid` always root-like) can affect default permission logic.
- **Study notes:** Review together with `bsdtar.c` root-default branches and extraction flags.

### FILE: `sources/base-system/libarchive/tar/cmdline.c`
- **Purpose:** Custom getopt implementation for tar semantics.
- **Important symbols/config:** `short_options`, `tar_longopts[]`, parser states (`old_tar`, `short`, `long`), `-W longopt` compatibility.
- **Dependencies:** `bsdtar.h` option enums and shared parser state in `struct bsdtar`.
- **Integration role:** Converts argv into normalized option stream consumed by `bsdtar.c`.
- **Risks:** Prefix-matching ambiguity in long options; compatibility behavior (`old-style tar`, `-W`) is nontrivial and easy to regress.
- **Study notes:** Useful for understanding why certain argv forms are accepted/rejected despite not looking POSIX-standard.

### FILE: `sources/base-system/libarchive/tar/config_freebsd.h`
- **Purpose:** Built-in fallback feature configuration for FreeBSD when no generated `config.h` is available.
- **Important symbols/config:** Many `HAVE_*` feature toggles; FreeBSD-version-gated `HAVE_NL_LANGINFO`.
- **Dependencies:** `<sys/param.h>` for `__FreeBSD_version`.
- **Integration role:** Ensures buildability in environments lacking auto-generated configure output.
- **Risks:** Can drift from real platform capabilities over time; manual maintenance burden.
- **Study notes:** Relevant mainly for portability/build-system archaeology.

### FILE: `sources/base-system/libarchive/tar/creation_set.c`
- **Purpose:** Manages archive creation format/filter selection, including suffix-driven auto-compress logic.
- **Important symbols/config:** `struct creation_set`, suffix maps (`get_filter_code`, `get_format_code`, alias decomposition), `cset_auto_compress`.
- **Dependencies:** libarchive write/read filter APIs, allocation/error helpers.
- **Integration role:** Used by `bsdtar.c` and `write.c` to convert user options or filename suffixes into concrete format/filter pipeline.
- **Risks:** Unknown suffix silently falls back; filter-order reversal logic is critical (wrong order breaks output).
- **Study notes:** Verify alias cases (`.tgz`, `.txz`, `.tzst`) and interactions with explicit `-z/-J/...`.

### FILE: `sources/base-system/libarchive/tar/read.c`
- **Purpose:** Implements list (`-t`) and extract (`-x`) execution path.
- **Important symbols/config:** `read_archive`, `progress_func`, inclusion/exclusion matching, `OPTFLAG_FAST_READ`, `OPTFLAG_STDOUT`, unmatched inclusion warnings.
- **Dependencies:** libarchive read/extract APIs, `archive_match`, path editing from `util.c`, passphrase callback.
- **Integration role:** Runtime for read-side workflows after options are parsed in `bsdtar.c`.
- **Risks:** Progress compression math can divide by zero when both compressed/uncompressed byte counters are zero; many warning/error return paths set delayed nonzero exit.
- **Study notes:** Track flow: patterns setup → archive options/passphrase → per-entry filters/rewrites → list/extract behavior.

### FILE: `sources/base-system/libarchive/tar/subst.c`
- **Purpose:** Implements `-s` substitution rules for path/hardlink/symlink rewriting.
- **Important symbols/config:** `struct subst_rule`, rule flags (`g,p,b,h/H,r/R,s/S`), `add_substitution`, `apply_substitution`, `cleanup_substitution`.
- **Dependencies:** POSIX regex or PCRE POSIX wrapper, `bsdtar` substitution state.
- **Integration role:** Called by `edit_pathname` in `util.c` before strip/security path transformations.
- **Risks:** Complex zero-length-match/global logic; malformed backrefs return `-1` and skip entries; delimiter-based parser is strict.
- **Study notes:** Good target for edge-case tests (`\1..\9`, empty replacements, mixed rule target flags).

### FILE: `sources/base-system/libarchive/tar/util.c`
- **Purpose:** Shared utility layer: safe printing, interactive confirmation, deferred `-C`, pathname rewriting, mtime edit, verbose list formatting, passphrase buffer lifecycle.
- **Important symbols/config:** `safe_fprintf`, `yes`, `set_chdir`/`do_chdir`, `edit_pathname`, `strip_absolute_path`, `edit_mtime`, `list_item_verbose`.
- **Dependencies:** locale/multibyte APIs, archive entry APIs, substitution module, readpassphrase wrapper.
- **Integration role:** Cross-cutting behavior used by both read and write flows.
- **Risks:** Path normalization/security behavior is subtle and platform-dependent; `yes()` uses unusual input FD strategy; static buffer helpers are non-thread-safe (acceptable for CLI).
- **Study notes:** `edit_pathname` is key for extraction safety and user-visible rewrites.

### FILE: `sources/base-system/libarchive/tar/write.c`
- **Purpose:** Implements create (`-c`), append (`-r`), and update (`-u`) workflows.
- **Important symbols/config:** `tar_mode_c/r/u`, `write_archive`, `write_hierarchy`, `append_archive_filename`, `copy_file_data_block`, metadata/exclusion callbacks, totals reporting.
- **Dependencies:** libarchive write/read-disk/linkresolver APIs, creation-set filters, `line_reader` for `-T`, util helpers (`edit_pathname`, `edit_mtime`, prompts).
- **Integration role:** Core write pipeline from filesystem/archive input into output archive stream.
- **Risks:** In `append_archive_filename`, passphrase is added via `archive_read_add_passphrase(a, ...)` on the output archive variable instead of input reader object (`ina`), which looks like a likely bug; several fatal paths use `exit(1)` deep in helpers, bypassing normal cleanup patterns.
- **Study notes:** Distinguish three write modes carefully: `-c` fresh write, `-r` append preserving/validating format, `-u` append based on mtime matching state.


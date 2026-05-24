# Research: sources/desktop/bubblewrap/release-checklist.md

Source group: `group-009636-4da51835a228`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/bubblewrap/meson.build`
- **Purpose:** Top-level Meson build script for `bubblewrap` (`0.12.0`), defining compile flags, deps, executable target, optional manpage/tests/completions, and install paths.
- **Important symbols/config:**
  - Project options: `warning_level=2`, `-D_GNU_SOURCE`.
  - Strict warning policy via `cc.get_supported_arguments(...)` with many `-Werror=*` checks.
  - Generated `config.h` with `PACKAGE_STRING`, `HAVE_SELINUX`, `HAVE_SELINUX_2_3`.
  - Install location logic: `bwrapdir` option > subproject `libexecdir` > normal `bindir`.
  - Subproject guard: requires non-empty `program_prefix` when embedded.
- **Dependencies:** Mandatory `libcap`; optional/feature-gated `libselinux >= 2.1.9`; tools `bash`, `python3`, `xsltproc`.
- **Integration role:** Produces the `bwrap` binary from `bubblewrap.c`, `bind-mount.c`, `network.c`, `utils.c`; wires feature macros used in C sources; conditionally includes `completions/` and `tests/`.
- **Risks:** Very strict warnings can break builds across compiler versions; manpage generation depends on external DocBook XSL availability; subproject integration fails hard without `program_prefix`.
- **Study notes:** This file is the source of truth for feature toggles that appear as `#ifdef` in C code, especially SELinux.

### `sources/desktop/bubblewrap/meson_options.txt`
- **Purpose:** Declares configurable Meson options for install layout and optional features.
- **Important symbols/config:**
  - Feature toggles: `bash_completion`, `zsh_completion`, `man`, `selinux`.
  - Path/string options: `bash_completion_dir`, `zsh_completion_dir`, `bwrapdir`, `build_rpath`, `install_rpath`, `program_prefix`, `python`.
  - Test switch: `tests` (boolean, default `true`).
- **Dependencies:** Consumed by `meson.build` and subdirs like `completions`, `tests`.
- **Integration role:** External packagers/distros can alter binary naming/path behavior and optional artifacts without patching sources.
- **Risks:** Mis-set `program_prefix` in subproject mode triggers build error; RPATH options can produce non-portable/runtime-sensitive binaries.
- **Study notes:** Compare option defaults with distro packaging policies (RPATH and completion dirs are common divergence points).

### `sources/desktop/bubblewrap/network.c`
- **Purpose:** Implements loopback network interface setup through raw rtnetlink messages.
- **Important symbols/config:**
  - Netlink helpers: `add_rta`, `rtnl_setup_request`, `rtnl_send_request`, `rtnl_read_reply`, `rtnl_do_request`.
  - Public entrypoint: `loopback_setup()`.
  - Operations:
    - `RTM_NEWADDR` to assign `127.0.0.1/8` to `lo`.
    - `RTM_NEWLINK` to bring `lo` up (`IFF_UP`).
- **Dependencies:** Linux netlink headers (`linux/rtnetlink.h`, etc.), libc socket APIs, and project error/log utilities (`die_with_error` in `utils`).
- **Integration role:** Likely called during namespace setup to ensure loopback exists/up inside network namespace.
- **Risks:** Hard failure on any netlink anomaly; fixed 1KB message buffer and strict seq/pid checks may reject unexpected multipart/async traffic; Linux-specific implementation.
- **Study notes:** Behavior depends on privileges/capabilities in target namespace; trace with `strace`/netlink monitor if loopback setup failures appear.

### `sources/desktop/bubblewrap/network.h`
- **Purpose:** Public header for network setup API.
- **Important symbols/config:** Declares `void loopback_setup(void);`.
- **Dependencies:** None beyond including translation units that need the prototype.
- **Integration role:** Minimal interface boundary from network subsystem to main runtime logic.
- **Risks:** Single-function API hides failure contract (fatal-exit behavior is implicit through implementation).
- **Study notes:** Callers should treat it as non-returning on failure due to `die_with_error` path.

### `sources/desktop/bubblewrap/release-checklist.md`
- **Purpose:** Human operational checklist for releasing bubblewrap.
- **Important symbols/config:** Version bump in `meson.build`, release notes in `NEWS.md`, `meson dist`, signed tag via `git evtag sign`, GitHub release publishing steps with tarball and `sha256sum`.
- **Dependencies:** Git workflow, `meson`, `git-evtag`, GitHub Releases UI.
- **Integration role:** Ensures reproducible release process and provenance/signing discipline.
- **Risks:** Manual steps are error-prone (missed notes, wrong tag, unsigned release, checksum omission).
- **Study notes:** Good candidate for partial automation (preflight script for version/tag consistency and artifact checksum generation).

### `sources/desktop/bubblewrap/uncrustify.cfg`
- **Purpose:** Code formatting policy for C headers/sources.
- **Important symbols/config:** 2-space indentation, brace/newline/spacing/alignment rules, selective full-brace behavior, mount of style decisions for one-liners and control-flow.
- **Dependencies:** `uncrustify` tool compatible with these option names.
- **Integration role:** Standardizes formatting to reduce style churn in diffs.
- **Risks:** Duplicate/overridden options (e.g., `align_var_def_amp_style` appears twice) can confuse intent; formatter version drift may alter output.
- **Study notes:** Confirm active uncrustify version in CI/dev environment to avoid non-deterministic formatting changes.

### `sources/desktop/bubblewrap/uncrustify.sh`
- **Purpose:** Convenience script to run formatter over tracked `*.c`/`*.h` files at `HEAD`.
- **Important symbols/config:** Executes:
  - `git ls-tree --name-only -r HEAD | grep \.[ch]$`
  - feeds results to `uncrustify -c uncrustify.cfg --no-backup`
- **Dependencies:** `sh`, `git`, `grep`, `uncrustify`.
- **Integration role:** Fast local style normalization step for contributors.
- **Risks:** Uses backticks and unquoted expansion; filenames with spaces/special chars can break; only HEAD-tracked files are targeted (ignores untracked/new files).
- **Study notes:** Safer modern variant would use `git ls-files -z` plus null-delimited handling.

### `sources/desktop/bubblewrap/utils.c`
- **Purpose:** Core utility implementation: logging/fatal paths, memory wrappers, path/string helpers, file/dir IO helpers, PID credential socket helpers, syscall wrappers, SELinux label helpers, and string builder operations.
- **Important symbols/config:**
  - Logging/exit: `bwrap_log`, `die*`, `mount_strerror`, global `bwrap_level_prefix`.
  - Memory safety helpers: `xmalloc/xcalloc/xrealloc/xstrdup/xasprintf`, overflow-checked `xadd/xmul`.
  - FS helpers: `write_to_fd`, `create_file`, `ensure_file`, `ensure_dir`, `mkdir_with_parents`, `copy_file*`, `load_file*`, `readlink_malloc`.
  - Namespace/process helpers: `fork_intermediate_child`, `raw_clone`, `pivot_root`.
  - Credential transfer: `create_pid_socketpair`, `send_pid_on_socket`, `read_pid_from_socket`.
  - SELinux-gated logic: `die_unless_label_valid`, `label_mount`, `label_create_file`, `label_exec`.
  - StringBuilder APIs: `strappend`, `strappendf`, `strappend_escape_for_mount_options`.
- **Dependencies:** libc/syscalls, Linux features, optional libselinux via `HAVE_SELINUX*` macros from generated `config.h`.
- **Integration role:** Shared low-level backbone used by other modules (`network.c`, mount logic, main runtime), centralizing error handling and platform quirks.
- **Risks:** Many helpers are fail-fast (`exit(1)`), so misuse can terminate process abruptly; Linux/syscall specifics reduce portability; subtle API semantics (some set `errno`, some abort) require careful caller expectations.
- **Study notes:** For debugging behavior, map each helper by contract class: `returns error`, `returns NULL`, or `dies`. This file defines much of bubblewrap’s operational semantics.

### `sources/desktop/bubblewrap/utils.h`
- **Purpose:** Public utility header exposing macros, cleanup attributes, utility prototypes, and `StringBuilder` type.
- **Important symbols/config:**
  - Macros: `TEMP_FAILURE_RETRY`, `UNUSED`, `N_ELEMENTS`, `PIPE_*`, `PR_SET_CHILD_SUBREAPER`.
  - Logging/fatal declarations and `warn(...)`.
  - Cleanup helpers/macros: `cleanup_free`, `cleanup_fd`, `cleanup_strv`, `steal_pointer`.
  - API surface matching `utils.c` plus syscall and SELinux label helpers.
  - `StringBuilder` struct and append functions.
- **Dependencies:** Standard/POSIX headers; compile-time `config.h` feature macros indirectly affect corresponding implementations.
- **Integration role:** Widely included common API layer; enforces consistent patterns for fd cleanup and fatal error reporting.
- **Risks:** Macro-heavy patterns (`steal_pointer` type trick, cleanup attributes) are GCC/Clang-oriented and may be less portable/tooling-friendly.
- **Study notes:** This header is a key architecture map: it reveals which primitives other subsystems are expected to rely on and which patterns (RAII-like cleanup) are idiomatic in this codebase.


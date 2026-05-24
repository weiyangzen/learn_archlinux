# Research: sources/base-system/systemd/src/modules-load/modules-load.c

Source group: `group-008731-0a5e93d04299`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/modules-load/meson.build`

- **Purpose**
  - Builds and installs `systemd-modules-load` only when `HAVE_KMOD` is enabled.
  - Prepares runtime config directories for module-load configuration.

- **Important symbols/configuration**
  - `conf.get('HAVE_KMOD') != 1` with `subdir_done()`: hard gate; nothing in this subdir builds without libkmod support.
  - `executables += [ libexec_template + { ... } ]`: registers `systemd-modules-load` from `modules-load.c`.
  - `dependencies : libkmod_cflags`: ties build to kmod compile/link flags.
  - `install_emptydir(modulesloaddir)` and conditional `install_emptydir(sysconfdir / 'modules-load.d')`: ensures config paths exist at install time.

- **Dependencies**
  - Meson-side: `libexec_template`, `libkmod_cflags`, `modulesloaddir`, `sysconfdir`, `install_sysconfdir`.
  - Runtime implication: expects `modules-load.d` drop-in model.

- **Integration role**
  - Connects the `modules-load` executable into systemd’s libexec install pipeline and establishes expected config directory layout used by the C implementation.

- **Risks**
  - If `HAVE_KMOD` detection is wrong, feature silently disappears (`subdir_done()`).
  - Directory creation behavior differs when `install_sysconfdir` is false, which can affect downstream packaging assumptions.

- **Study notes**
  - Verify where `modulesloaddir` resolves (likely `/usr/lib/modules-load.d`) and how distro packaging handles `/etc/modules-load.d`.
  - Check how other systemd modules follow the same `libexec_template` pattern for consistency.


### `sources/base-system/systemd/src/modules-load/modules-load.c`

- **Purpose**
  - Implements `systemd-modules-load`: collects module names from kernel cmdline and config files, de-duplicates/normalizes, then loads modules via libkmod (optionally multi-threaded).

- **Important symbols/configuration**
  - `MODULE_NAME_MAX_LEN` (`4096`): hard bound for module name handling.
  - `arg_proc_cmdline_modules`: populated from `modules_load=` kernel cmdline.
  - `conf_file_dirs = CONF_PATHS_NULSTR("modules-load.d")`: lookup roots for `modules-load.d`.
  - `modules_list_append_suffix()`: canonicalizes `-` to `_`, length checks, inserts into `OrderedSet`.
  - `parse_proc_cmdline_item()`: parses `modules_load=...` comma-separated list.
  - `apply_file*()` / `apply_conf_file()`: parse non-empty, non-comment lines into module queue.
  - `determine_num_worker_threads()`:
    - env override: `SYSTEMD_MODULES_LOAD_NUM_THREADS`
    - default: clamp online CPUs to `1..16`
    - final clamp to number of modules, then subtract one because main thread also probes.
  - `run_prober()` / `do_direct_probe()`: call `module_load_and_warn()`; `-ENOENT` is non-fatal/ignored.
  - `run()`: orchestration path (arg parsing, config discovery, queueing, threaded probe, error aggregation).

- **Dependencies**
  - Internal systemd utilities: `conf-files`, `proc-cmdline`, `ordered-set`, logging/error macros, CPU count helpers, option parser.
  - External/runtime: `libkmod`, POSIX threads, `socketpair(AF_UNIX, SOCK_SEQPACKET)`.
  - Service-level coupling (implied by help/man reference): `systemd-modules-load.service`.

- **Integration role**
  - Boot-time/static module loader in systemd base stack.
  - Merges module declarations from:
    - kernel cmdline (`modules_load=`)
    - `modules-load.d/*.conf` via systemd conf file precedence/masking logic.
  - Uses ordered set semantics to preserve deterministic order for debugging and race reproduction.

- **Risks**
  - **Message framing edge case**: `enqueue_module_to_load()` does a single `send()` and only checks `<0`; it does not verify full-length send, though `SOCK_SEQPACKET` usually preserves message boundaries.
  - **Thread creation fallback behavior**: if some worker creation fails, function still returns success with fewer workers; acceptable but could mask partial resource issues.
  - **Concurrent module probe ordering**: multi-thread mode intentionally trades deterministic load order for throughput; can surface race-sensitive module init behavior.
  - **Input-driven load surface**: any configured names get passed to kmod; correctness depends on trusted config/cmdline context.

- **Study notes**
  - Trace `module_load_and_warn()` and `module_setup_context()` for exact failure policy and blacklisting semantics.
  - Review `conf_files_list_nulstr_full()` precedence/masking behavior to understand final module list resolution.
  - Compare single-thread (`SYSTEMD_MODULES_LOAD_NUM_THREADS=1`) vs default multi-thread logs when diagnosing boot-time module races.


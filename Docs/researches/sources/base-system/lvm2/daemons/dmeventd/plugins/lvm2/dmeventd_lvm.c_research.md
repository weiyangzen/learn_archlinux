# Research: sources/base-system/lvm2/daemons/dmeventd/plugins/lvm2/dmeventd_lvm.c

Source group: `group-003782-85d5033a7138`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/lvm2/daemons/dmeventd/plugins/lvm2/.exported_symbols`
- **Purpose**: Defines the plugin ABI surface exported from the shared object for `dmeventd` and peer LVM event plugins.
- **Important symbols**:
  - Lifecycle: `dmeventd_lvm2_init`, `dmeventd_lvm2_exit`
  - Concurrency wrappers: `dmeventd_lvm2_lock`, `dmeventd_lvm2_unlock`
  - Shared resources: `dmeventd_lvm2_pool`
  - Command execution/building: `dmeventd_lvm2_run`, `dmeventd_lvm2_command`
- **Integration role**: Acts as the symbol allowlist/version-script input so only intended entry points are externally visible.
- **Risks**: ABI break risk if names/signatures change without coordinated consumer updates.
- **Study notes**: Use this file as the quick map of callable interfaces before reading implementation/header details.

### FILE: `sources/base-system/lvm2/daemons/dmeventd/plugins/lvm2/Makefile.in`
- **Purpose**: Build/install recipe for the LVM2 dmeventd plugin shared library.
- **Important configuration**:
  - `SOURCES = dmeventd_lvm.c`
  - `LIB_SHARED = libdevmapper-event-lvm2.$(LIB_SUFFIX)`
  - `LIB_VERSION = $(LIB_VERSION_LVM)`
  - Link flags: `CLDFLAGS += -L$(top_builddir)/tools`
  - Lib deps: `LIBS += $(DMEVENT_LIBS) $(PTHREAD_LIBS) @LVM2CMD_LIB@`
  - Install target aliases: `install_lvm2`, `install`
- **Dependencies**: dmeventd libs, pthread, and `liblvm2cmd` (autoconf-substituted).
- **Integration role**: Produces the loadable plugin that dmeventd will use at runtime.
- **Risks**: Misconfigured `@LVM2CMD_LIB@`/thread flags can cause unresolved symbols or runtime loader failures.
- **Study notes**: `include $(top_builddir)/make.tmpl` means most compiler/link behavior is inherited from project-wide build rules.

### FILE: `sources/base-system/lvm2/daemons/dmeventd/plugins/lvm2/dmeventd_lvm.c`
- **Purpose**: Thread-coordination wrapper around `liblvm2cmd` for dmeventd plugins, plus command string construction from DM device names.
- **Important symbols/state**:
  - Mutexes:
    - `_register_mutex`: serializes init/exit and env-registry mutations.
    - `_event_mutex`: serializes active event command execution.
  - Shared globals: `_register_count`, `_mem_pool`, `_lvm_handle`, `_env_registry`.
  - Core funcs: `dmeventd_lvm2_init/exit/run/lock/unlock/pool/command`.
  - Logging hook: `_lvm2_print_log` via `lvm2_log_fn`.
- **Key behavior**:
  - `init`: one-time `lvm2_init_threaded()`, creates pool, disables recursive monitoring, calls `_memlock_inc`.
  - `exit`: reference-counted teardown with `_memlock_dec`, pool destroy, registry reset.
  - `command`: splits `VG/LV` from device, strips mirror suffixes (`MIRROR_SYNC_LAYER`, `_mlog`), resolves internal `_dmeventd_` command aliases via cached env registry or one-time `lvm2_run`.
- **Dependencies**:
  - Device-mapper util/memory/list APIs (`dm_pool_*`, `dm_list_*`, `dm_split_lvm_name`, `dm_snprintf`).
  - `liblvm2cmd` control path (`lvm2_*`, `LVM2_COMMAND_SUCCEEDED`).
  - Metadata constant `MIRROR_SYNC_LAYER`.
  - POSIX threads.
- **Integration role**: Shared utility backend used by individual dmeventd LVM plugins so they can safely share one liblvm2cmd instance across threads.
- **Risks**:
  - Global shared mutable state; ordering assumptions between registration and event handling.
  - `dmeventd_lvm2_run` intentionally does not lock; callers must obey locking contract.
  - Env-var based internal command resolution (`getenv`) can be fragile if process env changes.
  - Potential lock-order complexity (`_register_mutex` vs `_event_mutex`) if extended incorrectly.
- **Study notes**:
  - The two-mutex split is deliberate: registration/cache vs runtime execution.
  - Cache for internal commands avoids repeated command runs but ties lifetime to `_mem_pool`.

### FILE: `sources/base-system/lvm2/daemons/dmeventd/plugins/lvm2/dmeventd_lvm.h`
- **Purpose**: Public wrapper API/macros for dmeventd plugins using non-thread-safe `liblvm2cmd`.
- **Important symbols/macros**:
  - API declarations matching exported symbols.
  - `dmeventd_lvm2_run_with_lock(cmdline)` macro: lock-run-unlock convenience.
  - `_dmeventd_lvm2_init_with_pool(name, size)` helper:
    - Calls global init.
    - Creates per-plugin pool (`dm_pool_create(name, 2048)`).
    - Allocates zeroed state and stores `mem` pointer in first struct field.
  - `dmeventd_lvm2_init_with_pool` / `dmeventd_lvm2_exit_with_pool` macros for lifecycle pairing.
- **Dependencies**: Requires `dm_pool_*` APIs and plugin state layout convention (`struct dm_pool *mem` first member).
- **Integration role**: Standardizes plugin lifecycle and reduces duplicated lock/init/pool handling across multiple dmeventd LVM plugin DSOs.
- **Risks**:
  - Hidden structural contract: state struct must start with `struct dm_pool *mem`; violation causes memory misuse.
  - Macro-based control flow can obscure debugging/stack traces.
- **Study notes**:
  - Header comments explicitly document the temporary architectural workaround until liblvm2cmd is truly thread-safe.


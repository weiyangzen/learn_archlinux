# Research: sources/base-system/linux-pam/libpamc/pamc_converse.c

Source group: `group-003709-04178e32e4ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/linux-pam/libpamc/License`
- **Purpose:** Defines distribution terms for `libpamc`.
- **Important terms/config:** BSD-style 3-clause conditions, with an **alternative** option to distribute under LGPL instead.
- **Dependencies:** Legal compatibility note explicitly addresses BSD/LGPL conflict handling.
- **Integration role:** Governs how downstream distros/apps can ship `libpamc` sources/binaries.
- **Risks:** Mixing code under different assumptions can cause compliance mistakes if teams miss the “alternative LGPL” clause.
- **Study notes:** Treat this as dual-licensing guidance; confirm which mode a downstream package declares.

## `sources/base-system/linux-pam/libpamc/libpamc.h`
- **Purpose:** Internal/public header for libpamc handle/agent structures and constants.
- **Important symbols/config:**
  - `_PAMC_DEFAULT_TOP_FD` (fd-close heuristic baseline).
  - `pamc_handle_s` (global runtime state: current agent, chain, path list, blocked list).
  - `pamc_agent_s` (per-agent pipes + pid).
  - `pamc_blocked_s` (disabled agent IDs).
  - `__pamc_valid_agent_id(...)` internal validator.
  - `PAMC_SYSTEM_AGENT_PATH` (`/lib/pamc:/usr/lib/pamc`) and separator `:`.
- **Dependencies:** `security/pam_client.h`, `_pam_macros.h`, POSIX process/fs headers.
- **Integration role:** Shared contract used by `pamc_client.c`, `pamc_load.c`, `pamc_converse.c`.
- **Risks:** Exposes internal struct layout in header; ABI-sensitive if changed.
- **Study notes:** Track where `highest_fd_to_close`, `blocked_agents`, and `agent_paths` are lifecycle-managed.

## `sources/base-system/linux-pam/libpamc/libpamc.map`
- **Purpose:** Linker version script controlling exported ABI.
- **Important symbols/config:** Exports only `pamc_start`, `pamc_end`, `pamc_load`, `pamc_converse`, `pamc_disable`, `pamc_list_agents`; hides all others.
- **Dependencies:** GNU/ld version-script support (`-Wl,--version-script`).
- **Integration role:** Stabilizes public ABI surface and keeps internal helpers private.
- **Risks:** Missing a required symbol here silently breaks external linkage/use.
- **Study notes:** Keep this in sync with headers/docs when adding API.

## `sources/base-system/linux-pam/libpamc/meson.build`
- **Purpose:** Build/install definition for shared `libpamc`.
- **Important symbols/config:**
  - Sources: `pamc_client.c`, `pamc_converse.c`, `pamc_load.c`.
  - Shared lib name `pamc`, soversion-like string `0.82.1`.
  - Version script via `libpamc.map`.
  - `pkgconfig.generate(...)` metadata (`Rarely used` note).
- **Dependencies:** `libpam_internal_dep`, include dirs `libpam_inc` + local include.
- **Integration role:** Connects libpamc into linux-pam Meson build and pkg-config ecosystem.
- **Risks:** Hard dependency on linker version-script behavior; portability caveat on non-GNU linkers.
- **Study notes:** Compare `libpamc_version` vs project version (`meson.project_version()`) for packaging consistency.

## `sources/base-system/linux-pam/libpamc/pamc.pc.in`
- **Purpose:** pkg-config template for consumers.
- **Important symbols/config:** `Cflags: -I${includedir}`, `Libs: -L${libdir} -lpamc`, URL/description/version placeholders.
- **Dependencies:** Meson/autotools substitution for `@...@` variables.
- **Integration role:** External build systems discover include/lib flags for `libpamc`.
- **Risks:** `includedir` points to `@pkgconfig_includedir@`; if mis-substituted, consumers fail to compile.
- **Study notes:** Validate generated `pamc.pc` in installed prefix during packaging QA.

## `sources/base-system/linux-pam/libpamc/pamc_client.c`
- **Purpose:** Library lifecycle: initialize handle (`pamc_start`) and teardown (`pamc_end`).
- **Important symbols/config:**
  - Parses `PAMC_AGENT_PATH` env, fallback to `PAMC_SYSTEM_AGENT_PATH`.
  - Builds `agent_paths[]` and tracks `max_path`.
  - `__pamc_shutdown_agents` closes pipes, `waitpid`, scrubs IDs.
- **Dependencies:** Memory/string ops, env access, process wait/close, PAM overwrite helpers.
- **Integration role:** Entry/exit boundary for all libpamc operations.
- **Risks:**
  - `pamc_end` does not free `blocked_agents` list (memory leak).
  - `waitpid` path lacks retry on `EINTR`.
  - Trusting caller-controlled `PAMC_AGENT_PATH` can redirect agent execution.
- **Study notes:** Good example of explicit secret scrubbing (`pam_overwrite_n`) before free.

## `sources/base-system/linux-pam/libpamc/pamc_converse.c`
- **Purpose:** Core binary-prompt exchange with selected/loaded PAM client agent.
- **Important symbols/config:**
  - `__pamc_select_agent` chooses active agent from loaded chain.
  - Handles `PAM_BPC_SELECT` control to load/select agent by ID from prompt payload.
  - Full duplex pipe I/O loop with EINTR handling.
  - Distinguishes hard conversation failure vs “unknown prompt” protocol response (`PAM_BPC_FAIL`).
- **Dependencies:** `pamc_load`, agent pipe fds, PAM BP macros (`PAM_BP_SIZE`, `PAM_BP_RENEW`, etc.).
- **Integration role:** Runtime protocol bridge between application and external agent process.
- **Risks:**
  - Agent-provided reply `size` appears unchecked for sane upper bound (potential memory exhaustion).
  - Protocol trust boundary is external process; malformed frames can force failure paths repeatedly.
- **Study notes:** Behavior intentionally maps unsupported protocol actions to a valid fail-prompt, not always transport failure.

## `sources/base-system/linux-pam/libpamc/pamc_load.c`
- **Purpose:** Agent management: execute agents, disable/load logic, and discover available agents.
- **Important symbols/config:**
  - `__pamc_exec_agent`: searches `agent_paths`, sets up pipes, forks, `execle` agent with clean env.
  - `pamc_disable` / `pamc_load`: blocklist + idempotent load checks.
  - `__pamc_valid_agent_id`: format gate for IDs.
  - `pamc_list_agents`: scans directories, deduplicates/sorts via binary tree.
- **Dependencies:** `stat`, `pipe/fork/dup2/execle`, directory scanning (`opendir/readdir`), linked-list/tree memory management.
- **Integration role:** Security- and process-critical layer connecting file-system agents to runtime chain.
- **Risks:**
  - `__pamc_valid_agent_id` uses `int ch = id[i++]` inside a `for (...; ++i)` loop, effectively double-incrementing index (likely skips chars; validation bug risk).
  - TOCTOU window (`stat` then later `execle`).
  - No explicit executable/ownership checks beyond existence.
  - Counter increment in tree insertion happens even on allocation failure path, risking internal count mismatch/assert.
- **Study notes:** Child fd-closing heuristic is defensive but configurable only indirectly (`highest_fd_to_close`), with explicit comment that a better API is needed.


# Research: sources/base-system/sudo/lib/util/regress/fuzz/fuzz_sudo_conf.dict

Source group: `group-008284-88520ba4af3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/sudo/lib/util/regress/fuzz/fuzz_sudo_conf.c`

**Purpose**
- LibFuzzer entrypoint for `sudo_conf` parser/state handling.
- Feeds arbitrary bytes into a temp `sudo.conf` file, runs `sudo_conf_read(..., SUDO_CONF_ALL)`, then traverses parsed config structures to exercise code paths and catch crashes/memory bugs.

**Important symbols / configuration**
- `LLVMFuzzerTestOneInput(const uint8_t *data, size_t size)`: main fuzz target.
- `fuzz_conversation(...)`: suppresses interactive prompt handling; rejects prompt message types, allows info/error message types.
- `SUDO_FUZZ_VERBOSE` env var:
  - unset: installs `sudo_warn_set_conversation(fuzz_conversation)` to avoid noisy/interactive behavior.
  - set: leaves default conversation handling.
- `sudo_conf_read(tempfile, SUDO_CONF_ALL)`: core parser invocation.
- Uses `sudo_conf_*` accessors to touch parsed outputs:
  - Paths: `askpass`, `sesh`, `intercept`, `noexec`, `plugin_dir`.
  - Settings: `disable_coredump`, `group_source`, `max_groups`, `probe_interfaces`.
  - Plugin list via `sudo_conf_plugins()` and debug lists via `sudo_conf_debugging()` / `sudo_conf_debug_files(getprogname())`.

**Dependencies**
- Sudo util/conf internals: `<sudo_conf.h>`, `<sudo_plugin.h>`, `<sudo_util.h>`, `<sudo_fatal.h>`, `<sudo_debug.h>`.
- BSD-style queue iteration (`TAILQ_FOREACH`) over plugin/debug lists.
- POSIX file ops: `mkstemp`, `write`, `close`, `unlink`.
- Fuzzer ABI: LLVM libFuzzer `LLVMFuzzerTestOneInput`.

**Integration role**
- Lives under `lib/util/regress/fuzz`, so it is a regression/fuzz harness for the util/config subsystem.
- Validates repeated parser re-initialization behavior (`sudo_conf_clear_paths(); sudo_conf_read(...)`) within one process.
- Expands coverage beyond parse success/failure by iterating parsed containers and reading fields.

**Risks / edge cases**
- Temp file handling is mostly safe, but early return after short write does not `unlink(tempfile)` (minor temp-file leak risk during abnormal write path).
- Calls many warning/print paths (`sudo_warnx`, `fflush(stdout)`), which can reduce fuzz throughput if verbosity is enabled.
- Prompt message types intentionally unsupported in `fuzz_conversation`; if parser path ever expects prompt flow, harness will return `-1` and may miss deeper behavior.
- No explicit bounds/semantic checks in harness itself; relies on sudo internals for robust handling of malformed content.

**Study notes**
- Good example of “file-backed fuzzing” when target API needs a pathname rather than buffer input.
- The post-parse traversal pattern is intentional: it forces lazy or secondary parsing/state logic to execute.
- If extending this harness, likely high-value additions are plugin option traversal and stronger cleanup symmetry on all early-return paths.

---

### FILE: `sources/base-system/sudo/lib/util/regress/fuzz/fuzz_sudo_conf.dict`

**Purpose**
- Fuzzer dictionary for `sudo.conf` grammar hints to improve mutation quality and parser coverage.

**Important symbols / configuration**
- Keywords: `"Debug"`, `"Path"`, `"Plugin"`, `"Set"`.
- Path tokens: `"askpass"`, `"sesh"`, `"noexec"`, `"plugin_dir"`, `"devsearch"`.
- Variable tokens: `"disable_coredump"`, `"group_source"`, `"max_groups"`, `"probe_interfaces"`.

**Dependencies**
- Consumed by libFuzzer/AFL-style runs that support dictionary inputs (not used directly by C code).

**Integration role**
- Complements `fuzz_sudo_conf.c` by seeding structurally meaningful tokens, helping generate syntactically relevant `sudo.conf` lines sooner.

**Risks / gaps**
- Dictionary appears partial; harness references `intercept` path but `"intercept"` is not in dict.
- Effectiveness depends on exact parser syntax (separators/values not included), so token-only hints may still require many mutations.

**Study notes**
- Keep dictionary aligned with evolving `sudo.conf` directives to avoid coverage drift.
- Adding value fragments/enums (e.g., `adaptive/static/dynamic`, booleans, numeric examples) could further improve path discovery.


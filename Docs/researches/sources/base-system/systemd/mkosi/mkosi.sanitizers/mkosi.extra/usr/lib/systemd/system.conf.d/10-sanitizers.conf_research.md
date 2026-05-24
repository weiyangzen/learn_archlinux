# Research: sources/base-system/systemd/mkosi/mkosi.sanitizers/mkosi.extra/usr/lib/systemd/system.conf.d/10-sanitizers.conf

Source group: `group-008544-9ef5c78545d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/mkosi/mkosi.sanitizers/mkosi.extra/usr/lib/systemd/system.conf.d/10-sanitizers.conf`

### Purpose
Systemd manager drop-in that sets global sanitizer runtime environment variables for services started under PID 1 in this mkosi sanitizer image/profile. It standardizes ASan/UBSan/LSan behavior across the system for debugging and CI-style failure visibility.

### Important Symbols / Configuration
- `[Manager]` + `DefaultEnvironment=...`: injects environment vars into the systemd manager default environment.
- `ASAN_OPTIONS=...` key flags:
  - `strict_string_checks=1`
  - `detect_stack_use_after_return=1`
  - `check_initialization_order=1`
  - `strict_init_order=1`
  - `detect_invalid_pointer_pairs=2`
  - `handle_ioctl=1`
  - `print_cmdline=1`
  - `disable_coredump=0`
  - `use_madv_dontdump=1`
- `UBSAN_OPTIONS=print_stacktrace=1:print_summary=1:halt_on_error=1`
- `LSAN_OPTIONS=suppressions=/usr/lib/systemd/leak-sanitizer-suppressions`

### Dependencies
- Requires binaries/libraries built with sanitizer instrumentation to have effect.
- Relies on systemd manager config drop-in loading semantics (`system.conf.d`).
- Depends on presence of suppression file:
  - `/usr/lib/systemd/leak-sanitizer-suppressions`

### Integration Role
- Part of mkosi sanitizer-specific overlay (`mkosi.sanitizers/mkosi.extra`), indicating this is image/profile-scoped rather than general production config.
- Centralizes sanitizer policy at service manager level instead of per-unit duplication.
- Encourages fail-fast (`halt_on_error=1`) and rich diagnostics (`print_stacktrace`, `print_cmdline`) for system components.

### Risks / Caveats
- Global `DefaultEnvironment` can affect all managed services, including non-target ones, potentially increasing noise/perf overhead.
- `halt_on_error=1` may cause abrupt service termination; useful for testing, risky for uptime if reused outside test images.
- Missing/incorrect LSan suppressions path can produce excess leak reports or runtime warnings.
- Sanitizer options may evolve; stale flags can break or be ignored depending on compiler runtime version.

### Study Notes
- Verify how this drop-in is activated in mkosi build variants (which profiles include `mkosi.sanitizers`).
- Cross-check any unit-level `Environment=` overrides that may conflict.
- Compare with upstream systemd sanitizer docs/build scripts to confirm intended diagnostic strictness and current flag compatibility.


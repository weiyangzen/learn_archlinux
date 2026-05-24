# Research: sources/desktop/glib/glib/gnulib/gl_cv_func_printf_enomem/meson.build

Source group: `group-009868-cfb6ac23ef3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/glib/gnulib/gl_cv_func_printf_enomem/meson.build`

### Purpose
Build-time feature probe for `gl_cv_func_printf_enomem`: checks whether host `printf`-family behavior under memory pressure is safe (returns `ENOMEM`/error) instead of crashing.

### Important symbols / configuration
- `printf_enomem_test`: embedded C test program.
- `gl_cv_func_printf_enomem`: final boolean capability result.
- `meson.can_run_host_binaries()`: gates runtime probing (native vs cross/non-runnable builds).
- `cc.run(...)`: compiles/runs probe named `"printf survives out-of-memory conditions"`.

Test behavior:
- Calls `nocrash_init()` (expected helper from probe harness).
- Tightens resource limits to ~5,000,000 bytes where applicable:
  - `RLIMIT_DATA` (BSD-like malloc limit),
  - `RLIMIT_AS` (Linux virtual memory),
  - `RLIMIT_STACK` (stack allocations).
- Executes `printf("%.5000000f", 1.0)`.
- Success if:
  - exact length `5000002`, or
  - failure with `ret < 0 && errno == ENOMEM`.
- Exit `77` on unsupported/failed limit setup paths (treated as probe failure by return-code check).

### Dependencies
- C/POSIX headers: `stdio.h`, `sys/types.h`, `sys/time.h`, `sys/resource.h`, `errno.h`.
- Runtime availability of `getrlimit` / `setrlimit`.
- Meson compiler object `cc` and host system string `host_system`.
- External helper symbol `nocrash_init()` from gnulib test infrastructure.

### Integration role
Feeds gnulib/GLib portability decisions: whether platform `printf` is considered robust under OOM.  
If runtime test cannot execute, falls back to conservative default (`false`) with explicit allowlist forcing `true` for: `linux`, `solaris`, `sunos`, `aix`, `irix`, `beos`, `haiku`.

### Risks / caveats
- Cross-build heuristic can misclassify non-listed OSes due to inability to run test binaries.
- `nocrash_init()` is implicit; missing harness wiring would break probe compilation.
- Hardcoded 5 MB cap and huge format width may behave differently across libc/ulimit/container environments.
- Exit `77` handling is indirect; current logic only checks `returncode()==0`, so skips/indeterminate runs become `false`.

### Study notes
- This is a Meson-port of a classic gnulib autoconf-style runtime probe.
- Key semantic: “survives OOM” includes both successful large-format output and graceful `ENOMEM` failure.
- The OS fallback list reflects historical libc behavior assumptions rather than measured result in current build.


# Research: sources/base-system/systemd/mkosi/mkosi.sanitizers/mkosi.postinst

Source group: `group-008541-b25d196001d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/mkosi/mkosi.sanitizers/mkosi.conf`

**Purpose**
- Activates sanitizer-specific mkosi behavior only when `SANITIZERS` env var is set and non-empty.
- Injects ASan/UBSan/LSan runtime options at image build time and kernel boot time for systemd sanitizer images.

**Important symbols / configuration**
- `[Match]`
  - `Environment=SANITIZERS`
  - `Environment=!SANITIZERS=` (guards against empty value)
- `[Build]`
  - `Environment=ASAN_OPTIONS=verify_asan_link_order=0:intercept_tls_get_addr=0`
  - Comments document two compatibility workarounds, including CentOS Stream 9 leak-sanitizer issue.
- `[Content] KernelCommandLine=...`
  - Adds boot-time `ASAN_OPTIONS`, `UBSAN_OPTIONS`, `LSAN_OPTIONS`.
  - Explicit note that this must stay in sync with `mkosi.extra/usr/lib/systemd/system.conf.d/10-sanitizers.conf`.
  - Rationale: avoid kernel cmdline size issues from `systemd.setenv`; avoid `ManagerEnvironment=` because PID1 needs vars as early as possible.

**Dependencies**
- mkosi config parser and section semantics (`Match`, `Build`, `Content`).
- Kernel command-line propagation into early userspace/systemd PID1.
- Sanitizer runtimes honoring `ASAN_OPTIONS` / `UBSAN_OPTIONS` / `LSAN_OPTIONS`.

**Integration role**
- Central policy file for sanitizer behavior in mkosi-built images.
- Bridges build-time and boot-time sanitizer config so the resulting image runs with strict sanitizer diagnostics.

**Risks**
- Drift risk with the referenced `10-sanitizers.conf` file (explicitly called out in comments).
- Long kernel command lines can hit size limits if options expand.
- `intercept_tls_get_addr=0` is a temporary compatibility knob; if left too long it may mask issues.

**Study notes**
- Verify where `SANITIZERS` is set in CI/build scripts.
- Trace precedence between build-time `ASAN_OPTIONS` and boot-time `ASAN_OPTIONS`.
- Check when CentOS Stream 9 support is removed so the TODO can be resolved.

---

## `sources/base-system/systemd/mkosi/mkosi.sanitizers/mkosi.postinst`

**Purpose**
- Post-install hook that adapts a sanitizer image for runtime stability/performance:
  - Relaxes incompatible systemd unit hardening limits.
  - Ensures ASan runtime DSO is available/preloaded.
  - Wraps many external binaries to run under controlled ASan settings.
  - Disables expensive default operation (`systemd-hwdb-update.service`).

**Important symbols / configuration**
- `LIBSYSTEMD=...` resolved via `mkosi-chroot ldconfig -p`.
- Early exit if `libsystemd.so.0` missing in buildroot.
- Unit override generation (`sanitizer-compat.conf`) clears:
  - `MemoryDenyWriteExecute`, `MemoryMax`, `MemoryHigh`, `MemorySwapMax`, `SystemCallFilter`.
- ASan DSO detection:
  - Prefer `libasan.so`; fallback `libclang_rt.asan`; hard-fail if missing/not found.
- `wrap=(...)` large executable list (system tools + test helpers).
- Wrapper script behavior per binary:
  - `LD_PRELOAD="$ASAN_RT_PATH"`.
  - `ASAN_OPTIONS=detect_leaks=$enable_lsan:quarantine_size_mb=0:malloc_context_size=0`.
  - `exec -a "$0" -- "${target}.orig" "$@"`.
- Emits `/usr/lib/systemd/systemd-asan-env`:
  - `LD_PRELOAD=$ASAN_RT_PATH`
  - `LSAN_OPTIONS=detect_leaks=0`

**Dependencies**
- mkosi helper commands: `mkosi-chroot`.
- Host tools in script: `ldconfig`, `grep`, `sed`, `ldd`, `cut`, `find`, `systemctl`, `bash`.
- Buildroot layout and service unit locations under `etc` / `usr/lib`.
- ASan shared runtime presence and correct runtime linker path.

**Integration role**
- Converts a raw sanitizer-built rootfs into a usable test/runtime environment.
- Standardizes sanitizer execution for non-systemd binaries invoked during systemd test coverage.
- Reduces noise and overhead from leaks/hardening incompatibilities so sanitizer focus remains on relevant targets.

**Risks**
- Wrapper replacement is invasive (`mv binary -> .orig`); packaging updates or integrity tooling may break assumptions.
- Broad disabling of memory/syscall protections may hide real issues unrelated to sanitizer compatibility.
- Parsing `ldd` output is brittle across distros/toolchain variants.
- Large hardcoded wrap list can drift as test/runtime dependencies change.
- Leak detection mostly disabled for wrapped externals; potential false sense of cleanliness.

**Study notes**
- Identify who consumes `/usr/lib/systemd/systemd-asan-env` and how it is loaded.
- Audit whether wrapper list matches currently used binaries in CI tests.
- Confirm if any services rely on the removed `SystemCallFilter`/memory limits for behavior under test.
- Revisit clang/gcc ASan runtime handling (`-shared-libasan`) in toolchain configs.


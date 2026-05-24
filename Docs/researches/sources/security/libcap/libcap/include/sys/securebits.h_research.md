# Research: sources/security/libcap/libcap/include/sys/securebits.h

Source group: `group-026769-3beb9c1aa933`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/libcap/libcap/include/sys/.gitignore`
- **Purpose:** Excludes `psx_syscall.h` from version control in this public include directory.
- **Important symbols/config:** Single ignore rule: `psx_syscall.h` (likely generated during build/config).
- **Dependencies:** Indirectly tied to build tooling that creates the header.
- **Integration role:** Keeps generated artifacts out of source control while allowing local/generated include flows.
- **Risks:** If generation fails, includes that expect `psx_syscall.h` can break; if manually committed elsewhere, reproducibility/noise issues.
- **Study notes:** Trace where `psx_syscall.h` is produced/consumed in build scripts and `psx` support code.

### `sources/security/libcap/libcap/include/sys/capability.h`
- **Purpose:** Main libcap public API header for userspace capability manipulation on Linux.
- **Important symbols/config:**
  - Version macros: `LIBCAP_MAJOR 2`, `LIBCAP_MINOR 78`.
  - Core opaque handles: `cap_t`, `cap_iab_t`, `cap_launch_t`.
  - Capability identifiers/state enums: `cap_value_t`, `cap_flag_t`, `cap_flag_value_t`, `cap_iab_vector_t`.
  - Mode constants: `CAP_MODE_*` (`NOPRIV`, `PURE1E`, `HYBRID`, etc.).
  - Diff helpers: `CAP_DIFFERS`, `CAP_IAB_DIFFERS`.
  - Support probes: `CAP_IS_SUPPORTED(cap)`, `CAP_AMBIENT_SUPPORTED()`.
  - Global/runtime knobs: `cap_proc_root()`, `cap_set_syscall()`.
- **Dependencies:** `sys/types.h`, `stdint.h`, Linux UAPI `<linux/capability.h>`; relies on kernel capability model and prctl/syscall semantics.
- **Integration role:** Defines the boundary between applications and libcap for:
  - In-memory capability objects (`cap_init`, `cap_set_flag`, compare/copy/text conversion).
  - File/process/pid capability I/O (`cap_get_file`, `cap_set_proc`, etc.).
  - Bounding/ambient sets and securebits-related process security state.
  - Launcher abstraction (`cap_new_launcher`, `cap_launch`) for exec-time privilege setup.
- **Risks:**
  - **Thread-safety/ownership:** `cap_proc_root()` is global and explicitly unsafe to write concurrently; returned memory requires `cap_free()`.
  - **Kernel drift:** New kernel capability bits can outpace library knowledge (`cap_max_bits()` note).
  - **Model complexity:** Ambient/permitted/inheritable/bounding interactions are easy to misuse.
  - **Legacy APIs:** `capgetp`/`capsetp` are deprecated/limited; accidental use can cause behavioral issues.
  - **Portability:** Linux-specific header and behavior; not portable POSIX capability API.
- **Study notes:** Header is organized by implementation file comments (`libcap/cap_*.c`), which is a good map for deeper source tracing.

### `sources/security/libcap/libcap/include/sys/securebits.h`
- **Purpose:** Thin public wrapper exposing Linux securebits definitions under `sys/` include namespace.
- **Important symbols/config:** No new API symbols; forwards kernel securebits constants/macros from `<linux/securebits.h>`.
- **Dependencies:** Linux UAPI securebits header; defines `__user` if missing for compatibility.
- **Integration role:** Companion include for code using libcap securebits operations (e.g., alongside `cap_get_secbits` / `cap_set_secbits` declared in `capability.h`).
- **Risks:** Behavior and constant availability depend on kernel headers/version compatibility.
- **Study notes:** Keep aligned with kernel header versions used at build time; check callers for assumptions about specific securebits flags.


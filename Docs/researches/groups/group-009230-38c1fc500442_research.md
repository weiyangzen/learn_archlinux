## FILE: `sources/base-system/util-linux/Documentation/releases/v2.39-ReleaseNotes`

- **Purpose:** Canonical changelog for util-linux 2.39, with strong focus on mount/libmount internals, new utilities, and broad hardening/testing work.
- **Important symbols/configuration:**
  - Build/config toggles: `--disable-libmount-mountfd-support`, removal of `--enable-libmount-support-mtab`.
  - New mount options/features: `X-mount.idmap=`, `rootcontext=@target`, `X-mount.{owner,group,mode}=`, `X-mount.auto-fstypes`, recursive VFS flag syntax (`ro=recursive`), `--onlyonce`.
  - New commands: `blkpr`, `pipesz`, `waitpid`; behavior updates in `renice --relative` and POSIX `-n`.
  - libmount internals heavily moved to `optlist` + hook-based processing; `/etc/mtab` writable path removed.
- **Dependencies & interfaces:**
  - New FD-based kernel mount API with fallback to legacy `mount(2)`.
  - `statx(AT_STATX_DONT_SYNC|AT_NO_AUTOMOUNT)` usage to reduce automount/network side effects.
  - Kernel/filesystem edge handling (notably btrfs+SELinux `context=` fallback).
  - Large `/proc` and `/proc/net/*` integration expansion in `lsfd`.
- **Integration role:** Transition release that modernizes util-linux’s mount stack while preserving compatibility paths; high relevance for distro maintainers, kernel-version compatibility matrices, and CLI behavior expectations.
- **Risks:**
  - High regression surface in libmount due to architecture rewrite (new API + hooks + optlist).
  - Behavior changes around autofs handling, mount option parsing/order, and cooked vs raw output columns (`lsfd`).
  - Script compatibility risk from new/renamed output columns/options.
- **Study notes:**
  - Prioritize deep read of `libmount` and `lsfd` sections.
  - Treat this as the “API transition baseline” before 2.40/2.41.
  - For downstream packaging/tests, watch kernel feature-detection fallbacks and SELinux-specific paths.

---

## FILE: `sources/base-system/util-linux/Documentation/releases/v2.40-ReleaseNotes`

- **Purpose:** Consolidates 2.40 changes, introducing new user-facing tools and major data/filter pipeline improvements via libsmartcols.
- **Important symbols/configuration:**
  - `LIBMOUNT_FORCE_MOUNT2={always,never,auto}` to control new-vs-legacy mount syscall path.
  - New components: `liblastlog2`, `pam_lastlog2`, `lastlog2`, plus new commands `lsclocks`, `enosys`, `exch`, `setpgid`.
  - libsmartcols adds filter/counter model (`scols-filter(5)`), integrated into `lsblk`/`lsfd`.
  - Build knobs include `--disable-exch`, `--disable-waitpid`.
- **Dependencies & interfaces:**
  - `liblastlog2` depends on SQLite3; migrates away from sparse traditional lastlog behavior and improves Y2038 safety.
  - `enosys` is seccomp/BPF-oriented and architecture-aware.
  - Continued dependence on mount API feature detection (`mount_setattr`, `statx`, `linux/mount.h` checks).
- **Integration role:** Feature expansion release that adds observability/query power (filters/counters), modern login accounting, and syscall testing/control tooling.
- **Risks:**
  - Operational drift if tooling expects old lastlog semantics or fixed file locations.
  - Filter/counter features can alter output expectations/perf profiles; scripts may need updates.
  - Seccomp/arch variance can produce partial feature availability (notably `enosys`/`waitpid` build/runtime conditions).
- **Study notes:**
  - Track `libsmartcols` as a cross-cutting dependency for newer CLI behavior.
  - For auth stacks, review `liblastlog2`/`pam_lastlog2` adoption impact.
  - Compare with 2.39 to see mount-path control becoming explicitly operator-configurable.

---

## FILE: `sources/base-system/util-linux/Documentation/releases/v2.41-ReleaseNotes`

- **Purpose:** Documents 2.41, emphasizing mount-query evolution (`statmount/listmount`), UUID standard updates (RFC9562), richer namespace/socket visibility, and many hardening fixes.
- **Important symbols/configuration:**
  - libmount: experimental `statmount()`/`listmount()` support; `findmnt --kernel=listmount`; `X-mount.nocanonicalize[=source|target]`, `X-mount.noloop`, `ro[=vfs,fs]`.
  - New/extended CLI: `--hyperlink` in `findmnt/lsblk/lsfd`; `findmnt --id/--uniq-id`; `flock --fcntl`; `sfdisk --discard-free`; fdisk `T`.
  - libuuid/uuid tools: RFC9562 support (v6/v7 ecosystem changes).
  - `lsfd` gains pidfs + AF_VSOCK support; `lsns` gains `--filter`.
- **Dependencies & interfaces:**
  - Stronger coupling to newer kernel syscall/ioctl surfaces (`listmount/statmount`, pidfd/ns ioctls, socket diagnostics).
  - Build-system growth (Meson/autotools options, conditional feature builds, translated manpage support).
  - Continued seccomp-related conditionalization for tools like `enosys`/`setpriv`.
- **Integration role:** Stabilization + capability expansion release, especially for modern kernels and richer inspection workflows; important for distros balancing old/new kernel support.
- **Risks:**
  - Experimental kernel API paths can diverge by kernel version/config; fallback quality is critical.
  - Output/schema changes (hyperlinks, new columns/types/options) can break automation assumptions.
  - Security-sensitive areas changed (e.g., `wall` CVE fix, env handling in login/su); requires downstream validation.
- **Study notes:**
  - Read alongside 2.40 to trace mount-monitoring evolution into mount-ID/listmount workflows.
  - For tooling consumers, audit parsers for hyperlink-aware output and new `lsfd/lsns` columns/filters.
  - For packaging, pay attention to feature-gated builds and dependency checks (seccomp, sqlite3, pthread, Linux headers).

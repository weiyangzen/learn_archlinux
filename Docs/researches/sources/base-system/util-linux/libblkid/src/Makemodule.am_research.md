# Research: sources/base-system/util-linux/libblkid/src/Makemodule.am

Source group: `group-009244-e85d92295462`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/libblkid/src/.gitignore`
- **Purpose:** Keeps generated public header `blkid.h` out of source control.
- **Important symbols/config:** Single ignore entry: `blkid.h`.
- **Integration role:** Matches build flow where `blkid.h` is generated from `blkid.h.in` into builddir.
- **Risks:** If generation fails, consumers may miss header while VCS still appears clean.
- **Study notes:** Confirms this directory mixes source templates and generated artifacts.

---

### FILE: `sources/base-system/util-linux/libblkid/src/Makemodule.am`
- **Purpose:** Automake module definition for building/installing `libblkid`.
- **Important symbols/config:**
  - `nodist_blkidinc_HEADERS = libblkid/src/blkid.h` (generated header install).
  - `libblkid_la_SOURCES` includes core, partitions, superblocks, topology sources.
  - Conditional blocks: `if LINUX` topology backends; `if HAVE_ECONF` add `$(ECONF_LIBS)`.
  - Symbol version script wiring via `libblkid/src/libblkid.sym` when `HAVE_VSCRIPT`.
  - Test/fuzz targets under `BUILD_LIBBLKID_TESTS` and `FUZZING_ENGINE`.
  - Install hook moves shared object from `usrlib_execdir` to `libdir` if needed.
- **Dependencies:** `libcommon.la`, optional `libeconf`, optional fuzzing engine libs, pthread for fuzz target.
- **Integration role:** Central build manifest tying ABI policy, source coverage, test binaries, and install layout.
- **Risks:** Build feature matrix is large; conditional paths can hide regressions (e.g., non-Linux, no-econf, no-vscript).
- **Study notes:** Use this file first to map subsystem boundaries and optional build-time behavior.

---

### FILE: `sources/base-system/util-linux/libblkid/src/blkid.h.in`
- **Purpose:** Public API template for libblkid; converted to installed `blkid.h`.
- **Important symbols/config:**
  - Version/date macros (`LIBBLKID_*`), compatibility aliases (`BLKID_VERSION`, `BLKID_DATE`).
  - Opaque handles (`blkid_cache`, `blkid_dev`, `blkid_probe`, etc.).
  - Public flags: device lookup (`BLKID_DEV_*`), probing controls (`BLKID_SUBLKS_*`, `BLKID_PARTS_*`, filters), result codes (`BLKID_PROBE_*`), usage flags (`BLKID_USAGE_*`).
  - API groups: cache/dev/tag iteration, devno helpers, evaluate, low-level probe, topology, partition introspection, wipe/step-back.
  - Deprecated compatibility APIs guarded by `BLKID_DISABLE_DEPRECATED`.
- **Dependencies:** C std types; generated substitution tokens from build system.
- **Integration role:** Contract boundary for downstream consumers and ABI surface later constrained by `libblkid.sym`.
- **Risks:** Large API surface with mixed old/new semantics; callers must interpret return codes carefully (`NONE`, `ERROR`, `AMBIGUOUS`).
- **Study notes:** Map functions to implementation files via section comments (`/* probe.c */`, etc.) for fast navigation.

---

### FILE: `sources/base-system/util-linux/libblkid/src/blkidP.h`
- **Purpose:** Internal header defining private structs, flags, helpers, and cross-file internals.
- **Important symbols/config:**
  - Core internals: `blkid_struct_dev`, `blkid_struct_tag`, `blkid_struct_cache`, `blkid_struct_probe`.
  - Chain/prober architecture: `blkid_chain`, `blkid_chaindrv`, `blkid_idinfo`, `blkid_idmag`, `BLKID_CHAIN_*`.
  - Private flags (`BLKID_FL_*`, `BLKID_PROBE_FL_*`), cache defaults (`BLKID_CONFIG_FILE`, cache paths), timing constants (`BLKID_PROBE_MIN`, `BLKID_PROBE_INTERVAL`), debug mask constants.
  - Internal function prototypes for probe buffer/value/filter/hint handling and cache/tag/dev internals.
  - Bitmap macros for probe filters.
- **Dependencies:** util-linux internal headers (`c.h`, `bitops.h`, `blkdev.h`, `debug.h`, `list.h`, etc.).
- **Integration role:** Shared internal ABI across most `src/*.c`; effectively the core library implementation schema.
- **Risks:** Tight coupling; structural changes ripple across many files. Misuse of list/memory ownership can corrupt cache/probe state.
- **Study notes:** Treat this as the “data model” document before reading functional files.

---

### FILE: `sources/base-system/util-linux/libblkid/src/cache.c`
- **Purpose:** Cache object lifecycle (`blkid_get_cache`, `blkid_put_cache`) and cache GC.
- **Important symbols/config:**
  - Default cache path decision: `/run/blkid/blkid.tab` fallback to `/etc/blkid.tab`.
  - `blkid_get_cache_filename()` precedence: `BLKID_FILE` env > config > defaults.
  - `blkid_gc_cache()` removes missing devices and empty loop devices (Linux).
- **Dependencies:** `blkidP.h`, env helpers, loop device helpers.
- **Integration role:** Entry point for high-level API usage; owns cache struct initialization/read and final flush/free.
- **Risks:** GC uses `stat`/loop probing; stale or transient device states can prune entries.
- **Study notes:** Cache filename selection and lifecycle are key to understanding behavior differences between privileged/unprivileged callers.

---

### FILE: `sources/base-system/util-linux/libblkid/src/config.c`
- **Purpose:** Parse/load `blkid.conf` into `blkid_config`.
- **Important symbols/config:**
  - Parsed keys: `SEND_UEVENT`, `CACHE_FILE`, `EVALUATE`.
  - Evaluation methods enumerated as `BLKID_EVAL_UDEV`, `BLKID_EVAL_SCAN`.
  - Dual implementation: manual parser when no libeconf; libeconf path when enabled.
  - Defaults if missing: evaluation order `udev,scan`; cache file `BLKID_CACHE_FILE`; `uevent=TRUE`.
- **Dependencies:** optional `libeconf`, env safe getter, util-linux ctype helpers.
- **Integration role:** Governs top-level tag/spec resolution behavior and cache location policy.
- **Risks:** Parse errors cause config rejection; default fallback can mask config deployment mistakes.
- **Study notes:** Critical for diagnosing why lookups prefer `/dev/disk/by-*` vs full scan.

---

### FILE: `sources/base-system/util-linux/libblkid/src/dev.c`
- **Purpose:** Device object allocation/free and cache iteration APIs.
- **Important symbols/config:**
  - `blkid_new_dev`, `blkid_free_dev`, `blkid_dev_devname`.
  - Public iterators: `blkid_dev_iterate_begin`, `blkid_dev_set_search`, `blkid_dev_next`, `blkid_dev_iterate_end`.
  - Iterator integrity via `DEV_ITERATE_MAGIC`.
- **Dependencies:** internal lists/tags via `blkidP.h`.
- **Integration role:** Provides stable high-level traversal/search primitives over cache device list.
- **Risks:** Iteration state invalid if cache mutated concurrently by caller patterns; no locking.
- **Study notes:** `bid_xname` preserves caller-facing path (possibly symlink) even when canonical path is stored.

---

### FILE: `sources/base-system/util-linux/libblkid/src/devname.c`
- **Purpose:** Device discovery, cache insertion, and system-wide probing orchestration.
- **Important symbols/config:**
  - `blkid_get_dev()` path/canonical lookup + optional create/verify.
  - Probing pipeline: LVM proc scan, UBI scan, sysfs block scan.
  - `probe_one()` resolves devno to path, handles dm naming and priority assignment.
  - Public APIs: `blkid_probe_all`, `blkid_probe_all_new`, `blkid_probe_all_removable`.
  - Probe interval throttle (`BLKID_PROBE_INTERVAL`) and probed flag usage.
- **Dependencies:** sysfs/path/file helper modules, canonicalization, devno helpers, verification.
- **Integration role:** Main population path for cache from live system topology.
- **Risks:** Platform-/filesystem-specific assumptions (`/sys`, `/proc/lvm`, dm holders) can affect completeness or behavior on unusual systems.
- **Study notes:** Priority rules (`DM`, `MD`, `LVM`, `UBI`) influence which device is returned on tag collisions.

---

### FILE: `sources/base-system/util-linux/libblkid/src/devno.c`
- **Purpose:** Map device numbers to device paths and whole-disk identities.
- **Important symbols/config:**
  - `blkid_devno_to_devname()` (sysfs-first, fallback recursive directory scan).
  - `blkid__scan_dir()` BFS-like directory traversal helper.
  - `blkid_devno_to_wholedisk()` delegates to sysfs helper.
  - `blkid_driver_has_major()` checks major number association in `/proc/devices`.
- **Dependencies:** sysfs/path helpers, directory/stat APIs.
- **Integration role:** Bridges low-level dev_t identity with user-visible node paths; used broadly by probing logic.
- **Risks:** Recursive scanning fallback can be slow and environment-dependent.
- **Study notes:** Good reference for legacy compatibility path when sysfs mapping is unavailable.

---

### FILE: `sources/base-system/util-linux/libblkid/src/encode.c`
- **Purpose:** String sanitation/encoding compatible with udev-style naming.
- **Important symbols/config:**
  - UTF-8 validation helpers and whitelist logic.
  - `blkid_encode_string()` escapes unsafe bytes as `\xNN`.
  - `blkid_safe_string()` normalizes whitespace and replaces unsafe chars with `_`, while allowing valid UTF-8.
- **Dependencies:** internal string utilities (`strutils.h`).
- **Integration role:** Used when constructing `/dev/disk/by-*` lookup paths and safe token strings.
- **Risks:** Boundary handling depends on caller-provided output buffer size; truncation returns error.
- **Study notes:** Distinguishes “escape for identity” vs “safe printable normalization.”

---

### FILE: `sources/base-system/util-linux/libblkid/src/evaluate.c`
- **Purpose:** Very high-level LABEL/UUID/PART* spec resolution API.
- **Important symbols/config:**
  - `blkid_evaluate_tag()`, `blkid_evaluate_spec()`.
  - Method implementations: `evaluate_by_udev()` and `evaluate_by_scan()` with configurable ordering from config.
  - `blkid_send_uevent()` can trigger `change` event for stale links.
- **Dependencies:** config loader, cache APIs, canonicalization, encode helpers, path constants.
- **Integration role:** User-facing convenience layer for robust tag->device resolution across systems.
- **Risks:** Behavior can vary significantly by config and permissions; udev link verification path is compile-time optional.
- **Study notes:** Important for understanding `findmnt`/mount-like consumer behavior when translating tags.

---

### FILE: `sources/base-system/util-linux/libblkid/src/fuzz.c`
- **Purpose:** Fuzz harness and sample driver for probing logic.
- **Important symbols/config:**
  - `LLVMFuzzerTestOneInput()` writes input to temp file and safeprobes it.
  - Enables partitions and superblocks with broad flags including `BLKID_SUBLKS_BADCSUM`.
  - `main()` compiled when not `FUZZ_TARGET` for sample/manual corpus runs.
- **Dependencies:** `fuzz.h`, `blkidP.h`, temp-file/syscall APIs.
- **Integration role:** Security/robustness test entrypoint used by fuzzing build targets in `Makemodule.am`.
- **Risks:** Uses `/tmp` temp file workflow; harness-side `err(EXIT_FAILURE, ...)` aborts on setup failures.
- **Study notes:** Exercises parser/prober path through file-backed probes, not only real block devices.

---

### FILE: `sources/base-system/util-linux/libblkid/src/getsize.c`
- **Purpose:** Thin wrapper to obtain device/file size.
- **Important symbols/config:** `blkid_get_dev_size(int fd)` delegates to `blkdev_get_size`.
- **Dependencies:** internal block-device helper APIs.
- **Integration role:** Public helper used by consumers needing size without full prober setup.
- **Risks:** Returns `0` on failure, which can be ambiguous with true zero-length files.
- **Study notes:** Minimal file; mostly API surface continuity.

---

### FILE: `sources/base-system/util-linux/libblkid/src/init.c`
- **Purpose:** Debug subsystem initialization for libblkid.
- **Important symbols/config:**
  - Debug mask definitions/names (`BLKID_DEBUG_*` domains).
  - `blkid_init_debug(mask)` reads env `LIBBLKID_DEBUG` when mask unspecified.
  - Constructor `blkid_init_default_debug()` auto-initializes at library load.
- **Dependencies:** util-linux debug framework macros and version API.
- **Integration role:** Cross-cutting observability for all modules.
- **Risks:** One-time init semantics (`if (libblkid_debug_mask) return`) prevents later runtime reconfiguration.
- **Study notes:** Debug domains map directly to module clusters (cache, probe, devname, etc.).

---

### FILE: `sources/base-system/util-linux/libblkid/src/libblkid.sym`
- **Purpose:** ELF symbol version script for ABI compatibility control.
- **Important symbols/config:**
  - Version blocks from `BLKID_1.0` through `BLKID_2_40`.
  - Explicit exported symbol lists by util-linux release epoch.
  - `local: *;` hides non-exported internals.
- **Dependencies:** Linker support and build-time `HAVE_VSCRIPT` integration.
- **Integration role:** Ensures runtime symbol compatibility while SONAME remains stable.
- **Risks:** Missing symbol entries can silently break downstream linking/runtime expectations for new APIs.
- **Study notes:** Cross-check against `blkid.h.in` to identify public-but-not-exported mismatches.

---

### FILE: `sources/base-system/util-linux/libblkid/src/probe.c`
- **Purpose:** Core low-level probing engine (device setup, chain execution, buffers, values, wipe).
- **Important symbols/config:**
  - Probe lifecycle: `blkid_new_probe`, `blkid_new_probe_from_filename`, `blkid_free_probe`, clone support.
  - Device assignment/config: `blkid_probe_set_device`, dimension/sector APIs, whole-disk helpers.
  - Chain execution APIs: `blkid_do_probe`, `blkid_do_safeprobe`, `blkid_do_fullprobe`.
  - Buffer cache and range hiding: `blkid_probe_get_buffer`, `_direct`, `reset_buffers`, `hide_range`.
  - Result model: NAME=value list (`blkid_prval`), set/get/lookup helpers.
  - Signature wiping: `blkid_do_wipe`, `blkid_wipe_all`, `blkid_probe_step_back`.
  - Hint system: `blkid_probe_set_hint`, reset/get.
- **Dependencies:** chain drivers (`superblocks_drv`, `topology_drv`, `partitions_drv`), sysfs/blkdev/all-io/fileutils/list utilities, optional Linux-specific ioctls.
- **Integration role:** Central execution engine consumed by verify, evaluate, fuzz, and higher-level cache flows.
- **Risks:** Complex state machine (current chain index, filters, modified buffers, clones); mistakes can cause subtle false positives/negatives.
- **Study notes:** Read in tandem with `blkidP.h` chain structures and chain-specific driver files for full behavior.

---

### FILE: `sources/base-system/util-linux/libblkid/src/read.c`
- **Purpose:** Parse on-disk blkid cache file into in-memory cache/device/tag structures.
- **Important symbols/config:**
  - Line parser for `<device ...>path</device>` entries.
  - Tag parsing supports quoted values and escaped quotes.
  - Recognized device-level tags (`DEVNO`, `PRI`, `TIME`) and generic pass-through to `blkid_set_tag`.
  - Reload optimization using file mtime and changed flag.
- **Dependencies:** cache/dev/tag internals via `blkidP.h`.
- **Integration role:** Persistence read path paired with `save.c`.
- **Risks:** Tolerates malformed lines by skipping; corrupted cache may degrade completeness rather than fail hard.
- **Study notes:** File format is custom lightweight XML-like, not a full XML parser.

---

### FILE: `sources/base-system/util-linux/libblkid/src/resolve.c`
- **Purpose:** Resolve tags and token expressions to device names; query tag value on a device.
- **Important symbols/config:**
  - `blkid_get_tag_value(cache, tagname, devname)`.
  - `blkid_get_devname(cache, token, value)` with `NAME=value` parsing fallback.
  - Auto-cache creation/destruction when caller passes `NULL` cache.
- **Dependencies:** cache/dev/tag APIs and tag parser.
- **Integration role:** Mid-level resolution helpers used by higher-level evaluation paths.
- **Risks:** Resolution quality depends on cache freshness and verification paths.
- **Study notes:** Distinct from `evaluate.c`: this file is cache-centric, while evaluate adds udev/config strategy.

---

### FILE: `sources/base-system/util-linux/libblkid/src/save.c`
- **Purpose:** Serialize in-memory cache back to disk safely.
- **Important symbols/config:**
  - `blkid_flush_cache()` writes only when changed and non-empty.
  - Temp-file strategy (`filename-XXXXXX`) + rename swap for regular files.
  - Runtime dir auto-create for `/run/blkid`.
  - Skips devices without `TYPE` and removable entries.
  - Quoted value writer escapes `"` and `\`.
- **Dependencies:** closestream, fileutils, cache internals.
- **Integration role:** Persistence write path paired with `read.c`.
- **Risks:** Non-writable cache path silently degrades to no-op success-like behavior (`ret=0` cases).
- **Study notes:** Backup link creation (`.old`) exists before rename when possible.

---

### FILE: `sources/base-system/util-linux/libblkid/src/tag.c`
- **Purpose:** Tag object lifecycle, tag parsing, tag iteration, and cache lookup by tag.
- **Important symbols/config:**
  - CRUD-like internals: `blkid_new_tag`, `blkid_free_tag`, `blkid_set_tag`, `blkid_find_tag_dev`.
  - Public iterators: `blkid_tag_iterate_begin/next/end`.
  - Resolver core: `blkid_find_dev_with_tag()` with priority selection and probe fallback (`probe_all_new`, then `probe_all`).
  - `blkid_parse_tag_string()` for `NAME=value`.
- **Dependencies:** device/cache internals and probing functions.
- **Integration role:** Core tag index mechanism (`bic_tags` + per-name linked lists) enabling fast reverse lookups.
- **Risks:** Shared ownership of tag names/values and cache head tags is subtle; memory/list integrity is critical.
- **Study notes:** Priority-based conflict resolution is implemented here, not in resolve/evaluate wrappers.

---

### FILE: `sources/base-system/util-linux/libblkid/src/verify.c`
- **Purpose:** Revalidate cached device metadata against on-disk reality.
- **Important symbols/config:**
  - `blkid_verify(cache, dev)` checks staleness via timestamps and `BLKID_PROBE_MIN`.
  - Uses shared cache probe object for efficiency.
  - Rebuilds tags from fresh probe (`blkid_probe_to_tags`) including partition-derived `PARTUUID/PARTLABEL`.
  - Handles permission-denied/open errors by returning unverified cached data in specific cases.
- **Dependencies:** low-level probe APIs, sysfs private-DM detection, tag iteration/set APIs.
- **Integration role:** Trust boundary between stale cache and authoritative probing.
- **Risks:** Mixed fallback semantics (keep stale data on access errors, drop device on other failures) can surprise callers.
- **Study notes:** Important for long-running processes relying on cache validity over time.

---

### FILE: `sources/base-system/util-linux/libblkid/src/version.c`
- **Purpose:** Library release-version reporting utilities.
- **Important symbols/config:**
  - Static values from generated macros: `LIBBLKID_VERSION`, `LIBBLKID_DATE`.
  - `blkid_parse_version_string()` converts dotted version to numeric code.
  - `blkid_get_library_version()` exposes strings + numeric code.
- **Dependencies:** generated public header macros.
- **Integration role:** Used by debug init and external consumers for runtime capability checks/logging.
- **Risks:** Numeric parsing ignores separators and stops on non-digit; comparison semantics are simplistic.
- **Study notes:** Release version here is distinct from SONAME/symbol-version blocks in `libblkid.sym`.


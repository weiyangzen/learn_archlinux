# Research: sources/base-system/lvm2/doc/kernel/thin-provisioning.txt

Source group: `group-003793-b04d52972c62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/lvm2/doc/kernel/cache-policies.txt`
- **Purpose:** Policy-author guidance and behavior notes for dm-cache replacement policies.
- **Important symbols/config:** Policy decision outcomes (`HIT`/`MISS`/migration), periodic **ticks**, policy names `mq`/`smq`/`cleaner`, legacy `mq` tunables (now accepted but ineffective).
- **Dependencies:** dm-cache core target; dmsetup message interface for policy tuning.
- **Integration role:** Defines how policy modules interact with cache core and how userspace can select/switch policy via table reload.
- **Risks:** Assuming `mq` knobs still tune behavior; small-bio skew without tick-aware accounting; temporary performance drop after `mq`→`smq` switch due to lost hints.
- **Study notes:** `mq` is alias to `smq`; `smq` reduces metadata memory and improves adaptability via stochastic level movement instead of persistent hit counts.

## `sources/base-system/lvm2/doc/kernel/cache.txt`
- **Purpose:** Full dm-cache target design and interface reference.
- **Important symbols/config:** Constructor format, cache modes (`writeback`, `writethrough`, `passthrough`), `migration_threshold`, `metadata2`, status fields, `invalidate_cblocks`.
- **Dependencies:** Device Mapper, policy plugins (see cache-policies), metadata library shared with thin provisioning.
- **Integration role:** Core block-cache layer in DM stack (can sit above other DM targets like thin pools).
- **Risks:** Writeback crash window; invalidating blocks only in passthrough; resizing fast device requires clean region; policy hints are non-durable performance hints.
- **Study notes:** Distinguish correctness-critical metadata from performance hints; understand status output semantics (`Fail`, `needs_check`, metadata mode).

## `sources/base-system/lvm2/doc/kernel/crypt.txt`
- **Purpose:** dm-crypt target parameters and options for transparent block encryption.
- **Important symbols/config:** `<cipher> <key> <iv_offset> <device> <offset> [opts]`; keyring key format `:<key_size>:<key_type>:<desc>`; options `allow_discards`, `same_cpu_crypt`, `submit_from_crypt_cpus`, `integrity:*`, `sector_size:*`, `iv_large_sectors`.
- **Dependencies:** Kernel crypto API, optional kernel keyring, optional dm-integrity for AEAD/integrity metadata, cryptsetup/LUKS userspace.
- **Integration role:** Encryption layer over arbitrary block backend, often combined with dm-integrity/LUKS.
- **Risks:** `allow_discards` leaks allocation/use patterns; wrong key/iv/cipher combination invalidates security/compatibility; optional performance flags can regress workloads.
- **Study notes:** Treat cryptsetup docs as canonical for evolving parameter set and production workflows.

## `sources/base-system/lvm2/doc/kernel/delay.txt`
- **Purpose:** dm-delay target: injects read/write latency and optional split read/write backing devices.
- **Important symbols/config:** `<device> <offset> <delay_ms> [<write_device> <write_offset> <write_delay_ms>]`.
- **Dependencies:** dmsetup; underlying block devices.
- **Integration role:** Test/fault-injection utility to emulate slower media or asymmetric paths.
- **Risks:** Easy to misread units (sectors vs ms); accidental production use can severely degrade IO behavior.
- **Study notes:** Useful in combination with flakey for resilience testing.

## `sources/base-system/lvm2/doc/kernel/era.txt`
- **Purpose:** dm-era target tracks per-block write eras for change tracking.
- **Important symbols/config:** Constructor `era <metadata> <origin> <block size>`; messages `checkpoint`, `take_metadata_snap`, `drop_metadata_snap`; status includes `current era` and held metadata root.
- **Dependencies:** Separate metadata device; userspace tools from thin-provisioning-tools.
- **Integration role:** Incremental backup/change detection and cache invalidation workflows after storage rollback.
- **Risks:** Assuming checkpoint always increments era; forgetting to manage metadata snapshot lifecycle.
- **Study notes:** Core pattern is “record era at snapshot time, later invalidate/write-since logic by era comparison.”

## `sources/base-system/lvm2/doc/kernel/flakey.txt`
- **Purpose:** dm-flakey simulates periodic device unreliability.
- **Important symbols/config:** `<up interval> <down interval>` plus features `drop_writes`, `corrupt_bio_byte <Nth> <r|w> <value> <flags>`.
- **Dependencies:** dmsetup; often paired with dm-delay.
- **Integration role:** Fault-injection for filesystem/RAID/recovery testing.
- **Risks:** Silent data loss with `drop_writes`; data corruption feature can invalidate test assumptions if flags/direction misconfigured.
- **Study notes:** Good for deterministic failure windows because behavior is table-load-time cyclical.

## `sources/base-system/lvm2/doc/kernel/integrity.txt`
- **Purpose:** dm-integrity target for per-sector integrity tags with optional journaled atomicity.
- **Important symbols/config:** Modes `D` (direct), `J` (journaled), `R` (recovery); args like `internal_hash`, `journal_crypt`, `journal_mac`, `block_size`, `commit_time`.
- **Dependencies:** Underlying block device, optional dm-crypt (AEAD/integrity payload handoff), crypto API.
- **Integration role:** Integrity/authentication layer for silent corruption detection or authenticated encryption stacks.
- **Risks:** First-load formatting requirements are strict; wrong reload-time argument changes can make on-disk layout unusable; direct mode sacrifices atomicity.
- **Study notes:** Understand metadata/journal layout and which parameters are mutable at reload (`D/J`, buffer/journal timing knobs) vs fixed layout-defining ones.

## `sources/base-system/lvm2/doc/kernel/io.txt`
- **Purpose:** dm-io API reference for sync/async block IO helpers used by DM internals.
- **Important symbols/config:** `struct io_region`, `struct page_list`, API families `dm_io_*`, callback `io_notify_fn`, region error bitsets, `dm_io_get/put`.
- **Dependencies:** Kernel block layer primitives (`bio_vec`, pages, vmalloc).
- **Integration role:** Shared infrastructure for targets needing managed multi-region IO.
- **Risks:** Mis-sizing mempool reservation (`dm_io_get`) causes waits/pressure; async error bitset handling can be overlooked in multi-destination writes.
- **Study notes:** Three buffer models (page_list, bvec, vmalloc) map to different caller memory ownership patterns.

## `sources/base-system/lvm2/doc/kernel/kcopyd.txt`
- **Purpose:** kcopyd async copy engine API for sector-range copy jobs.
- **Important symbols/config:** `kcopyd_client_create/destroy`, `kcopyd_copy`, callback `kcopyd_notify_fn(read_err, write_err)`, `io_region`.
- **Dependencies:** DM IO infrastructure and block devices.
- **Integration role:** Backend copy primitive used by snapshot/mirror style targets.
- **Risks:** Client lifecycle leaks; underprovisioned page pool throttles copy throughput; must inspect both read and write error paths.
- **Study notes:** One source to multiple destinations is first-class, useful for replication semantics.

## `sources/base-system/lvm2/doc/kernel/linear.txt`
- **Purpose:** dm-linear basic one-to-one logical-to-physical range mapping target.
- **Important symbols/config:** Parameters `<dev path> <offset>`.
- **Dependencies:** dmsetup and backing block devices.
- **Integration role:** Fundamental building block for LVM logical volumes and composing higher-level mappings.
- **Risks:** Offset mistakes can map wrong disk regions; no redundancy/performance features by itself.
- **Study notes:** Example scripts show identity map, concatenation, and reorder by table composition.

## `sources/base-system/lvm2/doc/kernel/log-writes.txt`
- **Purpose:** dm-log-writes target logs completed write/discard/FUA activity for deterministic replay/testing.
- **Important symbols/config:** Constructor `log-writes <dev> <log_dev>`, message `mark <description>`, status `<logged entries> <highest sector>`.
- **Dependencies:** Replay userspace tool (`josefbacik/log-writes`), dmsetup.
- **Integration role:** Filesystem validation and crash-consistency experimentation.
- **Risks:** Log ordering is completion-and-flush-aware, not submission order; misunderstanding this yields wrong replay interpretation.
- **Study notes:** Key concept is modeling on-disk visibility (esp. around `REQ_PREFLUSH`/`REQ_FUA`) rather than immediate write issue order.

## `sources/base-system/lvm2/doc/kernel/log.txt`
- **Purpose:** Overview of DM dirty log subsystem used by RAID/mirror targets.
- **Important symbols/config:** Log types `disk`, `core`, `userspace`; API anchor `dm_dirty_log_type`.
- **Dependencies:** RAID/mirror targets; userspace connector interface for userspace logs.
- **Integration role:** Tracks inconsistent regions for resync/recovery logic.
- **Risks:** Choosing `core` loses crash persistence; userspace log path adds daemon/connector reliability dependency.
- **Study notes:** Clustered log implementations (`clustered-disk`, `clustered-core`) enable shared-storage mirror coherence.

## `sources/base-system/lvm2/doc/kernel/persistent-data.txt`
- **Purpose:** Describes reusable DM persistent metadata library architecture.
- **Important symbols/config:** Components: block manager, transaction manager (COW+commit semantics), space maps, hierarchical btree.
- **Dependencies:** `drivers/md/persistent-data/*`; used by thin-provisioning and caching-related targets.
- **Integration role:** Common metadata substrate reducing per-target bespoke structures.
- **Risks:** Misunderstanding transaction boundaries/commit semantics can break crash consistency in target implementations.
- **Study notes:** Hierarchical btree supports multi-key/nested mappings (e.g., thin device ID → mapping tree → block mapping).

## `sources/base-system/lvm2/doc/kernel/queue-length.txt`
- **Purpose:** `queue-length` path selector for DM multipath choosing path with least in-flight IO count.
- **Important symbols/config:** Per-path table arg `[repeat_count]`; status `<status> <fail-count> <in-flight>`.
- **Dependencies:** DM multipath framework.
- **Integration role:** Load-balancing policy plugin at path-selection layer.
- **Risks:** Pure queue-depth heuristic ignores throughput asymmetry between paths.
- **Study notes:** `repeat_count` controls stickiness; default can be inspected from active table output.

## `sources/base-system/lvm2/doc/kernel/raid.txt`
- **Purpose:** dm-raid target interface bridging DM to MD RAID personalities.
- **Important symbols/config:** Extensive `raid_type` matrix, optional params (`sync/nosync`, rates, reshape via `delta_disks`, `data_offset`, journaling), status fields (`health_chars`, `sync_action`, `mismatch_cnt`, optional journal char), message actions (`check`, `repair`, etc.).
- **Dependencies:** MD RAID drivers, dmsetup message/table interfaces.
- **Integration role:** RAID lifecycle management (create, resync, reshape, recover) via DM abstraction.
- **Risks:** Complex optional-arg interactions during reshape/takeover; discard safety caveats on RAID4/5/6; journal mode misuse can create single-point failure.
- **Study notes:** Read status semantics carefully; version history indicates behavior/compatibility shifts across target revisions.

## `sources/base-system/lvm2/doc/kernel/service-time.txt`
- **Purpose:** `service-time` path selector choosing path with lowest estimated service time.
- **Important symbols/config:** Per-path args `[repeat_count [relative_throughput]]`, estimate formula `(in_flight + incoming_size) / relative_throughput`, zero-throughput suppression behavior.
- **Dependencies:** DM multipath framework.
- **Integration role:** Throughput-aware alternative to queue-length selector.
- **Risks:** Bad relative-throughput calibration causes skewed routing; `0` throughput can unintentionally disable a path except failover scenarios.
- **Study notes:** Optimization rules avoid expensive division in common equal-parameter cases.

## `sources/base-system/lvm2/doc/kernel/snapshot.txt`
- **Purpose:** Classic DM snapshot family (`snapshot-origin`, `snapshot`, `snapshot-merge`) semantics and LVM2 usage.
- **Important symbols/config:** Snapshot table args `<origin> <COW> <persistent?> <chunksize>`; persistent flags `P`, `PO`, `N`; merge completion criterion `<sectors_allocated> == <metadata_sectors>`.
- **Dependencies:** COW device provisioning, dmsetup/LVM2 orchestration.
- **Integration role:** Copy-on-write snapshots and merge-back workflows in volume management.
- **Risks:** COW exhaustion disables snapshot; active-origin snapshot creation without suspend risks corruption (explicit warning); merge handover changes IO behavior (`snapshot` device returns `-EIO` once merged control transfers).
- **Study notes:** Distinguish old snapshot model constraints from thin-provisioning snapshots.

## `sources/base-system/lvm2/doc/kernel/statistics.txt`
- **Purpose:** DM per-region IO statistics collection/messages.
- **Important symbols/config:** Messages `@stats_create/delete/clear/list/print/print_clear/set_aux`; optional `precise_timestamps`, `histogram:*`; region ID and program ID model.
- **Dependencies:** Bio-based DM devices, dmsetup message path, kernel memory limits (`stats_current_allocated_bytes`).
- **Integration role:** Fine-grained observability for performance tooling and diagnostics.
- **Risks:** Region over-allocation can consume significant memory (up to 1/4 system memory limit); timestamp mode changes units (ms vs ns).
- **Study notes:** `@stats_print_clear` provides atomic consume-and-reset semantics for lossless polling loops.

## `sources/base-system/lvm2/doc/kernel/striped.txt`
- **Purpose:** dm-stripe target (RAID0-style striping across devices).
- **Important symbols/config:** `<num devs> <chunk size> [<dev> <offset>]+`; chunk must be >= `PAGE_SIZE`; resulting size alignment requirement.
- **Dependencies:** Multiple block devices; dmsetup.
- **Integration role:** Throughput-focused data striping without redundancy.
- **Risks:** No fault tolerance; misaligned size/chunk planning wastes capacity or fails table load.
- **Study notes:** Script demonstrates selecting min device size and rounding to stripe geometry.

## `sources/base-system/lvm2/doc/kernel/switch.txt`
- **Purpose:** dm-switch target for dense, dynamic fixed-region-to-path remapping.
- **Important symbols/config:** Constructor `<num_paths> <region_size> <num_optional_args=0> [paths...]`; message `set_region_mappings` with hex indices/paths and repeat syntax `R<n>,<m>`.
- **Dependencies:** Underlying path devices (often lower-tier dm-multipath devices).
- **Integration role:** Upper-tier redirection layer for large sparse mapping tables where dm table entries would be too large.
- **Risks:** Incorrect mapping updates can misroute large IO regions; no status line to introspect current map directly from target status.
- **Study notes:** Designed for architectures like distributed iSCSI arrays with dynamic block locality.

## `sources/base-system/lvm2/doc/kernel/thin-provisioning.txt`
- **Purpose:** dm-thin ecosystem (`thin-pool` + `thin`) for thin volumes and recursive snapshots.
- **Important symbols/config:** Pool constructor (`metadata`, `data`, block size, low water mark, feature args), messages (`create_thin`, `create_snap`, `delete`, txn-id CAS, metadata snap reserve/release), pool status (`ro|rw|out_of_data_space`, `needs_check`, queue/error-no-space behavior).
- **Dependencies:** Persistent metadata device, data device, userspace volume manager (commonly LVM2), repair/check tooling.
- **Integration role:** Space-efficient virtual volume management with shared blocks and snapshot trees.
- **Risks:** Metadata/data exhaustion behavior is operationally critical; snapshot creation on active origin requires explicit suspend/resume to avoid corruption (not enforced); metadata repair gating can block resize/normal operations.
- **Study notes:** Distinguish internal snapshots vs external read-only origin snapshots; block size choice is long-lived and workload-sensitive.

## `sources/base-system/lvm2/doc/kernel/uevent.txt`
- **Purpose:** DM uevent extension for richer event notifications beyond ioctl polling.
- **Important symbols/config:** APIs `dm_path_uevent`, `dm_send_uevents`; env keys like `DM_TARGET`, `DM_ACTION`, `DM_SEQNUM`, `DM_PATH`, `DM_NR_VALID_PATHS`, `DM_NAME`, `DM_UUID`.
- **Dependencies:** Kernel kobject uevent infrastructure, userspace udev/event consumers.
- **Integration role:** Asynchronous path-failure/path-reinstate observability for multipath and management daemons.
- **Risks:** Consumers must handle sequencing (`DM_SEQNUM`) correctly; event-driven logic may still require state reconciliation on missed events.
- **Study notes:** Documented examples clarify expected payload for `PATH_FAILED` and `PATH_REINSTATED`.

## `sources/base-system/lvm2/doc/kernel/verity.txt`
- **Purpose:** dm-verity read-only integrity verification using Merkle hash tree.
- **Important symbols/config:** Constructor core fields (`version`, `dev`, `hash_dev`, block sizes, counts, algorithm, root digest, salt) and options (`ignore_corruption`, `restart_on_corruption`, `ignore_zero_blocks`, FEC options).
- **Dependencies:** Kernel crypto API, trusted root hash provisioning path, optional FEC device/data, often cryptsetup `veritysetup`.
- **Integration role:** Verified-read layer for tamper detection in trusted boot/storage pipelines.
- **Risks:** Security reduces to trustworthiness of supplied root digest; incompatible optional policy choices (`ignore_corruption` vs strict handling) alter threat posture; mis-sized block/count parameters can invalidate mapping.
- **Study notes:** Kernel does not validate external verity header format; userspace or boot chain must authenticate setup metadata.

## `sources/base-system/lvm2/doc/kernel/zero.txt`
- **Purpose:** dm-zero virtual block device that returns zeroes and drops writes.
- **Important symbols/config:** No target-specific parameters.
- **Dependencies:** dmsetup; often paired with snapshot target.
- **Integration role:** Test scaffold, especially for sparse-device simulation with snapshot COW backing.
- **Risks:** Silent write discard makes it unsafe for real data; sparse simulation eventually errors when COW fills.
- **Study notes:** Useful for boundary/scale testing (large logical size with small physical backing).

## `sources/base-system/lvm2/doc/kernel/zoned.txt`
- **Purpose:** dm-zoned maps zoned block devices to regular block semantics by buffering/relocation.
- **Important symbols/config:** Requires device formatting/check via `dmzadm`; target constructor takes underlying zoned device; uses metadata zones, data zones, buffer/reclaim logic, dual metadata sets with generation.
- **Dependencies:** Zoned block hardware (ZBC/ZAC), dmzadm userspace tooling.
- **Integration role:** Compatibility/performance mediator letting conventional filesystems/apps run atop host-managed/host-aware zoned media.
- **Risks:** Conventional zone exhaustion triggers reclaim pressure; metadata flush acts as commit point and can transiently delay write/discard paths; wrong setup/formatting breaks activation.
- **Study notes:** Exposes 4K logical sector size regardless of backend physical size to reduce metadata overhead.


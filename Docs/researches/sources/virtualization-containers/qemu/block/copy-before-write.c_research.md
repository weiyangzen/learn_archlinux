# Research: sources/virtualization-containers/qemu/block/copy-before-write.c

Source group: `group-036075-0212d4c14297`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/block/cloop.c`
- **Purpose:** Read-only block format driver for CLOOP compressed images (legacy compressed ISO/container style).
- **Important symbols/config:** `BDRVCloopState`; `MAX_BLOCK_SIZE` (64 MiB cap); `cloop_open()` validates `block_size`, `n_blocks`, offset table monotonicity; per-image zlib state (`inflateInit`, `inflateReset`).
- **Dependencies:** QEMU block core (`bdrv_*`), coroutine I/O (`bdrv_co_pread`), zlib, graph lock macros, `CoMutex` for serialized block cache access.
- **Integration role:** Registers `format_name="cloop"`; provides probe/open/read/close; serves guest reads by decompressing one block at a time into cache.
- **Risks:** Corrupt offset tables/compressed sizes map to `-EINVAL/-EIO`; read path loops per sector (simple but potentially slow); only one cached uncompressed block, so random access can thrash decompression.
- **Study notes:** Good example of defensive parsing (overflow/cap checks) and minimal read-only format-driver lifecycle in QEMU.

### `sources/virtualization-containers/qemu/block/commit.c`
- **Purpose:** Implements live block commit job (merge data from top overlay down to base in running chains) plus legacy synchronous `bdrv_commit()`.
- **Important symbols/config:** `CommitBlockJob`; `COMMIT_BUFFER_SIZE`; job phases `prepare/run/abort/clean`; dummy filter driver `commit_top` to manage permissions/consistent-read semantics during commit.
- **Dependencies:** Block job framework, graph locking/freeze APIs, `BlockBackend` I/O (`blk_co_pread/pwrite/zeroes/truncate`), rate limiting, error action policy.
- **Integration role:** `commit_start()` wires permissions/frozen chain/filter insertion, then starts async job; `commit_prepare()` drops intermediates on success; `commit_abort()` restores chain when cancelled/failed.
- **Risks:** Complex lock/permission choreography; partial writes to base + failure can leave intermediates semantically unsafe (commented FIXME); abort path depends on replacing `commit_top` correctly.
- **Study notes:** Central file for understanding QEMU block graph mutation under live operations and how job failure semantics are handled.

### `sources/virtualization-containers/qemu/block/copy-before-write.c`
- **Purpose:** Filter driver that performs copy-before-write (CBW): before guest write/discard/zero, old data is copied to target (snapshot/fleecing use case).
- **Important symbols/config:** `BDRVCopyBeforeWriteState`; `cbw_do_copy_before_write()`; `OnCbwError` behavior (`BREAK_GUEST_WRITE` vs `BREAK_SNAPSHOT`); `access_bitmap`, `done_bitmap`, `frozen_read_reqs`, `snapshot_error`.
- **Dependencies:** `block-copy` engine, dirty bitmap subsystem, request list (`reqlist`), child permission model, coroutine write/read hooks.
- **Integration role:** Exposes normal I/O passthrough with pre-copy on write paths; also implements snapshot-side reads (`bdrv_co_preadv_snapshot`) with per-range locking and source/target switching.
- **Risks:** Concurrency-sensitive bitmap/request-list coordination; timeout/background copy interactions; subtle semantics when snapshot is “broken” but guest writes continue.
- **Study notes:** Key file for fleecing mechanics and for bitmap-driven read routing between original source and copied target extents.

### `sources/virtualization-containers/qemu/block/copy-before-write.h`
- **Purpose:** Public GS API for CBW filter lifecycle.
- **Important symbols/config:** `bdrv_cbw_append(...)`, `bdrv_cbw_drop(...)`; requires BQL/global-state context.
- **Dependencies:** `block_int.h`, `block-copy.h`.
- **Integration role:** Entry points used by higher-level backup/snapshot orchestration to inject/remove CBW filter.
- **Risks:** Caller must honor GS/BQL and matching source/target geometry assumptions.
- **Study notes:** Minimal surface; behavior is defined in `copy-before-write.c`.

### `sources/virtualization-containers/qemu/block/copy-on-read.c`
- **Purpose:** Filter driver enabling copy-on-read (COR): reads can populate higher layers when data is only in backing chain.
- **Important symbols/config:** `BDRVStateCOR` (`bottom_bs`, `chain_frozen`); `cor_co_preadv_part()` decides when to set `BDRV_REQ_COPY_ON_READ`; optional `bottom` node bounds COR scope.
- **Dependencies:** Block graph freeze/unfreeze APIs, allocation queries (`bdrv_co_is_allocated[_above]`), child permission plumbing.
- **Integration role:** Sits in chain as filter, forwards most ops, augments read behavior to trigger CoR selectively.
- **Risks:** Misconfigured `bottom` node or chain mutations can break intended boundaries; allocation-query failures bias toward attempting CoR anyway.
- **Study notes:** Good contrast with CBW: COR is read-triggered migration/population, not write-triggered preservation.

### `sources/virtualization-containers/qemu/block/copy-on-read.h`
- **Purpose:** Header exposing COR filter-drop helper.
- **Important symbols/config:** `bdrv_cor_filter_drop(BlockDriverState *cor_filter_bs)`.
- **Dependencies:** `block_int.h`.
- **Integration role:** Lets callers remove COR node safely (including unfreeze handling).
- **Risks:** Must be called in proper graph/global-state context.
- **Study notes:** Tiny API; lifecycle nuances are in `.c`.

### `sources/virtualization-containers/qemu/block/coroutines.h`
- **Purpose:** Declares coroutine-capable block-layer internal APIs and mixed-context wrappers.
- **Important symbols/config:** `bdrv_co_common_block_status_above`, `bdrv_co_check`, `bdrv_co_invalidate_cache`, NBD connection helpers; wrapper variants (`co_wrapper_mixed_bdrv_rdlock`).
- **Dependencies:** `block_int.h`, `system/block-backend.h`.
- **Integration role:** Shared contract header used across block drivers/jobs for coroutine-safe calls and lock annotations.
- **Risks:** Misuse of I/O vs GS context can deadlock/race; annotations are critical for correctness.
- **Study notes:** Useful index of “blessed” coroutine entry points inside block layer internals.

### `sources/virtualization-containers/qemu/block/create.c`
- **Purpose:** Implements QMP `blockdev-create` as a job (`JOB_TYPE_CREATE`) invoking driver `.bdrv_co_create`.
- **Important symbols/config:** `BlockdevCreateJob`; `blockdev_create_run()`; validation for driver existence/whitelist/create support.
- **Dependencies:** Job framework, QAPI block-core create option types/clone visitor.
- **Integration role:** Generic front-end path that dispatches format-specific creation to selected block driver.
- **Risks:** Runs in main context (noted TODO for cross-AioContext locking); relies on driver-side validation for deep semantics.
- **Study notes:** Clear example of wrapping one-shot control-plane operation into standard QEMU job lifecycle.

### `sources/virtualization-containers/qemu/block/crypto.c`
- **Purpose:** LUKS block format driver: open/read/write encrypted payload, create/measure/amend metadata, support detached headers.
- **Important symbols/config:** `BlockCrypto { QCryptoBlock *block, updating_keys, header }`; bounce-buffer I/O (`BLOCK_CRYPTO_MAX_IO_SIZE`); option parsers; amend permission escalation (`updating_keys`).
- **Dependencies:** QEMU crypto block library (`qcrypto_block_*`), block backends, QAPI visitors/options, secret management, graph locks.
- **Integration role:** Registers `format_name="luks"` with full format-driver hooks (`probe/open/co_create/co_truncate/preadv/pwritev/measure/amend/get_info`).
- **Risks:** Alignment/offset constraints are strict; error paths during create can delete/truncate target; key-amend requires temporary exclusive perms; detached-header flows split header/payload operations.
- **Study notes:** Core reference for combining metadata-bearing encryption format with generic block graph and QMP create/amend APIs.

### `sources/virtualization-containers/qemu/block/crypto.h`
- **Purpose:** Shared crypto option-name macros and parser function declarations.
- **Important symbols/config:** `BLOCK_CRYPTO_OPT_*` macros for qcow/luks fields; `block_crypto_{open,create,amend}_opts_init`.
- **Dependencies:** Used by crypto-related block drivers and option parsing code.
- **Integration role:** Keeps option schema strings centralized and consistent across open/create/amend paths.
- **Risks:** Macro/string drift would break QMP/CLI compatibility expectations.
- **Study notes:** Mostly declarative; pairs directly with logic in `crypto.c`.

### `sources/virtualization-containers/qemu/block/curl.c`
- **Purpose:** Read-only protocol drivers (`http/https/ftp/ftps`) via libcurl multi interface with coroutine integration and readahead caching.
- **Important symbols/config:** `BDRVCURLState`, `CURLState`, `CURLAIOCB`; pool sizes (`CURL_NUM_STATES`, `CURL_NUM_ACB`); options (`url`, `readahead`, `sslverify`, timeout, auth/cookie secrets, `force-range`).
- **Dependencies:** libcurl easy+multi APIs, QEMU AioContext FD handlers/timers, coroutine wake/yield, secret lookup.
- **Integration role:** Registers four protocol `BlockDriver`s; maps remote range reads into async requests and copies into qiov.
- **Risks:** Server range support is mandatory for HTTP(S) unless forced probing path succeeds; async state machine is lock-heavy; partial/error completions map to `-EIO`; sensitive credentials handled via secrets but can still be misconfigured.
- **Study notes:** Important for understanding non-file protocol backends and event-loop bridging between external async library and QEMU coroutines.

### `sources/virtualization-containers/qemu/block/dirty-bitmap.c`
- **Purpose:** Core implementation of block dirty bitmaps (tracking changed extents, persistence flags, merge/successor workflows, iteration/serialization).
- **Important symbols/config:** `BdrvDirtyBitmap` fields (`busy`, `successor`, `disabled`, `readonly`, `persistent`, `inconsistent`, `skip_store`); locking via `bs->dirty_bitmap_mutex`; successor APIs (`create_successor`, `abdicate`, `reclaim`).
- **Dependencies:** `HBitmap` primitives, block layer state/length queries, QAPI structures for query output, optional driver persistent-bitmap hooks.
- **Integration role:** Shared subsystem used by backup/CBW/migration/incremental features; enforces bitmap state rules and exposes helper API for public and internal callers.
- **Risks:** Correct lock discipline is critical; readonly/inconsistent flags protect correctness but require callers to check; successor lifecycle errors can corrupt expected incremental semantics.
- **Study notes:** Foundational file for incremental backup behavior; study state transitions (`busy/successor/recording`) before modifying related jobs.

### `sources/virtualization-containers/qemu/block/dmg-bz2.c`
- **Purpose:** Optional DMG chunk decompressor module for bzip2 chunks.
- **Important symbols/config:** `dmg_uncompress_bz2_do`; validates full decompression (`BZ_STREAM_END` and exact output size); constructor assigns function pointer.
- **Dependencies:** `bzlib`, `dmg.h` exported callback pointer.
- **Integration role:** Dynamically loaded helper used by `dmg.c` when UDBZ chunks exist.
- **Risks:** If module missing, DMG driver warns and reads of those chunks fail at runtime.
- **Study notes:** Simple plugin-style extension pattern via global function pointer registration.

### `sources/virtualization-containers/qemu/block/dmg-lzfse.c`
- **Purpose:** Optional DMG chunk decompressor module for LZFSE chunks.
- **Important symbols/config:** `dmg_uncompress_lzfse_do` using `lzfse_decode_buffer`; constructor registers callback.
- **Dependencies:** `lzfse` library, `dmg.h`.
- **Integration role:** Loaded by `dmg.c` for ULFO chunks.
- **Risks:** Return contract differs from bz2/zlib path (returns positive bytes); caller only checks `<0`, so short decode correctness depends on chunk metadata/usage assumptions.
- **Study notes:** Another optional decompression backend; paired warnings in `dmg.c` cover missing-module behavior.

### `sources/virtualization-containers/qemu/block/dmg.c`
- **Purpose:** Read-only DMG format driver parsing UDIF trailer/resource data/plist and serving sector reads across mixed chunk encodings.
- **Important symbols/config:** `DMG_LENGTHS_MAX`/`DMG_SECTORCOUNTS_MAX`; chunk type enums (`UDZO/UDBZ/ULFO/UDRW/UDZE/...`); parser helpers (`dmg_find_koly_offset`, `dmg_read_mish_block`, resource/plist readers); per-driver zlib stream and chunk cache.
- **Dependencies:** QEMU block I/O, zlib, optional submodules `dmg-bz2`/`dmg-lzfse`, GLib base64 for plist parsing.
- **Integration role:** Registers `format_name="dmg"`; converts sparse/compressed chunk map into linear sector reads for guest.
- **Risks:** Complex metadata parsing with many bounds checks; unsupported/missing chunk codecs degrade to runtime I/O errors; current read path decompresses full chunk then serves per-sector copies.
- **Study notes:** Good case study in robust legacy image parsing plus pluggable codec support.

### `sources/virtualization-containers/qemu/block/dmg.h`
- **Purpose:** DMG driver shared definitions: state struct, decompressor callback type, extern callback pointers.
- **Important symbols/config:** `BDRVDMGState` fields for chunk maps/cache/zlib; `BdrvDmgUncompressFunc`; `dmg_uncompress_bz2` and `dmg_uncompress_lzfse`.
- **Dependencies:** `block_int.h`, zlib.
- **Integration role:** Contract between main DMG driver and optional codec modules.
- **Risks:** Callback pointers are global and module-init ordered; absent modules must be handled by caller.
- **Study notes:** Header documents DMG in-memory chunk model succinctly and is useful before reading `dmg.c`.


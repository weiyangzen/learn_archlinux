# Research: sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/network-qcow2-backing-chain-encryption_auth-srconly.json

Source group: `group-029749-6182c28ed876`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/block-raw-noopts-srconly.json`
- **Purpose:** Source-only expectation for block raw disk conversion.
- **Symbols/config:** `driver=host_device`, `filename=/dev/blah`; backing string is plain path.
- **Dependencies/integration:** Used by xml2json test path that emits source props without format wrapper.
- **Risks/study:** Confirms block devices serialize as host device, not `file`.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/block-raw-noopts.json`
- **Purpose:** Full node graph expectation for raw-on-block disk.
- **Symbols/config:** Format node `driver=raw` points to storage node; storage node has `auto-read-only=true`, `discard=unmap`.
- **Dependencies/integration:** Validates split format/storage graph generation.
- **Risks/study:** Shared nodename for format/storage here checks edge handling of identical node names.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/block-raw-noopts.xml`
- **Purpose:** Input XML for the above raw block case.
- **Symbols/config:** `<disk type='block'>`, `<driver type='raw'>`, source `/dev/blah`, private nodenames for storage/format.
- **Dependencies/integration:** Consumed by parser producing the two JSON objects.
- **Risks/study:** PrivateData nodenames are test-critical; not runtime user-facing config.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/block-raw-reservations-srconly.json`
- **Purpose:** Source-only expected storage properties for block disk with reservations metadata.
- **Symbols/config:** Same `host_device` + `/dev/blah` as noopts source-only.
- **Dependencies/integration:** Shows reservations do not alter source-only backing-string encoding.
- **Risks/study:** Reservation behavior is validated in full JSON, not here.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/block-raw-reservations.json`
- **Purpose:** Full JSON expectation including SCSI persistent reservation manager link.
- **Symbols/config:** Storage node contains `"pr-manager": "node-a-st-pr-alias"`.
- **Dependencies/integration:** Tests mapping from XML `<reservations managed='yes'>` + private mgr alias to QEMU blockdev.
- **Risks/study:** Alias wiring is fragile; wrong alias breaks PR object linkage.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/block-raw-reservations.xml`
- **Purpose:** XML fixture enabling managed reservations.
- **Symbols/config:** `<reservations managed='yes'/>` and private `<reservations mgralias='...'>`.
- **Dependencies/integration:** Drives insertion of `pr-manager` in storage JSON.
- **Risks/study:** Depends on privateData object generation beyond standard disk schema.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/dir-fat-cache-srconly.json`
- **Purpose:** Source-only vvfat directory backing with cache variant.
- **Symbols/config:** `driver=vvfat`, `dir=/var/somefiles`, `floppy=false`; backing string `fat:/var/somefiles`.
- **Dependencies/integration:** Validates URI-style vvfat backing string emission.
- **Risks/study:** Source-only output omits cache, so cache checks must be in full JSON.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/dir-fat-cache.json`
- **Purpose:** Full JSON for readonly FAT directory with directsync cache.
- **Symbols/config:** Format node `driver=raw`, `read-only=true`, cache `{direct:true,no-flush:false}`; storage node `vvfat`, `rw=false`, same cache.
- **Dependencies/integration:** Confirms cache mode propagates to both format and storage nodes.
- **Risks/study:** vvfat uses raw wrapper; easy to mis-assume format driver should be fat.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/dir-fat-cache.xml`
- **Purpose:** XML input for FAT directory + directsync cache.
- **Symbols/config:** `<disk type='dir'>`, `<driver type='fat' cache='directsync'>`, `<readonly/>`.
- **Dependencies/integration:** Tests mapping `fat` -> `vvfat` storage + raw format wrapper.
- **Risks/study:** Cache conversion semantics (directsync -> direct true/no-flush false) are key.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/dir-fat-floppy-srconly.json`
- **Purpose:** Source-only vvfat floppy-style directory backing.
- **Symbols/config:** `floppy=true`.
- **Dependencies/integration:** Ensures device type influences vvfat `floppy` flag.
- **Risks/study:** Backing string stays `fat:/...` regardless of floppy bit.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/dir-fat-floppy.json`
- **Purpose:** Full JSON for directory-backed floppy device.
- **Symbols/config:** Storage node `vvfat` with `floppy=true`, `rw=false`; format node raw+readonly.
- **Dependencies/integration:** Validates disk `device='floppy'` mapping into vvfat options.
- **Risks/study:** Floppy flag only on storage layer; format layer remains raw.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/dir-fat-floppy.xml`
- **Purpose:** XML input for vvfat floppy case.
- **Symbols/config:** `<disk type='dir' device='floppy'>`, target `fda`, drive address.
- **Dependencies/integration:** Tests that bus/device metadata does not alter block graph structure.
- **Risks/study:** Extra `<address>` is irrelevant to JSON blockdev content.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/dir-fat-readonly-srconly.json`
- **Purpose:** Source-only vvfat directory read-only baseline.
- **Symbols/config:** `vvfat`, `floppy=false`.
- **Dependencies/integration:** Mirrors no-cache source representation.
- **Risks/study:** Readonly state not represented in source-only block string.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/dir-fat-readonly.json`
- **Purpose:** Full readonly vvfat graph without explicit cache mode.
- **Symbols/config:** raw format `read-only=true`; vvfat storage `rw=false`, default auto-read-only/discard.
- **Dependencies/integration:** Baseline for comparing with cache and floppy variants.
- **Risks/study:** Distinguishes `read-only` (format) vs `rw=false` (storage).

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/dir-fat-readonly.xml`
- **Purpose:** XML fixture for FAT directory readonly disk.
- **Symbols/config:** `<driver type='fat'>` + `<readonly/>`.
- **Dependencies/integration:** Drives vvfat conversion without extra driver options.
- **Risks/study:** Type `dir` is pivotal; same driver on file source would map differently.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-aio_io_uring-srconly.json`
- **Purpose:** Source-only outputs for a 4-layer mixed backing chain (file/file/nbd/file).
- **Symbols/config:** file paths + NBD endpoint `test.org:10809/images/c`.
- **Dependencies/integration:** Used to validate per-layer source serialization independent of format settings.
- **Risks/study:** Network layer backing string encoded as `nbd://...`.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-aio_io_uring.json`
- **Purpose:** Full graph for multi-layer chain with `io_uring`.
- **Symbols/config:** Top `qcow`, then `qed`, `vmdk`, `raw`; each file storage node has `aio=io_uring`.
- **Dependencies/integration:** Tests propagation of `io` mode from front disk to each file-backed storage node, not NBD.
- **Risks/study:** Mixing formats and protocols ensures walker handles recursive backing uniformly.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-aio_io_uring.xml`
- **Purpose:** XML source for above io_uring chain.
- **Symbols/config:** `<driver io='io_uring'>` on root; nested `<backingStore>` with file/network/file.
- **Dependencies/integration:** Drives recursive node creation and node-name wiring.
- **Risks/study:** Missing port in `<host>` defaults to expected `10809` behavior in fixture.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-aio_threads-srconly.json`
- **Purpose:** Source-only baseline matching io_uring chain inputs.
- **Symbols/config:** Same four sources as io_uring variant.
- **Dependencies/integration:** Isolates that `io` choice affects full node options, not source-only strings.
- **Risks/study:** Prevents false positives when only source extraction is tested.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-aio_threads.json`
- **Purpose:** Full graph with `aio=threads`.
- **Symbols/config:** Same format chain; file storage nodes use `"aio":"threads"`.
- **Dependencies/integration:** A/B pair with io_uring case.
- **Risks/study:** Ensures thread AIO does not leak to protocol drivers like NBD.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-aio_threads.xml`
- **Purpose:** XML driver-io threads input.
- **Symbols/config:** `<driver io='threads'>`.
- **Dependencies/integration:** Verifies parser’s mapping from libvirt io attr to QEMU blockdev `aio`.
- **Risks/study:** Recursive backing must preserve readonly transitions (`read-only=true` for non-top format nodes).

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-cache-directsync-srconly.json`
- **Purpose:** Source-only for cache=directsync backing-chain scenario.
- **Symbols/config:** same file/file/nbd/file sources.
- **Dependencies/integration:** Confirms source strings unaffected by cache mode.
- **Risks/study:** Cache validation must rely on full JSON fixture.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-cache-directsync.json`
- **Purpose:** Full graph for `cache='directsync'`.
- **Symbols/config:** All nodes include cache `{direct:true,no-flush:false}`.
- **Dependencies/integration:** Tests cache option propagation to both format and storage nodes across backing chain.
- **Risks/study:** Especially important for protocol storage nodes (nbd) receiving cache keys.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-cache-directsync.xml`
- **Purpose:** XML input with directsync cache.
- **Symbols/config:** `<driver type='qcow2' cache='directsync'>`.
- **Dependencies/integration:** Source for directsync->JSON cache mapping.
- **Risks/study:** Same chain topology as other cache modes aids differential tests.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-cache-none-srconly.json`
- **Purpose:** Source-only for cache=none chain.
- **Symbols/config:** unchanged source layers.
- **Dependencies/integration:** baseline for cache-none behavior comparisons.
- **Risks/study:** none.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-cache-none.json`
- **Purpose:** Full JSON for cache=none.
- **Symbols/config:** Expected cache object still `{direct:true,no-flush:false}` across nodes.
- **Dependencies/integration:** Validates libvirt normalization of cache `none` to direct I/O semantics.
- **Risks/study:** Easy to misread: name `none` does not mean cache object omitted.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-cache-none.xml`
- **Purpose:** XML fixture with `<driver cache='none'>`.
- **Symbols/config:** qcow2 + nested backing chain.
- **Dependencies/integration:** Drives normalized cache mapping test.
- **Risks/study:** Should be compared against directsync output for equivalence.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-cache-unsafe-srconly.json`
- **Purpose:** Source-only for cache=unsafe chain.
- **Symbols/config:** standard four-layer sources.
- **Dependencies/integration:** source serialization invariant under cache mode.
- **Risks/study:** none.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-cache-unsafe.json`
- **Purpose:** Full JSON for unsafe caching.
- **Symbols/config:** cache `{direct:false,no-flush:true}` on all format/storage nodes.
- **Dependencies/integration:** Validates unsafe mapping and recursive propagation.
- **Risks/study:** High durability risk mode; critical that only explicit unsafe sets no-flush true.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-cache-unsafe.xml`
- **Purpose:** XML input with `cache='unsafe'`.
- **Symbols/config:** qcow2 top with nested backings.
- **Dependencies/integration:** paired with other cache-mode fixtures.
- **Risks/study:** Ensures deterministic conversion of risky cache policy.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-cache-writeback-srconly.json`
- **Purpose:** Source-only for writeback cache chain.
- **Symbols/config:** standard source set.
- **Dependencies/integration:** cache-mode-independent source-only format.
- **Risks/study:** none.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-cache-writeback.json`
- **Purpose:** Full JSON for writeback cache mode.
- **Symbols/config:** cache `{direct:false,no-flush:false}` across graph.
- **Dependencies/integration:** Confirms mapping writeback->flush enabled, buffered I/O.
- **Risks/study:** Same output as writethrough in this fixture; test guards parser mapping, not runtime semantic difference.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-cache-writeback.xml`
- **Purpose:** XML input for writeback mode.
- **Symbols/config:** `<driver cache='writeback'>`.
- **Dependencies/integration:** differential case against none/directsync/unsafe/writethrough.
- **Risks/study:** Must not accidentally produce unsafe no-flush behavior.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-cache-writethrough-srconly.json`
- **Purpose:** Source-only for writethrough cache chain.
- **Symbols/config:** unchanged sources.
- **Dependencies/integration:** baseline source extraction.
- **Risks/study:** none.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-cache-writethrough.json`
- **Purpose:** Full JSON for writethrough cache mode.
- **Symbols/config:** cache `{direct:false,no-flush:false}` across nodes.
- **Dependencies/integration:** Ensures writethrough maps to same low-level flags as writeback in this conversion layer.
- **Risks/study:** Potential confusion for readers expecting explicit writethrough marker.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-cache-writethrough.xml`
- **Purpose:** XML input with `cache='writethrough'`.
- **Symbols/config:** qcow2 + same 4-layer chain.
- **Dependencies/integration:** consistency check against writeback fixture.
- **Risks/study:** Useful to detect accidental regressions in cache enum handling.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-detect-srconly.json`
- **Purpose:** Source-only for detect_zeroes scenario.
- **Symbols/config:** same file/file/nbd/file source list.
- **Dependencies/integration:** detect-zeroes option does not alter source-only output.
- **Risks/study:** none.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-detect.json`
- **Purpose:** Full chain with zero-detection enabled.
- **Symbols/config:** format nodes include `"detect-zeroes":"on"`; no explicit discard on format nodes.
- **Dependencies/integration:** Maps XML `detect_zeroes='unmap'` into QEMU `detect-zeroes=on` when discard not requested.
- **Risks/study:** Subtle mapping rule; easy to conflate with unmap-detect fixture.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-detect.xml`
- **Purpose:** XML input for detect_zeroes-only test.
- **Symbols/config:** `<driver detect_zeroes='unmap'>`.
- **Dependencies/integration:** paired with unmap+detect and unmap-ignore variants.
- **Risks/study:** Demonstrates translation normalization rather than literal value copy.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-noopts-srconly.json`
- **Purpose:** Source-only outputs for simple 4-file backing chain.
- **Symbols/config:** four file sources `a/b/c/d`.
- **Dependencies/integration:** foundational chain fixture without protocol complexity.
- **Risks/study:** Good baseline for parser recursion behavior.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-noopts.json`
- **Purpose:** Full chain graph with format sequence `qed -> qcow -> vmdk -> raw`.
- **Symbols/config:** each format node read-only except head; each storage node auto-read-only/discard.
- **Dependencies/integration:** Core test for recursive backing node linking (`backing` field).
- **Risks/study:** Ensures format type taken from each `<format>` in nested backingStore, not inherited.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-noopts.xml`
- **Purpose:** XML source for basic no-options chain.
- **Symbols/config:** nested `<backingStore index='1..3'>` with explicit `<format>` and nodenames.
- **Dependencies/integration:** canonical recursion fixture.
- **Risks/study:** Missing `<backingStore/>` terminator would change interpretation (see unterminated cases later).

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-unmap-detect-srconly.json`
- **Purpose:** Source-only for discard+detect combined case.
- **Symbols/config:** file/file/nbd/file.
- **Dependencies/integration:** output invariant under discard/detect.
- **Risks/study:** none.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-unmap-detect.json`
- **Purpose:** Full chain with discard unmap and detect-zeroes unmap.
- **Symbols/config:** format nodes contain `"discard":"unmap"` and `"detect-zeroes":"unmap"`.
- **Dependencies/integration:** verifies combined flag mapping when both attrs set.
- **Risks/study:** Strong regression target for option interaction logic.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-unmap-detect.xml`
- **Purpose:** XML for combined unmap+detect test.
- **Symbols/config:** `<driver discard='unmap' detect_zeroes='unmap'/>`.
- **Dependencies/integration:** checks recursive application to all format nodes.
- **Risks/study:** Storage nodes still keep default `discard=unmap`; format-level discard is separate.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-unmap-ignore-srconly.json`
- **Purpose:** Source-only for discard ignore + detect on case.
- **Symbols/config:** standard 4-layer sources.
- **Dependencies/integration:** no source-only difference.
- **Risks/study:** none.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-unmap-ignore.json`
- **Purpose:** Full chain where discard is ignored but zero-detect enabled.
- **Symbols/config:** format nodes `"discard":"ignore"`, `"detect-zeroes":"on"`.
- **Dependencies/integration:** validates detect downgrade to `on` when discard is not unmap.
- **Risks/study:** Important semantic rule; wrong mapping can cause unsupported combo in QEMU.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-unmap-ignore.xml`
- **Purpose:** XML input with `discard='ignore' detect_zeroes='on'`.
- **Symbols/config:** qcow head with nested backings.
- **Dependencies/integration:** companion to unmap and detect fixtures.
- **Risks/study:** Clarifies detect behavior is conditioned by discard policy.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-unmap-srconly.json`
- **Purpose:** Source-only for discard=unmap-only chain.
- **Symbols/config:** unchanged source tuples.
- **Dependencies/integration:** baseline for unmap-focused tests.
- **Risks/study:** none.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-unmap.json`
- **Purpose:** Full chain with explicit discard unmap on format nodes.
- **Symbols/config:** format nodes include `"discard":"unmap"`; no detect-zeroes key.
- **Dependencies/integration:** validates discard propagation through recursive format nodes.
- **Risks/study:** Distinguishes explicit format discard from storage default discard.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-backing_basic-unmap.xml`
- **Purpose:** XML input for unmap-only.
- **Symbols/config:** `<driver discard='unmap'/>`.
- **Dependencies/integration:** paired comparator for detect-related fixtures.
- **Risks/study:** helps isolate detect-zeroes mapping effects.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-bochs-noopts-srconly.json`
- **Purpose:** Source-only baseline for bochs format-on-file.
- **Symbols/config:** storage `driver=file`, path `/path/to/i.img`.
- **Dependencies/integration:** simple single-layer source serialization.
- **Risks/study:** none.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-bochs-noopts.json`
- **Purpose:** Full JSON for bochs format disk.
- **Symbols/config:** format node `driver=bochs`; storage file node standard defaults.
- **Dependencies/integration:** tests uncommon format driver mapping.
- **Risks/study:** Confirms parser supports legacy/less-used formats.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-bochs-noopts.xml`
- **Purpose:** XML source for bochs test.
- **Symbols/config:** `<driver type='bochs'>` and private nodenames.
- **Dependencies/integration:** parser input for bochs driver translation.
- **Risks/study:** no explicit disk type attribute; default file-like behavior implied.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-cloop-noopts-srconly.json`
- **Purpose:** Source-only for cloop format case.
- **Symbols/config:** single file source.
- **Dependencies/integration:** baseline extraction.
- **Risks/study:** none.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-cloop-noopts.json`
- **Purpose:** Full JSON with `driver=cloop`.
- **Symbols/config:** standard format/storage split.
- **Dependencies/integration:** checks mapping of cloop image format.
- **Risks/study:** rare format coverage to prevent regressions in parser tables.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-cloop-noopts.xml`
- **Purpose:** XML for cloop mapping.
- **Symbols/config:** `<driver type='cloop'>`.
- **Dependencies/integration:** conversion input.
- **Risks/study:** none.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-dmg-noopts-srconly.json`
- **Purpose:** Source-only for dmg format fixture.
- **Symbols/config:** file source path.
- **Dependencies/integration:** baseline source extraction.
- **Risks/study:** none.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-dmg-noopts.json`
- **Purpose:** Full JSON for Apple DMG format mapping.
- **Symbols/config:** format `driver=dmg`.
- **Dependencies/integration:** validates parser’s format-name mapping table.
- **Risks/study:** niche format; protects against accidental removal.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-dmg-noopts.xml`
- **Purpose:** XML input for dmg test.
- **Symbols/config:** `<driver type='dmg'>`.
- **Dependencies/integration:** directly feeds xml2json conversion path.
- **Risks/study:** none.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-ploop-noopts-srconly.json`
- **Purpose:** Source-only for ploop/parallels mapping case.
- **Symbols/config:** file source.
- **Dependencies/integration:** baseline for alias mapping.
- **Risks/study:** none.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-ploop-noopts.json`
- **Purpose:** Full JSON expects `driver=parallels` from XML `type='ploop'`.
- **Symbols/config:** explicit format alias translation under test.
- **Dependencies/integration:** covers non-1:1 naming between libvirt and QEMU block driver.
- **Risks/study:** alias mismap would silently break image open.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-ploop-noopts.xml`
- **Purpose:** XML source for ploop alias case.
- **Symbols/config:** `<driver type='ploop'>`.
- **Dependencies/integration:** triggers translation to QEMU `parallels`.
- **Risks/study:** good check for backward-compat naming.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-qcow2-backing-chain-encryption-srconly.json`
- **Purpose:** Source-only outputs for 2-layer encrypted qcow2 chain.
- **Symbols/config:** two file sources `a` and `b`.
- **Dependencies/integration:** isolates backing-string extraction in encrypted scenario.
- **Risks/study:** encryption metadata intentionally absent in source-only.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-qcow2-backing-chain-encryption.json`
- **Purpose:** Full encrypted backing-chain expectation.
- **Symbols/config:** both format nodes include `encrypt {format:luks,key-secret:...}`.
- **Dependencies/integration:** validates secret alias generation and encryption propagation on format nodes.
- **Risks/study:** Node naming/backing here appears self-referential (`node-b-f` reused); likely intentional edge-case fixture and should be treated carefully.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-qcow2-backing-chain-encryption.xml`
- **Purpose:** XML input with LUKS encryption on source and backing source.
- **Symbols/config:** same UUID secret on both layers; nodenames include `node-a-s`/`node-b-f`.
- **Dependencies/integration:** drives secret alias mapping into JSON `key-secret`.
- **Risks/study:** format/storage nodename reuse can obscure graph correctness when debugging.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-qcow2-backing-chain-noopts-srconly.json`
- **Purpose:** Source-only for deep 10-layer qcow2 chain.
- **Symbols/config:** ten file filenames (snapshot-like timestamps + base qcow2).
- **Dependencies/integration:** stress fixture for iterative backing source extraction.
- **Risks/study:** long chains can expose recursion/iteration limits.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-qcow2-backing-chain-noopts.json`
- **Purpose:** Full JSON graph for very deep qcow2 chain.
- **Symbols/config:** alternating format/storage nodes with autogenerated nodenames (`#block...`), terminal `backing:null`.
- **Dependencies/integration:** stress-tests deep graph creation, nodename fidelity, and readonly settings.
- **Risks/study:** High chance of off-by-one and stack-depth bugs; critical regression corpus.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-qcow2-backing-chain-noopts.xml`
- **Purpose:** XML input for deep chain stress test.
- **Symbols/config:** nested `<backingStore index='1..9'>` each `format=qcow2`, final empty `<backingStore/>`.
- **Dependencies/integration:** canonical deep recursion input for parser.
- **Risks/study:** Good case for parser performance and memory behavior under deep nesting.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-qcow2-backing-chain-unterminated-srconly.json`
- **Purpose:** Source-only for intentionally unterminated backingStore chain.
- **Symbols/config:** only two file layers captured.
- **Dependencies/integration:** verifies parser behavior when no explicit terminal empty backingStore element.
- **Risks/study:** Boundary-case around optional/implicit chain termination.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-qcow2-backing-chain-unterminated.json`
- **Purpose:** Full JSON for unterminated chain.
- **Symbols/config:** second format node lacks explicit `backing:null` key.
- **Dependencies/integration:** checks serializer omits backing field when XML chain is syntactically open-ended.
- **Risks/study:** Important distinction from terminated chains; affects equality assertions.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-qcow2-backing-chain-unterminated.xml`
- **Purpose:** XML with nested backingStore not closed by empty child.
- **Symbols/config:** root + one backing layer only.
- **Dependencies/integration:** input for unterminated-chain semantics.
- **Risks/study:** Parser must not crash on absent `<backingStore/>` sentinel.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-raw-aio_native-srconly.json`
- **Purpose:** Source-only for raw file with native AIO/cache none.
- **Symbols/config:** single file path source.
- **Dependencies/integration:** source extraction independent of aio/cache.
- **Risks/study:** none.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-raw-aio_native.json`
- **Purpose:** Full JSON for raw with native AIO.
- **Symbols/config:** format node cache direct/no-flush false; storage node `aio=native`, same cache.
- **Dependencies/integration:** demonstrates io native requires direct I/O style cache settings.
- **Risks/study:** coupling between io mode and cache flags is subtle.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-raw-aio_native.xml`
- **Purpose:** XML input with `io='native'` and `cache='none'`.
- **Symbols/config:** raw format over file source.
- **Dependencies/integration:** tests combined io+cache translation.
- **Risks/study:** if cache attr removed, expected JSON would differ.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-raw-luks-srconly.json`
- **Purpose:** Source-only for raw+luks encrypted file.
- **Symbols/config:** file `/path/luks.img`.
- **Dependencies/integration:** encryption ignored in source-only view.
- **Risks/study:** none.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-raw-luks.json`
- **Purpose:** Full JSON for raw disk mapped to QEMU `luks` driver.
- **Symbols/config:** format node `driver=luks`, `key-secret=test1-encalias`.
- **Dependencies/integration:** validates encryption on source converts format driver from raw to luks wrapper.
- **Risks/study:** secret alias correctness is security-critical.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-raw-luks.xml`
- **Purpose:** XML encrypted raw disk input.
- **Symbols/config:** `<encryption format='luks'><secret .../></encryption>`.
- **Dependencies/integration:** parser must convert secret UUID usage to generated alias.
- **Risks/study:** encryption block placement under `<source>` is essential for mapping.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-raw-noopts-srconly.json`
- **Purpose:** Source-only raw file baseline.
- **Symbols/config:** file path `/var/lib/libvirt/images/i.img`.
- **Dependencies/integration:** simplest file source fixture.
- **Risks/study:** none.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-raw-noopts.json`
- **Purpose:** Full raw format baseline.
- **Symbols/config:** format and storage nodes share same long nodename.
- **Dependencies/integration:** verifies no-option defaults: `auto-read-only=true`, `discard=unmap` on storage.
- **Risks/study:** identical nodenames exercise collision handling.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-raw-noopts.xml`
- **Purpose:** XML source for raw baseline.
- **Symbols/config:** `<driver type='raw'>`, explicit storage/format nodenames identical.
- **Dependencies/integration:** core sanity case for parser.
- **Risks/study:** nodename length near limits; related long-name tests follow.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-vdi-noopts-srconly.json`
- **Purpose:** Source-only for VDI format case.
- **Symbols/config:** single file source.
- **Dependencies/integration:** baseline extraction.
- **Risks/study:** none.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-vdi-noopts.json`
- **Purpose:** Full JSON for VDI format.
- **Symbols/config:** format driver `vdi`, storage file defaults.
- **Dependencies/integration:** validates VDI format mapping.
- **Risks/study:** rare format coverage.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-vdi-noopts.xml`
- **Purpose:** XML input for VDI mapping.
- **Symbols/config:** `<driver type='vdi'>`.
- **Dependencies/integration:** conversion fixture.
- **Risks/study:** none.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-vhd-noopts-srconly.json`
- **Purpose:** Source-only for VHD input type case.
- **Symbols/config:** single file source.
- **Dependencies/integration:** baseline extraction.
- **Risks/study:** none.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-vhd-noopts.json`
- **Purpose:** Full JSON expects `driver=vhdx` from XML `type='vhd'`.
- **Symbols/config:** explicit format alias conversion under test.
- **Dependencies/integration:** validates libvirt->QEMU naming translation for VHD.
- **Risks/study:** alias mismatch can break compatibility with existing domains.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-vhd-noopts.xml`
- **Purpose:** XML fixture for vhd alias case.
- **Symbols/config:** `<driver type='vhd'>`.
- **Dependencies/integration:** triggers expected QEMU driver `vhdx`.
- **Risks/study:** highlights non-obvious format renaming rule.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-vpc-noopts-srconly.json`
- **Purpose:** Source-only for VPC format case.
- **Symbols/config:** file source path.
- **Dependencies/integration:** baseline extraction.
- **Risks/study:** none.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-vpc-noopts.json`
- **Purpose:** Full JSON for VPC format.
- **Symbols/config:** format node `driver=vpc`; standard storage defaults.
- **Dependencies/integration:** checks format support table.
- **Risks/study:** none.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/file-vpc-noopts.xml`
- **Purpose:** XML input for VPC test.
- **Symbols/config:** `<driver type='vpc'>`.
- **Dependencies/integration:** simple conversion fixture.
- **Risks/study:** none.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/network-http-curlopts-srconly.json`
- **Purpose:** Source-only for HTTPS with curl options.
- **Symbols/config:** `driver=https`, URL, `sslverify=false`, combined cookie string.
- **Dependencies/integration:** backing string becomes `json:{...}` wrapper (not plain URL) due extra options.
- **Risks/study:** Cookie serialization order/format can cause brittle diffs.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/network-http-curlopts.json`
- **Purpose:** Full JSON for qcow2 over HTTPS with SSL/cookie options.
- **Symbols/config:** storage node carries `sslverify=false`; qcow2 format node points to storage, no backing.
- **Dependencies/integration:** validates translation of `<ssl verify='no'>` and `<cookies>` into curl driver options.
- **Risks/study:** Sensitive to exact URL construction and default port inclusion (`:443`).

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/network-http-curlopts.xml`
- **Purpose:** XML input for HTTPS curlopts scenario.
- **Symbols/config:** protocol https, host, ssl verify no, two cookies.
- **Dependencies/integration:** parsed into a single https storage node with additional curl keys.
- **Risks/study:** Cookie elements must concatenate correctly (`name=value; ...`).

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/network-http-noopts-srconly.json`
- **Purpose:** Source-only baseline for HTTPS network source.
- **Symbols/config:** URL only, no curl extras.
- **Dependencies/integration:** backing string is plain `https://...`.
- **Risks/study:** contrasting case versus curlopts json-wrapped backing string.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/network-http-noopts.json`
- **Purpose:** Full JSON for qcow2 over plain HTTPS.
- **Symbols/config:** storage node just `driver=https`, `url=...`.
- **Dependencies/integration:** minimal network protocol mapping.
- **Risks/study:** ensures no accidental default ssl/cookie keys are injected.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/network-http-noopts.xml`
- **Purpose:** XML source for plain HTTPS network disk.
- **Symbols/config:** `<source protocol='https' name='/something'><host .../>`.
- **Dependencies/integration:** tests URL assembly from host + name.
- **Risks/study:** Name path handling (`/something`) is key for correct URL join.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/network-nbd-tls-srconly.json`
- **Purpose:** Source-only for NBD + TLS-enabled disk.
- **Symbols/config:** `driver=nbd`, inet server host/port.
- **Dependencies/integration:** backing string remains plain `nbd://...` in source-only mode.
- **Risks/study:** TLS material is private object metadata, absent from source-only.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/network-nbd-tls.json`
- **Purpose:** Full JSON for NBD with TLS credentials object alias.
- **Symbols/config:** storage node includes `"tls-creds":"node-a-s-tls0"`.
- **Dependencies/integration:** validates extraction of private `<TLSx509 alias=...>` into blockdev key.
- **Risks/study:** Alias mis-generation breaks TLS object wiring at runtime.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/network-nbd-tls.xml`
- **Purpose:** XML input for NBD TLS case.
- **Symbols/config:** `<source protocol='nbd' tls='yes'>` plus private `<objects><TLSx509 .../>`.
- **Dependencies/integration:** source of `tls-creds` mapping in JSON.
- **Risks/study:** TLS enable flag and object alias both required.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/network-qcow2-backing-chain-cache-unsafe-srconly.json`
- **Purpose:** Source-only for network-backed chain: RBD head + iSCSI backing.
- **Symbols/config:** RBD pool/image with 2 hosts; iSCSI portal/target/lun.
- **Dependencies/integration:** RBD backing string uses `json:{file:{...}}`; iSCSI uses URI.
- **Risks/study:** Mixed protocol serialization paths are a frequent regression surface.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/network-qcow2-backing-chain-cache-unsafe.json`
- **Purpose:** Full JSON for RBD qcow2 with iSCSI backing and unsafe cache.
- **Symbols/config:** cache unsafe on all nodes; RBD auth mapped to `user`, `auth-client-required`, `key-secret`.
- **Dependencies/integration:** exercises network auth + cache + backing-chain interactions.
- **Risks/study:** Node-name reuse (`node-b-f`) appears in multiple roles; can hide graph mistakes if not inspected carefully.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/network-qcow2-backing-chain-cache-unsafe.xml`
- **Purpose:** XML input for above mixed network/auth/cache chain.
- **Symbols/config:** `<source protocol='rbd'>` with `<auth>`, backing `<source protocol='iscsi'>`, `cache='unsafe'`.
- **Dependencies/integration:** drives credential secret alias generation and protocol-specific source parsing.
- **Risks/study:** iSCSI target path parsing and RBD auth usage mapping are both sensitive.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/network-qcow2-backing-chain-encryption_auth-srconly.json`
- **Purpose:** Source-only for encrypted+authenticated network chain.
- **Symbols/config:** RBD source + iSCSI source with IQN target name.
- **Dependencies/integration:** confirms encoding of iSCSI IQN (`:` escaped in URI) in backing string.
- **Risks/study:** URI escaping is easy to regress.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/network-qcow2-backing-chain-encryption_auth.json`
- **Purpose:** Full JSON for network chain with LUKS encryption and protocol auth on both layers.
- **Symbols/config:** format nodes include `encrypt` with key-secret; RBD has ceph auth secret; iSCSI has CHAP-style user/password secret.
- **Dependencies/integration:** high-coverage fixture for simultaneous encryption + auth + backing chain.
- **Risks/study:** Secret alias consistency across layers is critical; nodename reuse again can obscure linkage issues.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/network-qcow2-backing-chain-encryption_auth.xml`
- **Purpose:** XML input combining RBD + iSCSI, each with encryption/auth metadata.
- **Symbols/config:** source/backing both include `<encryption format='luks'>`; per-protocol `<auth>` blocks.
- **Dependencies/integration:** maps to JSON `encrypt`, `key-secret`, and protocol auth fields.
- **Risks/study:** Complex fixture; best for studying precedence and layering rules.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/nodename-long-format.xml`
- **Purpose:** Negative/edge XML fixture for overlong format nodename.
- **Symbols/config:** format nodename length 32 (`0123456789ABCDEF0123456789ABCDEF`).
- **Dependencies/integration:** likely consumed by validation tests for node-name length constraints.
- **Risks/study:** No paired JSON suggests expected parse/validation failure path.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/nodename-long-protocol.xml`
- **Purpose:** Edge fixture for overlong storage/protocol nodename.
- **Symbols/config:** storage nodename length 33 (`...ABCDEF0`).
- **Dependencies/integration:** likely length-limit validation for protocol/storage node names.
- **Risks/study:** Also lacks expected JSON, indicating error-case testing.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/nvme-raw-noopts-srconly.json`
- **Purpose:** Source-only for NVMe passthrough-like block source.
- **Symbols/config:** `driver=nvme`, `device=0000:01:00.0`, `namespace=1`; backing string json-wrapped.
- **Dependencies/integration:** verifies PCI address+namespace mapping into QEMU nvme file driver object.
- **Risks/study:** NVMe uses structured JSON backing string, not path URI.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/nvme-raw-noopts.json`
- **Purpose:** Full JSON for raw-on-NVMe source.
- **Symbols/config:** raw format node over nvme storage node with defaults.
- **Dependencies/integration:** covers non-file, non-network storage backend in block graph.
- **Risks/study:** Shared nodename format/storage again exercises edge behavior.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/xml2json/nvme-raw-noopts.xml`
- **Purpose:** XML input for NVMe source conversion.
- **Symbols/config:** `<disk type='nvme'>`, `<source type='pci' namespace='1'>` + PCI address tuple.
- **Dependencies/integration:** parser translates PCI fields into canonical `0000:01:00.0` device string.
- **Risks/study:** Address normalization is a potential incompatibility hotspot.


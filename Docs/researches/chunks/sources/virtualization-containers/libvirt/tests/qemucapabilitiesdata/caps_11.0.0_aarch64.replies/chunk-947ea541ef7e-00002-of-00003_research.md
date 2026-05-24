### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_aarch64.replies` (CHUNK `chunk-947ea541ef7e-00002-of-00003`)

**Purpose**
- Mid-file capture of QMP reply fixtures for libvirt capability probing against QEMU `11.0.0` on `aarch64`.
- Primarily includes a large `query-qmp-schema` type table, plus replies for `query-accelerators` and the start of `qom-list-types`.

**Important symbols / configuration in this chunk**
- **Schema type graph (numeric IDs `431`..`817`)**: dense set of QAPI enums/objects/alternates used by libvirt’s parser.
- **Migration-related schema**:
  - State enum (`442`), stats objects (`443`..`445`), migration capabilities enum (`446`), multifd/compression (`447`), channels (`453`, `676`, `677`), dirty-rate and block migration action structures (`455`..`459`, `678`..`688`).
- **Object model / backend capability surface**:
  - Object-type enum (`472`) includes `iommufd`, `iothread`, memory backends, TLS creds, `secret`, `dbus-vmstate`, and unstable `x-*` entries.
- **Confidential guest / security**:
  - SEV/SEV-SNP/TDX-related objects (`508`..`510`, `547`..`550`, `589`, `592`) and crypto/keyslot/block encryption schema (`612`..`767`, `798`..`808`).
- **Memory and NUMA**:
  - Memory backend option structs (`496`..`500`), NUMA/HMAT/cache/topology structures (`523`..`529`, `707`..`711`).
- **Chardev/audio/input**:
  - Chardev backend enum (`643`) and backend config objects (`768`..`782`);
  - Audio backend enum (`553`) and per-backend params (`554`..`565`, `713`..`720`);
  - Input/key/button/touch enums (`785`, `809`..`811`).
- **`query-accelerators` result**:
  - `enabled: "kvm"`, `present: ["kvm","qtest","tcg"]`.
- **`qom-list-types` (partial, very long)**:
  - Large runtime type inventory including many ARM/aarch64 machine/device types, virt machine versions (e.g. `virt-11.0-machine`), vfio/virtio/vhost families, memory backends, and object helpers.

**Dependencies**
- Depends on QEMU build-time feature set and runtime QMP introspection commands:
  - `query-qmp-schema`
  - `query-accelerators`
  - `qom-list-types`
- Consumed by libvirt test code that parses capability fixtures under `qemucapabilitiesdata`.

**Integration role**
- Acts as a golden fixture for regression tests of libvirt’s QEMU capability detection logic on aarch64.
- Bridges raw QMP schema/type inventory to libvirt feature flags (migration modes, memory backends, confidential guest support, device/object availability).

**Risks / fragility**
- Numeric schema IDs are opaque and cross-reference many types outside this chunk (e.g., `0`, `62`), so partial analysis can miss full semantics.
- Contains **`unstable`** and **`deprecated`** feature markers; parser behavior must avoid overcommitting to unstable fields.
- `qom-list-types` is highly build/config dependent and very large; fixture drift likely when QEMU config/options change.
- Chunk is truncated mid-list, so end-state of `qom-list-types` reply is not visible here.

**Study notes**
- Best read as capability domains, not raw numeric order: migration, block, memory/NUMA, security, chardev/audio/input.
- Use `query-accelerators` + `qom-list-types` together: accelerator availability plus concrete object/type presence.
- For follow-up chunks, resolve unresolved type references and confirm any libvirt feature flags derived from `x-*` or deprecated entries.

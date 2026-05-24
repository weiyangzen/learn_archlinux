## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64+sgx.replies` (chunk 4/4)

**Purpose**
- This chunk is QMP reply fixture data used by libvirt capability tests for QEMU `11.0.0` on `x86_64`.
- It captures CPU/machine capability snapshots and model-expansion behavior, including host passthrough and migratability toggles.

**Important symbols/configuration**
- QMP commands present: `qmp_capabilities`, `query-cpu-definitions`, `query-cpu-model-expansion`, `query-machines`.
- `query-cpu-model-expansion` variants shown:
  - `model=host`, `type=full`
  - `model=host` with `props: {migratable:false, hv-passthrough:true}`
  - `model=max`, `type=static` and `type=full`
- CPU feature surface is very large; includes security/mitigation flags (`spec-ctrl`, `ibpb`, `stibp`, `ssbd`, etc.), virtualization flags (`svm`, `npt`, many `vmx-*` false), and vector/ISA flags (AVX/AVX512 subsets).
- Host identity in this chunk: `vendor=AuthenticAMD`, `model-id="AMD Ryzen 9 9950X 16-Core Processor"`.

**Dependencies**
- Tied to QEMU’s QMP schema and x86 CPU model database for this version.
- Consumed by libvirt test logic that parses CPU feature maps, aliases, and machine-type metadata.

**Integration role**
- Provides deterministic “known-good” replies for libvirt’s capability detection path.
- Validates how libvirt interprets:
  - model aliases and `unavailable-features` from `query-cpu-definitions`
  - host/max expansion semantics
  - machine-type defaults/deprecation (`pc-i440fx-*`, `pc-q35-*`, aliases `pc`/`q35`, `cpu-max`).

**Risks / fragility**
- High brittleness: massive generated maps and long feature lists are easy to drift when QEMU updates.
- Ordering/ID assumptions can break tests if command/reply ordering changes.
- Feature-state deltas across expansions (for example around `invtsc` and Hyper-V flags when `hv-passthrough` is enabled) can cause subtle regression if assertions are too strict.
- Filename includes `+sgx`, but SGX-related flags are largely false in this chunk; tests must avoid over-assuming SGX availability from filename alone.

**Study notes**
- Compare `libvirt-51` vs `libvirt-52` to isolate exact effect of `hv-passthrough=true` and `migratable=false`.
- Compare `max` static/full expansions to understand which properties are synthetic/defaulted versus runtime/host-shaped.
- Treat `query-cpu-definitions` as the compatibility baseline (aliases + unavailable feature contracts) and `query-machines` as machine-policy context.

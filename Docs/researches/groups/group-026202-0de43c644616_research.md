### FILE: `sources/multimedia/sof/tools/topology/topology2/include/components/crossover/coef_2way_48000_200_0_1.conf`

- **Purpose:** Prebaked IPC4 crossover control blob for a **2-way** split at **48 kHz** with one cutoff (`200 Hz`), mapped to output pins `0,1`.
- **Important symbols/configuration:**  
  `Object.Base.data."crossover_config"` holds raw bytes only. The blob starts with `SOF4` magic (`0x34464F53`), then an ABI header, then `sof_crossover_config`.  
  Payload fields decode as `size=0x60 (96)`, `num_sinks=2`, `assign_sink=[0,1,0,0]`, followed by **2** biquad entries (`(num_sinks-1)*2`), each 7 words (`a2,a1,b2,b1,b0,shift,gain`).
- **Dependencies:** Consumed by SOF crossover module structs (`sof_abi_hdr`, `sof_crossover_config`, `sof_eq_iir_biquad`) and selected in topology2 via bytes control include.
- **Integration role:** This is the default crossover preset path when `EFX_CROSSOVER_PARAMS=2way` in the crossover development topology flow.
- **Risks:** Rate/cutoff assumptions are fixed (48k/200); wrong sink assignment or IPC mismatch causes config validation/route failure; manual hex edits are fragile.
- **Study notes:** Regenerated from `src/audio/crossover/tune/sof_example_crossover.m` via IPC4 blob path (`sof_crossover_build_blob(..., ipc_ver=4)`), not hand-authored.

### FILE: `sources/multimedia/sof/tools/topology/topology2/include/components/crossover/coef_3way_48000_200_1000_0_1_2.conf`

- **Purpose:** IPC4 crossover blob for **3-way** split at **48 kHz** with cutoffs `200 Hz` and `1000 Hz`, mapped to output pins `0,1,2`.
- **Important symbols/configuration:**  
  Same container key and ABI style (`SOF4`). Payload shows `size=0xD0 (208)`, `num_sinks=3`, `assign_sink=[0,1,2,0]`.  
  Coefficient block contains **6** biquads (`(3-way uses 3 LR4 pairs => 6 sections)`).
- **Dependencies:** Same crossover ABI/module path as above; topology inclusion controlled by `IncludeByKey.EFX_CROSSOVER_PARAMS`.
- **Integration role:** Selected when building/running the crossover test topology with `EFX_CROSSOVER_PARAMS=3way`.
- **Risks:** Assignment must match actual IPC4 output pin indices; same byte size as 4-way can mislead reviewers; coefficient ordering is positional and easy to break.
- **Study notes:** Pattern matches tuning script behavior where 3/4-way both emit 3 LP/HP pairs; repeated coefficient pairs here are consistent with the scripted 3-way structure/phase-alignment design.

### FILE: `sources/multimedia/sof/tools/topology/topology2/include/components/crossover/coef_4way_48000_200_1000_3000_0_1_2_3.conf`

- **Purpose:** IPC4 crossover blob for **4-way** split at **48 kHz** with cutoffs `200/1000/3000 Hz`, mapped to pins `0,1,2,3`.
- **Important symbols/configuration:**  
  Same `crossover_config` byte container and `SOF4` ABI header. Payload is `size=0xD0 (208)`, `num_sinks=4`, `assign_sink=[0,1,2,3]`.  
  Coefficients are again **6** biquads (3 LR4 LP/HP pairs), with three distinct cutoff-derived coefficient groups.
- **Dependencies:** Parsed by crossover component init/validation path and tied to IPC4 base config pin indexing.
- **Integration role:** `EFX_CROSSOVER_PARAMS=4way` option in topology2 bytes control include list.
- **Risks:** Although 4-way, payload size equals 3-way (by design), so incorrect “size-based” assumptions are possible; wrong pin map breaks sink assignment checks.
- **Study notes:** Filename encodes full tuning tuple (`ways`, `fs`, cutoff list, sink IDs). For updates, regenerate from tuning scripts instead of patching hex to preserve ABI/header correctness.

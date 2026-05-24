# Research: sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/eq_fir/README.md

Source group: `group-023059-37db2e4cd70e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/eq_fir/README.md`

**Purpose**
- Minimal provenance/build note for FIR EQ blobs in this directory.
- Documents that blobs were exported from SOF tooling, not handwritten.

**Important symbols/configuration**
- References SOF project: `https://github.com/thesofproject/sof`.
- Export workflow command:
  - `cd tools/tune/eq`
  - `octave --no-window-system example_fir_eq.m`
- Implies generation is tied to the `example_fir_eq.m` script behavior/version.

**Dependencies**
- GNU Octave runtime.
- SOF source tree containing `tools/tune/eq/example_fir_eq.m`.

**Integration role**
- Acts as the reproducibility pointer for binary assets under `eq_fir/` used by SOF IPC4 UCM data.

**Risks**
- No pinned SOF commit/version; regenerated blobs may differ across upstream revisions.
- No parameter documentation (filter taps/coefficients/sample-rate assumptions) in this file.

**Study notes**
- For deterministic research, pair this with a specific SOF commit hash and script output metadata.
- Trace where `pass.bin` is referenced by UCM/Topologies to confirm runtime loading path.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/eq_fir/pass.bin`

**Purpose**
- Binary FIR EQ blob asset (filename suggests “pass”/pass-through profile) for SOF IPC4 pipelines.

**Important symbols/configuration**
- File size: `96` bytes.
- Contains ASCII magic/signature: `SOF4` at offset `0x08`.
- Leading bytes include structured-looking fields (little-endian words), e.g.:
  - `03 00 00 00`
  - `58 00 00 00` (matches 88 decimal, likely internal length/section size)
  - `38 00 00 00` appears more than once
- Mostly zeroed payload with a few nonzero control-like words (`ff ff ff ff`, `04 00 ff ff`, `00 40 00 00`).

**Dependencies**
- Consumer is SOF IPC4 firmware/driver path that parses this blob format.
- Generation dependency inferred from README: SOF Octave tool `example_fir_eq.m`.

**Integration role**
- Packaged data blob in `alsa-ucm-conf` tree; likely selected by UCM/topology components for EQ stage configuration.

**Risks**
- Opaque binary with no sidecar schema/version comment in-repo; hard to audit behavior changes.
- If SOF blob format evolves, stale binaries may parse differently or fail.
- Without mapping docs, accidental replacement/regeneration can introduce silent audio-path changes.

**Study notes**
- Next step is to map these fields to SOF IPC4 EQ/FIR blob structs in SOF source.
- Compare against other blobs in sibling directories to identify stable header/layout patterns.


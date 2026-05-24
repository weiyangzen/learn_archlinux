# Research: sources/multimedia/sof/installer/tests/staging_sofIPC4_ref.txt

Source group: `group-025690-501cdebaea2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/installer/tests/staging_sofIPC4_ref.txt`

- **Purpose**: Reference fixture describing the expected staged file layout for SOF IPC4 installer tests, including both top-level artifacts and a `community/` mirror.
- **Important symbols/configuration**:  
  - Platform families represented: `tgl`, `tgl-h`, `adl`, `adl-s`, `rpl`, `rpl-s`.  
  - `.ldc` files for `adl*` and `rpl*` are symlinked to `tgl*` variants (`sof-adl.ldc -> sof-tgl.ldc`, etc.), showing shared config binaries across generations.  
  - Top-level `.ri` files symlink into `intel-signed/` (canonical signed firmware source).  
  - `community/` contains local `.ri` files and intra-community symlinks (`adl*`/`rpl*` -> `tgl*`), acting as an alternate source set.
- **Dependencies**: Relies on symlink correctness and existence of `intel-signed/*` targets plus `community/*` targets; test behavior depends on filesystem link semantics.
- **Integration role**: Acts as a golden tree snapshot for installer validation (likely compared against produced staging trees in tests).
- **Risks**:  
  - Broken symlinks or platform rename drift will invalidate fixture-based tests.  
  - Implicit aliasing (`adl`/`rpl` to `tgl`) can hide platform-specific divergence if upstream packaging changes.  
  - Cross-filesystem or archive tooling that dereferences links differently may cause false failures.
- **Study notes**:  
  - Verify whether tests assert exact symlink targets vs only filenames.  
  - Track IPC4 platform mapping assumptions in one place; this file encodes key compatibility policy.  
  - Compare with runtime installer logic to ensure `community` and `intel-signed` precedence is consistent.

### `sources/multimedia/sof/installer/tests/staging_sof_ref.txt`

- **Purpose**: Minimal reference fixture for non-IPC4 SOF staging test output.
- **Important symbols/configuration**: Contains exactly two artifacts: `sof-imx8m.ldc` and `sof-imx8m.ri` (no subdirectories, no symlinks).
- **Dependencies**: Depends on direct file presence only; simpler than IPC4 fixture because no link graph is encoded.
- **Integration role**: Baseline expected tree for `imx8m` staging path in installer tests.
- **Risks**:  
  - Fixture may become stale if packaging introduces signed/community split or symlinked variants for `imx8m`.  
  - Low structural complexity means tests may miss installer regressions related to link handling.
- **Study notes**:  
  - Use this as a control case when diagnosing failures in the more complex IPC4 fixture.  
  - Confirm whether `imx8m` intentionally bypasses signed/community structure or this is legacy coverage.


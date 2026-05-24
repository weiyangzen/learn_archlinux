# Research: sources/multimedia/libcamera/utils/tuning/libtuning/modules/awb/__init__.py

Source group: `group-025512-d2b4271d0d84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/utils/tuning/libtuning/modules/awb/__init__.py`
**Purpose**
- Package export surface for AWB tuning modules.

**Important symbols/configuration**
- Re-exports:
  - `AWB` from `libtuning.modules.awb.awb`
  - `AWBRkISP1` from `libtuning.modules.awb.rkisp1`
- No runtime config logic here.

**Dependencies**
- Internal module imports only (`awb.py`, `rkisp1.py`).

**Integration role**
- Lets callers import AWB classes from the package root (`libtuning.modules.awb`) instead of file-level paths.

**Risks**
- Minimal; mostly import-path stability risk if files/classes are renamed.

**Study notes**
- Treat as package API boundary; check downstream imports to see which class (`AWB` vs `AWBRkISP1`) is expected.

---

### `sources/multimedia/libcamera/utils/tuning/libtuning/modules/awb/awb.py`
**Purpose**
- Defines base AWB tuning module logic (`AWB`) shared by platform-specific subclasses.

**Important symbols/configuration**
- Class constants:
  - `type = 'awb'`
  - `hr_name = 'AWB (Base)'`
  - `out_name = 'GenericAWB'`
- `__init__(*, debug: list)`: stores debug list, delegates to base `Module`.
- `do_calculation(images)`:
  - Logs start.
  - Filters to images with `img.macbeth is not None`.
  - Calls `libtuning.ctt_awb.awb(imgs, None, None, False)`.
  - Reshapes returned `ct_curve` into Nx3.
  - Converts each row to output gain entries:
    - `ct` as int from column 0
    - gains as inverse of columns 1 and 2 (`1/v[1]`, `1/v[2]`)
  - Returns dict with `colourGains`, `transversePos`, `transverseNeg`.

**Dependencies**
- `logging`
- `numpy` (`reshape`)
- Internal base class `Module` (`..module`)
- External/internal AWB calculation function `libtuning.ctt_awb.awb`

**Integration role**
- Core computation provider used by specialized AWB modules (e.g., rkisp1) during tuning output generation.

**Risks**
- Assumes valid `ct_curve` shape/content; malformed output from `ctt_awb.awb` will fail reshape/indexing.
- Potential divide-by-zero in gain inversion if `v[1]` or `v[2]` is zero.
- If no Macbeth-tagged images exist, behavior depends on `ctt_awb.awb` handling empty `imgs`.
- `debug` captured but unused in this file (possible incomplete debug path or future hook).

**Study notes**
- Verify contract of `ctt_awb.awb` (input expectations, empty-list behavior, return tuple schema).
- Check `Module` base to understand expected `process`/validation lifecycle.

---

### `sources/multimedia/libcamera/utils/tuning/libtuning/modules/awb/rkisp1.py`
**Purpose**
- rkisp1-specific AWB module that adapts base AWB calculation to rkisp1 output schema and algorithm modes.

**Important symbols/configuration**
- `AWBRkISP1(AWB)` overrides metadata:
  - `hr_name = 'AWB (RkISP1)'`
  - `out_name = 'Awb'`
- `validate_config(...) -> True`: currently permissive (no checks).
- `process(config, images, outputs)`:
  - Requires `config['general']['awb']`; otherwise raises `ValueError`.
  - Reads `algorithm = awb_config['algorithm']`.
  - Always computes `data = self.do_calculation(images)`.
  - Mode handling:
    - `grey`: include only `colourGains`.
    - `bayes`: include `AwbMode`, `priors`, plus all computed data.
    - else: raises `ValueError` for unknown algorithm.

**Dependencies**
- Inherits from local `.awb.AWB`.
- Relies on config structure under `general.awb`.

**Integration role**
- Concrete module likely selected by rkisp1 tuning pipeline to emit driver/IPA-consumable AWB block.

**Risks**
- `validate_config` does not enforce required keys, so failures occur later in `process` (`KeyError`/`ValueError`).
- `outputs` parameter is unused, suggesting either interface conformity only or missing integration usage.
- `do_calculation` is executed even for unsupported algorithms before error is raised (wasted compute).
- Bayes path assumes `AwbMode` and `priors` exist; missing keys will raise `KeyError`.

**Study notes**
- Cross-check expected rkisp1 schema for `Awb` block fields (`colourGains`, `AwbMode`, `priors`, transverse fields).
- Consider tightening `validate_config` to front-load schema validation and clearer errors.


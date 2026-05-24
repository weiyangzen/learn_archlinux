## `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait` (chunk `chunk-fae06aa01f67-00005-of-00016`)

- **Purpose (inferred):** Binary cursor-theme asset for the `wait` cursor used by Mutter test data. This chunk appears to be frame/pixel payload rather than code.
- **Observed structure:** Repeating blocks of little-endian integers and grayscale-like byte runs suggest animated image records at multiple sizes.
- **Important symbols/config-like fields (inferred from recurring header-like bytes):** Repeated sequences include values consistent with image chunk metadata such as `width=64`, `height=64`, `xhot=30`, `yhot=29`, `delay=16` (likely animation timing/hotspot for a 64x64 frame).
- **Data characteristics:** Strong repetition and radial/intensity ramps imply anti-aliased spinner/wait artwork across many frames; likely ARGB pixel data.
- **Dependencies:** Not source-code dependencies; consumed by cursor loaders/toolkits (Xcursor-compatible consumers) during Mutter test execution.
- **Integration role:** Provides deterministic cursor visuals for tests under `src/tests/xcursors/default/cursors/`; helps validate cursor loading/rendering/animation behavior.
- **Risks:**  
  - Binary asset is hard to review in diffs and easy to corrupt silently.  
  - Hotspot/timing metadata mistakes can cause behavioral regressions without compile errors.  
  - Large repeated payload increases repository weight and can hide accidental duplication.
- **Study notes:**  
  - Treat this as generated/binary format; inspect with cursor tools (e.g., dump headers/frames) rather than raw text.  
  - Verify frame count, per-frame delay, and hotspot consistency across all chunks before editing/replacing.  
  - If changes are needed, regenerate from source images/tooling and compare decoded metadata, not raw bytes.

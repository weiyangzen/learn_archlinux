# Research: sources/arch-packaging/mkinitcpio/install/strip

- Purpose: Reduces final image size by stripping symbols/debug data from files in `BUILDROOT` before archive/compression.
- Important symbols/config: Walks writable files with `find`; classifies via `file -bi`; uses targeted strip modes: shared libs `--strip-unneeded`, archives/objects `--strip-debug`, executables/PIE `--strip-all`.
- Dependencies: `file`, `strip`, writable buildroot files.
- Integration role: Final optimization hook intended to run last so later-added binaries are not missed.
- Risks: Stripping can remove symbols needed for debugging/postmortem; incorrect file-type detection could alter unexpected files.
- Study notes: Explicitly documented as end-of-pipeline optimization step.

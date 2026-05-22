# Research: sources/base-system/btrfs-progs/Documentation/ch-compression.rst
- Purpose: Detailed reference for Btrfs compression behavior and operational tuning.
- Important symbols/config: Algorithms (`zlib`, `lzo`, `zstd`), mount/property controls (`compress`, `compress-force`, levels), heuristics, and recompression/defrag interactions.
- Dependencies: Kernel compression support, workload IO characteristics, CPU budget, and chosen block sizes.
- Integration role: Performance-capacity tuning layer that affects write amplification, space usage, and restore/send behavior.
- Risks: Overaggressive compression policy can hurt latency-sensitive workloads; inconsistent policy across datasets complicates predictability.
- Study notes: Benchmark by workload class and use per-subvolume/file policy where mixed access patterns exist.


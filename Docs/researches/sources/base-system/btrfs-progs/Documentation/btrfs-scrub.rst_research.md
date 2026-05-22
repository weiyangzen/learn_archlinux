# Research: sources/base-system/btrfs-progs/Documentation/btrfs-scrub.rst
- Purpose: Documentation for online data/metadata checksum verification and repair (`scrub`) across Btrfs devices.
- Important symbols/config: `start`, `status`, `cancel`, `resume`; throttling/IO-priority controls, background mode, progress persistence, and per-device operation.
- Dependencies: Requires mounted filesystem and benefits from redundancy (RAID/mirrors) for automatic repair on checksum mismatch.
- Integration role: Preventive integrity maintenance and early media fault detection; complements SMART/device stats and regular backups.
- Risks: On single-profile data without redundancy, scrub detects but may not repair; heavy scrub on busy systems can affect latency.
- Study notes: Schedule recurring scrub windows and review uncorrectable error counters as SLO signals.


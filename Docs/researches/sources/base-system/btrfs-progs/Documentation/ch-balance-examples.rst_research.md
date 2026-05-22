# Research: sources/base-system/btrfs-progs/Documentation/ch-balance-examples.rst
- Purpose: Practical examples for composing `btrfs balance` commands using common filter combinations.
- Important symbols/config: Example patterns for data/metadata/system profiles, usage-threshold relocation, selective device targeting, and convert workflows.
- Dependencies: Requires understanding of chunk profiles and available free workspace for relocation.
- Integration role: Operator playbook layer translating abstract filter syntax into safe execution patterns.
- Risks: Copying examples without adapting to actual allocation state can trigger unnecessary churn or ENOSPC-like pressure.
- Study notes: Use examples as templates, then validate with `filesystem usage` and dry operational reasoning before execution.


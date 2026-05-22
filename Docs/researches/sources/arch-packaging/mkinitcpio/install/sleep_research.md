# Research: sources/arch-packaging/mkinitcpio/install/sleep

- Purpose: Adds a runtime delay/poll capability in early init process.
- Important symbols/config: Only `add_runscript`; behavior controlled at boot by `sleeptime=` and optional `sleepdevice=` kernel parameters.
- Dependencies: Corresponding runtime script implementation provided by mkinitcpio hook infrastructure.
- Integration role: Troubleshooting/timing hook, useful for race mitigation while debugging boot device availability.
- Risks: Adds intentional boot delay; misuse can hide underlying ordering problems.
- Study notes: Minimal installer, behavior entirely deferred to runtime script semantics.

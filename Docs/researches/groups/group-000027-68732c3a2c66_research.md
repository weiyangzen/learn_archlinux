# Group Research Trace: `group-000027-68732c3a2c66`

## Scope summary
This group covers the `archinstall.lib.models` layer for installer configuration/state modeling. The set includes API aggregation (`__init__`), general config contract (`SubConfig`), user/auth/profile/application settings, networking/mirror/package models, and the large storage domain (`device.py`) handling partition/LVM/encryption schemas and validation.

## Cross-file integration observations
- Most modules implement `SubConfig` with a common `json()` + `summary()` contract used by higher-level configuration orchestration.
- Several files include backward-compat parsing branches (`old_audio_config`, `custom_mirrors`, `!password`, legacy bootloader value normalization).
- `device.py` is the densest integration point and depends on real system/device abstractions (`parted`, `device_handler`, `lsblk`-typed model), making it a key risk center.
- User-facing text heavily relies on `tr(...)`; data models and UI copy are partially coupled.

## Per-file docs written
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/models/__init__.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/models/application.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/models/authentication.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/models/bootloader.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/models/config.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/models/device.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/models/locale.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/models/mirrors.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/models/network.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/models/package_types.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/models/packages.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/models/pacman.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/models/profile.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/models/users.py_research.md`

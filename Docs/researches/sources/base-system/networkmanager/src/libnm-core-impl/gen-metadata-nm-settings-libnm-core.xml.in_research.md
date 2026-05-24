# Research: sources/base-system/networkmanager/src/libnm-core-impl/gen-metadata-nm-settings-libnm-core.xml.in

Source group: `group-004012-cc5a3de29760`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/networkmanager/src/libnm-core-impl/README.md](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-core-impl/README.md)
- Purpose: Defines `libnm-core-impl` as the statically linked subset of `libnm` used by NetworkManager core.
- Important symbols/configuration: Distinguishes `libnm-core-public` (public API implemented here) vs `libnm-core-intern` (internal API for static linkers only).
- Dependencies: Tied directly to `libnm` and NetworkManager core build/link model.
- Integration role: Architectural boundary doc that controls who may link/include this directory.
- Risks: Violating include/link constraints can create layering breaks and accidental internal API coupling.
- Study notes: Treat this as a contract for dependency direction, not just descriptive docs.

### [sources/base-system/networkmanager/src/libnm-core-impl/gen-metadata-nm-settings-libnm-core.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-core-impl/gen-metadata-nm-settings-libnm-core.c)
- Purpose: Generates XML metadata for all known NM settings/properties, including D-Bus types, deprecation, and secret annotations.
- Important symbols/configuration: `_xml_escape_attr()`, `_indent_level()`, loop over `_NM_META_SETTING_TYPE_NUM`, `nm_meta_setting_infos`, `nmtst_sett_info_settings()`, ethtool special-case (`is-setting-option="1"`).
- Dependencies: GLib/GObject metadata (`GType`, `GParamSpec`), internal setting metadata tables, ethtool ID tables.
- Integration role: Source of truth generator for `gen-metadata-nm-settings-libnm-core.xml`; used by docs/test pipeline.
- Risks: Any metadata table mismatch or missing special-case logic (notably ethtool) yields incorrect docs/tooling output.
- Study notes: Follow the per-property attribute emission order to understand how docs fields map to runtime metadata.

### [sources/base-system/networkmanager/src/libnm-core-impl/gen-metadata-nm-settings-libnm-core.xml.in](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-core-impl/gen-metadata-nm-settings-libnm-core.xml.in)
- Purpose: Checked-in generated snapshot of setting/property metadata consumed when docs generation is not run.
- Important symbols/configuration: `<setting name=... gtype=...>` and `<property ...>` attributes (`dbus-type`, `gprop-type`, `is-secret`, `is-deprecated`, `dbus-deprecated`, `is-setting-option`).
- Dependencies: Must stay synchronized with generator output and internal metadata tables.
- Integration role: Build/test artifact baseline; also a broad catalog of connection schema surface.
- Risks: Manual edits can drift from generated truth; stale snapshot can silently mislead downstream consumers.
- Study notes: Useful for schema auditing (deprecated fields, secret handling, D-Bus vs GObject type differences).

### [sources/base-system/networkmanager/src/libnm-core-impl/meson.build](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-core-impl/meson.build)
- Purpose: Builds `libnm-core-impl` static library, declares all setting/core source files, and wires metadata generator targets.
- Important symbols/configuration: `libnm_core_settings_sources`, `libnm_core_impl_sources`, `static_library('nm-core-impl', ...)`, `enable_docs` conditional for generated XML/test.
- Dependencies: Links against core internal/public deps (`libnm_core_public_dep`, `uuid_dep`, `dl_dep`) plus many internal libs for generator executable.
- Integration role: Central build orchestration for this submodule and its generated metadata validation.
- Risks: Missing source list updates break new setting integration; docs-disabled path may mask generator drift until docs-enabled CI/test.
- Study notes: The `check-compare-generated.sh` test is the key guardrail for metadata reproducibility.

### [sources/base-system/networkmanager/src/libnm-core-impl/nm-connection-private.h](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-core-impl/nm-connection-private.h)
- Purpose: Internal-only declarations for `NMConnection` helper/verification/normalization routines.
- Important symbols/configuration: Compile guard `NM_NETWORKMANAGER_COMPILATION_WITH_LIBNM_CORE_PRIVATE`; prototypes for port-type detection, bluetooth type detection, interface-name checks, OVS interface type verify, address/secondary validators.
- Dependencies: `nm-setting.h`, `nm-connection.h`, private setting types (`NMSettingOvsInterface`, etc.).
- Integration role: Shared private API between `nm-connection.c` and other internal core components.
- Risks: Not ABI-stable; misuse outside allowed compilation mode can break builds or behavior.
- Study notes: Good index for where normalization/verification logic hooks into other modules.

### [sources/base-system/networkmanager/src/libnm-core-impl/nm-connection.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-core-impl/nm-connection.c)
- Purpose: Core implementation of `NMConnection`: setting storage, mutation, compare/diff, verify/normalize, secret lifecycle, serialization, and typed accessors.
- Important symbols/configuration: `NM_CONNECTION_GET_PRIVATE` storage model, signals (`CHANGED`, `SECRETS_UPDATED`, `SECRETS_CLEARED`), `_nm_connection_replace_settings()`, `_nm_connection_verify()`, `_connection_normalize()`, `nm_connection_to_dbus_full()`.
- Dependencies: Heavy on GLib/GObject/GVariant, meta-setting tables, per-setting internals, UUID/address helpers, D-Bus serialization helpers.
- Integration role: Canonical profile object behavior used by libnm/core for all connection profile parsing/validation/normalization paths.
- Risks: High complexity and many normalization side effects; `nm_connection_dump()` prints secrets; duplicate-setting handling in `_nm_connection_replace_settings()` uses early `break` on duplicate (subtle behavior worth auditing).
- Study notes: Track flow as `replace/deserialize -> verify result enum -> normalize passes -> re-verify`; this sequence explains most profile behavior.

### [sources/base-system/networkmanager/src/libnm-core-impl/nm-default-libnm-core.h](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-core-impl/nm-default-libnm-core.h)
- Purpose: Common default include header for this component, setting compilation mode and shared baseline includes.
- Important symbols/configuration: Redefines `NETWORKMANAGER_COMPILATION` to `NM_NETWORKMANAGER_COMPILATION_LIBNM_CORE`; includes i18n default, version, and error headers.
- Dependencies: `libnm-glib-aux` default header plus `nm-version.h`/`nm-errors.h`.
- Integration role: Ensures consistent compile-time feature/visibility behavior across `libnm-core-impl` C files.
- Risks: Include-order sensitivity if other headers assume a different `NETWORKMANAGER_COMPILATION` mode.
- Study notes: Use this as the first include in implementation units to align internal macro environment.

### [sources/base-system/networkmanager/src/libnm-core-impl/nm-errors.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-core-impl/nm-errors.c)
- Purpose: Defines error quarks and registers enum-based D-Bus error name mappings for NM domains.
- Important symbols/configuration: `NM_CACHED_QUARK_FCN(...)`, `nm_crypto_error_quark()` with static asserts, `register_error_domain()`, `_nm_dbus_errors_init()`.
- Dependencies: GLib quarks/enums and D-Bus error registration APIs; NM D-Bus interface constants and error enum GTypes.
- Integration role: Bridges internal error enums to stable D-Bus error names (`<interface>.<nick>`) for external clients.
- Risks: Enum nick/name mismatch or registration failure would break D-Bus error interoperability.
- Study notes: The static asserts in `nm_crypto_error_quark()` are an explicit compatibility guard between public and internal crypto error enums.


# Research: sources/base-system/networkmanager/src/core/devices/adsl/nm-device-adsl.c

Source group: `group-003950-4bd3e5f9f5d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/core/devices/adsl/meson.build`
- **Purpose**: Builds and installs the ADSL device plugin as a shared module (`nm-device-plugin-adsl`) for NetworkManager core device-factory loading.
- **Important symbols/config**: `shared_module(...)`, `core_plugin_dep`, `ldflags_linker_script_devices`, `nm_plugindir`, `core_plugins += ...`, and export check test `check-local-devices-adsl`.
- **Dependencies**: Source files `nm-atm-manager.c` and `nm-device-adsl.c`; shared linker script settings used by device plugins.
- **Integration role**: Registers this plugin into the core plugin list and validates expected exported symbols via `check_exports`.
- **Risks**: Linker-script/export mismatches can produce runtime plugin load failures even if compilation passes.
- **Study notes**: This file is the activation point for the whole ADSL stack; if plugin isn’t discovered at runtime, start here (install path + export test).

## `sources/base-system/networkmanager/src/core/devices/adsl/nm-atm-manager.c`
- **Purpose**: Implements `NMDeviceFactory` for ATM/ADSL discovery and lifecycle, bridging udev ATM events into NetworkManager `NMDeviceAdsl` objects.
- **Important symbols/config**: `NMAtmManager` (`G_DEFINE_TYPE`), module entrypoint `nm_device_factory_create`, `start`, `handle_uevent`, `adsl_add`, `adsl_remove`, `NM_DEVICE_FACTORY_DECLARE_SETTING_TYPES(NM_SETTING_ADSL_SETTING_NAME)`.
- **Dependencies**: `libudev` + `NMUdevClient`, `nm_platform_sysctl_get_int_checked` (reads `/sys/class/atm/<if>/atmindex`), `nm_device_adsl_new`, `NMDeviceFactory` signals (`DEVICE_ADDED`, `NM_DEVICE_REMOVED`).
- **Integration role**: Enumerates existing ATM devices at startup, listens for `"atm"` add/remove uevents, instantiates/removes ADSL devices and emits factory/device signals used by core device management.
- **Risks**:  
  - Device identification is interface-name based on removal; naming edge cases could detach wrong object if assumptions break.  
  - ATM index/sysfs or driver lookup failures silently skip device creation (logged warning only).  
  - Lifetime safety relies on weak refs + GSList bookkeeping.
- **Study notes**: Clear separation between discovery (`nm-atm-manager`) and activation (`nm-device-adsl`). Good entry point for understanding hotplug path.

## `sources/base-system/networkmanager/src/core/devices/adsl/nm-device-adsl.c`
- **Purpose**: Implements runtime behavior of ADSL devices, especially PPPoA/PPPoE activation over ATM with RFC2684 bridge handling.
- **Important symbols/config**:  
  - Class: `NMDeviceAdsl` (`G_DEFINE_TYPE`) with construct-only property `NM_DEVICE_ADSL_ATM_INDEX`.  
  - Activation flow: `act_stage2_config`, `act_stage3_ip_config`, `deactivate`.  
  - PPP manager hooks: `_ppp_mgr_callback`, `_ppp_mgr_stage3_maybe_ready`, `_ppp_mgr_cleanup`.  
  - PPPoE bridge path: `br2684_create_iface`, `nas_update_timeout_cb`, `pppoe_vcc_config`, `br2684_assign_vcc`.  
  - Carrier polling: `carrier_update_cb` reads `/sys/class/atm/<iface>/carrier`.
- **Dependencies**: Linux ATM kernel APIs (`linux/atmdev.h`, `linux/atmbr2684.h`, `socket/ioctl` with `ATM_NEWBACKENDIF`, `ATM_SETBACKEND`), NetworkManager platform/device/manager subsystems, `NMPppMgr`.
- **Integration role**:  
  - Validates ADSL setting compatibility (rejects IPoATM currently).  
  - For PPPoE, creates/attaches `nasX` br2684 interface then starts PPP on that interface.  
  - For PPPoA, starts PPP directly on ATM iface.  
  - Propagates PPP/IP readiness into NM device IP states and failure reasons.
- **Risks**:  
  - Explicit FIXME: kernel lacks explicit delete for `nasX`; interface lifecycle leakage/cleanup timing is external.  
  - Async timing sensitivity around `nasX` appearance (poll loop capped at 10 tries).  
  - Heavy reliance on kernel ATM/br2684 support; failures map to generic device-failed reasons.  
  - IPoATM path is asserted as protocol possibility but intentionally unsupported in compatibility check.
- **Study notes**: This file encodes most operational complexity; trace activation by protocol branch first (`PPPOA` vs `PPPOE`) before diving into PPP callbacks.

## `sources/base-system/networkmanager/src/core/devices/adsl/nm-device-adsl.h`
- **Purpose**: Public/internal header declaring the ADSL device type and constructor.
- **Important symbols/config**: `NM_TYPE_DEVICE_ADSL`, cast/check macros, property key `NM_DEVICE_ADSL_ATM_INDEX`, `nm_device_adsl_new(...)`.
- **Dependencies**: Base device interface from `devices/nm-device.h`.
- **Integration role**: Contract used by the ATM manager plugin to instantiate typed ADSL devices.
- **Risks**: Minimal; macro/type correctness is foundational for GObject casting and property usage.
- **Study notes**: Small API surface indicates most behavior is intentionally encapsulated in `.c`; constructor args (`udi`, `iface`, `driver`, `atm_index`) reflect discovery-time data flow from udev manager.


# Research: sources/virtualization-containers/podman/vendor/github.com/crc-org/vfkit/pkg/config/bootloader.go

Source group: `group-035193-d8d9d7e599f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/crc-org/vfkit/pkg/config/bootloader.go`

**Purpose**
Defines boot strategy abstractions and concrete bootloader implementations (`linux`, `efi`, `macos`) and converts between structured config and vfkit CLI fragments.

**Important symbols / configuration**
- `type Bootloader interface { FromOptions; ToCmdLine }`: common contract used by VM assembly/parsing.
- `LinuxBootloader`: requires `VmlinuzPath`, `InitrdPath`, `KernelCmdLine`; emits `--kernel`, `--initrd`, `--kernel-cmdline`.
- `EFIBootloader`: `EFIVariableStorePath` plus `CreateVariableStore`; emits `--bootloader efi,...`.
- `MacOSBootloader`: parses paths for machine ID/hardware model/aux image, but `ToCmdLine()` currently returns empty args.
- `BootloaderFromCmdLine(optsStrv)`: factory selecting bootloader type and delegating option parsing.

**Dependencies**
- `fmt`, `strings`.
- Internal option parser shape (`option`, `strvToOptions`) from same package.
- `util.TrimQuotes` for linux `cmdline` cleanup.

**Integration role**
- Called by VM command-line parsing (`--bootloader ...`) and by VM command construction (`ToCmdLine`) to produce boot arguments consumed by vfkit binary.

**Risks / edge cases**
- `MacOSBootloader.ToCmdLine()` is effectively unimplemented; macOS config can parse but not serialize to executable CLI.
- Strict unknown-option failures improve safety but can break forward compatibility with newer vfkit flags.
- Linux bootloader hard-fails if any required field missing; no defaults.

**Study notes**
- Bootloader type token and per-type key names are part of a stable CLI contract (`efi`, `linux`, `macos`).
- EFI `create` is treated as valueless flag; passing `create=something` errors.

---

## FILE: `sources/virtualization-containers/podman/vendor/github.com/crc-org/vfkit/pkg/config/config.go`

**Purpose**
Holds top-level VM model (`VirtualMachine`) and orchestration logic to build vfkit process arguments / `exec.Cmd` from config state.

**Important symbols / configuration**
- `VirtualMachine` fields: `Vcpus`, `Memory` (bytes), `Bootloader`, `Devices`, `Timesync`, `Ignition`, `Nested`.
- `ToCmdLine()`: composes global flags then delegates to `Bootloader.ToCmdLine()` and each device’s `ToCmdLine()`.
- `Cmd(vfkitPath)`: creates `exec.Command` and wires `ExtraFiles` for `VirtioNet` FD-passing mode.
- `roundToMiB`: always rounds memory up to whole MiB.
- `IgnitionNew`: enforces non-empty config and hardcodes `VsockPort=1024`.
- `TimeSync` parse/serialize path: `timesyncFromCmdLine`, `FromOptions`, `ToCmdLine`.
- Generic `FilterDevices[V]` and typed helpers (`VirtioGPUDevices`, `VirtioNetDevices`, etc.).

**Dependencies**
- Standard: `os`, `os/exec`, `strconv`, `strings`, `math`, `fmt`.
- External: `github.com/containers/common/pkg/strongunits` for unit-safe memory handling.
- Internal device/bootloader option parsers and interfaces.

**Integration role**
- Central adapter between high-level API consumers and vfkit CLI execution.
- Supports both direct Go API usage and reconstructed configs from CLI-like inputs.

**Risks / edge cases**
- `Bootloader` is mandatory; missing bootloader aborts command generation.
- `AddDevices`/`AddDevice` perform no semantic validation (duplicates/conflicts possible until later).
- `TimeSync.ToCmdLine()` can emit `--timesync ""` if struct manually created with zero port.
- Ignition cmdline parser only allows exactly one comma-free token.

**Study notes**
- `Memory` is serialized as bytes internally but CLI uses MiB; rounding behavior can affect exact allocations.
- `extraFiles()` only tracks `VirtioNet.Socket`; other FD-based devices are not represented here.

---

## FILE: `sources/virtualization-containers/podman/vendor/github.com/crc-org/vfkit/pkg/config/json.go`

**Purpose**
Implements custom JSON (de)serialization for interface-heavy VM config (`Bootloader`, `VirtioDevice`) using explicit `kind` discriminators.

**Important symbols / configuration**
- `vmComponentKind` constants: discriminator values for bootloaders/devices.
- `VirtualMachine.UnmarshalJSON`: manually dispatches each field and interface payload.
- `unmarshalBootloader` and `unmarshalDevice`: kind-based factory + unmarshal.
- Per-type `MarshalJSON` methods inject `kind`.
- `virtioNetForMarshalling`: workaround so MAC addresses serialize as colon-delimited text, not base64 bytes.

**Dependencies**
- `encoding/json`, `fmt`, `net`.
- Concrete types from sibling config files.

**Integration role**
- Enables durable config persistence/transport while preserving concrete implementations behind interfaces.
- Maintains backward compatibility defaults (notably `VirtioNet.VfkitMagic=true` default handling).

**Risks / edge cases**
- Bootloader unmarshal supports only EFI/Linux kinds; macOS bootloader kind is absent (cannot round-trip from JSON).
- Error text for unknown kinds formats `kind` struct, not `kind.Kind`, producing less-clear diagnostics.
- Unknown top-level JSON fields are ignored (no strict schema enforcement).

**Study notes**
- `ignition` has a kind constant and marshal method, but VM unmarshal handles ignition as dedicated top-level field, not in `devices`.
- Virtio-net unmarshal forcibly disables `VfkitMagic` when no unix socket path exists.

---

## FILE: `sources/virtualization-containers/podman/vendor/github.com/crc-org/vfkit/pkg/config/virtio.go`

**Purpose**
Defines virtually all vfkit device models plus parsing/validation/CLI emission for `--device` arguments.

**Important symbols / configuration**
- `VirtioDevice` interface aliasing `VMComponent`.
- Device factory parser: `deviceFromCmdLine("type,opt=...")`.
- Shared option parsing helpers: `option`, `strToOption`, `strvToOptions`.
- Key device structs and behaviors:
- `VirtioNet`: modes (`nat`, `fd`, `unix socket`), MAC parsing, backward-compatible `VfkitMagic` CLI format toggle.
- `VirtioSerial`: mutually exclusive outputs (`logFilePath`, `stdio`, `pty`) with strict validator.
- `VirtioGPU`: width/height parsing with defaults `800x600`.
- `VirtioBlk`: validates backing image is not qcow2 via magic header check.
- `VirtioVsock`: port/socket config and listen/connect mode.
- `VirtioFs`, `RosettaShare`, `VirtioRng`, `VirtioBalloon`, `USBMassStorage`, `NVMExpressController`.
- `NetworkBlockDevice`: URI-based storage with timeout and sync mode (`full`/`none`).
- Storage base configs: `DiskStorageConfig`, `NetworkBlockStorageConfig`, `DiskBackendType`.

**Dependencies**
- Standard: `bytes`, `fmt`, `math`, `net`, `os`, `strconv`, `strings`, `time`, `slices`.
- Internal usage by VM composition and JSON layer.

**Integration role**
- Core translation layer between Go structs and vfkit `--device` grammar.
- Used by both command-line import paths and command generation paths.

**Risks / edge cases**
- `VirtioVsock.FromOptions` sets defaults but does not enforce required `port/socketURL`; failure deferred to `ToCmdLine`.
- `VirtioBlk.validate` opens and reads image header at config-build time, introducing filesystem dependency and potential latency/failure for inaccessible paths.
- `VfkitMagic` compatibility behavior in `VirtioNet` is subtle and can change emitted syntax for same semantic config.
- Option parser is comma-split based; values containing unescaped commas are not representable.

**Study notes**
- Storage `type` accepts `image`, `dev`, or empty default.
- NBD timeout unit is milliseconds across parse/emit paths.
- CLI compatibility concerns are explicitly documented around Podman/vfkit version skew (`unixSocketPath` legacy syntax).


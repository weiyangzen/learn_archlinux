# Research: sources/base-system/bluez/monitor/intel.h

## Purpose
Public declarations for Intel vendor decoder integration.

## Important Symbols / Config
- Forward declarations: `struct vendor_ocf`, `struct vendor_evt`.
- APIs:
- `const struct vendor_ocf *intel_vendor_ocf(uint16_t ocf);`
- `const struct vendor_evt *intel_vendor_evt(const void *data, int *consumed_size);`

## Dependencies
- Depends on shared vendor descriptor contracts in monitor core.

## Integration Role
- Provides Intel-specific lookup hooks to generic vendor event/command decoding path.

## Risks
- `intel_vendor_evt` mutates consumed-size out parameter contract; caller must apply it correctly when stripping vendor-prefix bytes.

## Study Notes
- Header intentionally minimal; most complexity is table-driven in `intel.c`.

# Research: sources/graphics/vulkan-tools/vulkaninfo/macOS/vulkaninfo/metal_view.mm

Source group: `group-021990-d00c38e29338`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-tools/vulkaninfo/macOS/vulkaninfo/metal_view.h`

**Purpose**
- Declares a tiny C-style bridge API for creating/destroying a macOS Metal-backed view and retrieving its `CAMetalLayer` pointer.

**Important symbols / configuration**
- `void* CreateMetalView(uint32_t width, uint32_t height);`
- `void DestroyMetalView(void* view);`
- `void* GetCAMetalLayerFromMetalView(void* view);`
- Opaque `void*` interface hides Objective-C types from non-ObjC call sites.

**Dependencies**
- Uses `uint32_t` in signatures (expects `<stdint.h>` to be available from includers/build context).
- No direct Objective-C imports in header, enabling C/C++ inclusion.

**Integration role**
- Acts as ABI boundary between VulkanInfo cross-platform code and macOS-specific Cocoa/Metal implementation in `.mm`.

**Risks**
- Type safety is weak (`void*` casts required by callers).
- Lifetime contract is implicit: caller must pair create/destroy correctly.
- Header itself does not declare ownership semantics or nullability expectations.

**Study notes**
- Check all call sites for strict create/destroy pairing and no reuse-after-destroy.
- Verify whether compile units including this header always have `uint32_t` defined.

---

## FILE: `sources/graphics/vulkan-tools/vulkaninfo/macOS/vulkaninfo/metal_view.mm`

**Purpose**
- Implements macOS-native `NSView` subclass (`NativeMetalView`) that hosts a `CAMetalLayer`, plus C-callable wrappers exposed by the header.

**Important symbols / configuration**
- `@interface NativeMetalView : NSView`
- `-initWithFrame:` sets `self.wantsLayer = YES`.
- `+layerClass` returns `[CAMetalLayer class]` to force Metal backing layer type.
- `-makeBackingLayer` sets `contentsScale` based on backing conversion (`convertSizeToBacking`) and min(width,height), handling Retina scaling.
- Wrapper functions:
  - `CreateMetalView(...)` alloc/init of `NativeMetalView`
  - `DestroyMetalView(...)` explicit `dealloc`
  - `GetCAMetalLayerFromMetalView(...)` returns `.layer`

**Dependencies**
- AppKit: `<AppKit/AppKit.h>` (`NSView`, geometry, view lifecycle).
- QuartzCore: `<QuartzCore/QuartzCore.h>` (`CALayer`, `CAMetalLayer`).
- Objective-C++ compilation (`.mm`).

**Integration role**
- Provides the concrete platform object likely used for Vulkan-on-MoltenVK surface setup where a `CAMetalLayer` is needed from non-Objective-C code paths.

**Risks**
- `DestroyMetalView` directly calls `dealloc`; this is unusual and dangerous under ARC or if ownership isn’t exactly +1 from `alloc/init`.
- No runtime type checks when casting `void*` to `NativeMetalView*`.
- `GetCAMetalLayerFromMetalView` assumes view/layer already initialized and still alive.
- Thread-affinity concerns: AppKit UI objects should generally be manipulated on main thread.

**Study notes**
- Confirm project build mode (ARC vs MRC). If ARC is enabled, explicit `dealloc` is invalid.
- Verify whether caller ever passes non-`NativeMetalView` pointers or destroys on non-main thread.
- Review how returned `CAMetalLayer` is consumed (surface creation, resize handling, lifecycle sync).


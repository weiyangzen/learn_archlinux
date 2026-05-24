# Research: sources/graphics/vulkan-validation-layers/layers/external/parallel_hashmap/phmap_fwd_decl.h

Source group: `group-022027-a743fea40661`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/layers/external/parallel_hashmap/phmap_base.h`

**Purpose**  
Core compatibility/foundation header for `parallel_hashmap`: type traits, allocator/pointer utilities, `optional`, `Span`, layout helpers, node-handle plumbing, sanitizer helpers, and lock abstractions.

**Important symbols/configuration**  
- Trait backports and detection idioms: `void_t`, `conjunction`, `disjunction`, `is_detected`, trivially-copyable fallbacks.
- Policy bridge: `priv::hash_policy_traits<Policy>` (construct/destroy/transfer/key/value/apply indirection).
- Utility backports: `integer_sequence`, `apply`, `exchange`, `make_unique` fallback, `allocator_traits`.
- Optional implementation when `PHMAP_HAVE_STD_OPTIONAL` is absent (`phmap::optional`, `nullopt`, comparisons, hash specialization).
- Container plumbing: `node_handle_base`, `node_handle`, `InsertReturnType`.
- Memory/layout primitives: `Span`, `Layout`, aligned `Allocate/Deallocate`, sanitizer poison/unpoison.
- Slot policy for maps: `map_slot_type`, `map_slot_policy` (const/non-const pair aliasing strategy).
- Locking layer: `NullMutex`, `LockableImpl<>` specializations for plain mutex/shared mutex ecosystems.
- Thread analysis macros: `PHMAP_GUARDED_BY`, `PHMAP_LOCKS_EXCLUDED`, etc.

**Dependencies**  
- Pulls in `phmap_config.h` heavily for feature macros and exception/sanitizer behavior.
- Uses standard library headers broadly (`type_traits`, `memory`, `tuple`, `mutex`, etc.).
- Optional conditional integrations: Abseil mutex, Boost shared mutex, MSVC SRWLOCK, ASAN/MSAN hooks.

**Integration role**  
Defines most low-level contracts consumed by `phmap.h` container implementations; this is the cross-platform substrate that lets higher-level hash/map/set code compile consistently across compilers/STLs.

**Risks**  
- High macro/feature complexity; misdetected platform features can silently change ABI/behavior.
- Custom `optional`/`Span`/allocator traits increase maintenance and divergence risk from modern STL semantics.
- `map_slot_type` union aliasing depends on strict layout-compatibility checks; compiler edge cases are sensitive.
- Lock wrappers rely on correct lock-state transitions (`ReadWriteLock::switch_to_unique()` unlock-then-lock is not atomic upgrade).

**Study notes**  
Start from `hash_policy_traits`, `map_slot_policy`, and `LockableImpl` to understand hash-table storage + concurrency behavior; then read `Span`/`Layout` and custom `optional` for utility surface.

---

## FILE: `sources/graphics/vulkan-validation-layers/layers/external/parallel_hashmap/phmap_bits.h`

**Purpose**  
Bit/endian/unaligned-access utility layer plus branch prediction, cacheline alignment, and bit-scan primitives.

**Important symbols/configuration**  
- Unaligned I/O APIs/macros: `UnalignedLoad/Store{16,32,64}`, sanitizer-aware variants.
- Tail-call blocker macro: `PHMAP_BLOCK_TAIL_CALL_OPTIMIZATION()`.
- 128-bit multiply helper when available: `umul128`, `PHMAP_HAS_UMUL128`.
- Perf macros: `PHMAP_CACHELINE_SIZE`, `PHMAP_CACHELINE_ALIGNED`, `PHMAP_PREDICT_TRUE/FALSE`.
- Bit scans: `CountLeadingZeros*`, `CountTrailingZerosNonZero*` with compiler intrinsics/fallbacks.
- Endian conversions: `gbswap_*`, `ghton*`/`gntoh*`, `little_endian::*`, `big_endian::*` load/store.

**Dependencies**  
- `phmap_config.h` for endian/sanitizer/compiler feature macros.
- Platform headers (`byteswap.h`, `OSByteOrder.h`, intrinsics headers).

**Integration role**  
Provides performance-critical primitives for hashing/probing/serialization internals where alignment and byte order must be explicit and portable.

**Risks**  
- Platform-specific branches are dense; wrong macro definitions can break endian correctness.
- Some non-intrinsic fallbacks are slower and easy to overlook in perf analysis.
- Correctness relies on `PHMAP_IS_LITTLE_ENDIAN`/`PHMAP_IS_BIG_ENDIAN` detection from config.

**Study notes**  
Verify active compile path for target toolchain (`MSVC/GCC/Clang`, sanitizer flags) before debugging bit/endianness issues.

---

## FILE: `sources/graphics/vulkan-validation-layers/layers/external/parallel_hashmap/phmap_config.h`

**Purpose**  
Central compile-time configuration and portability header: compiler/platform checks, feature detection, attribute macros, sanitizer/exception switches, SIMD toggles.

**Important symbols/configuration**  
- Version macros: `PHMAP_VERSION_{MAJOR,MINOR,PATCH}`.
- Language/toolchain gates: minimum GCC/MSVC/Apple build checks, C++11 minimum, glibc minimum.
- Feature flags: `PHMAP_HAVE_CC17`, `PHMAP_HAVE_THREAD_LOCAL`, `PHMAP_HAVE_INTRINSIC_INT128`, `PHMAP_HAVE_EXCEPTIONS`, mmap/endian flags.
- Std feature probing: `PHMAP_HAVE_STD_{ANY,OPTIONAL,VARIANT,STRING_VIEW}`, `PHMAP_HAVE_SHARED_MUTEX`.
- Attribute macros: `PHMAP_ATTRIBUTE_*`, `PHMAP_PRINTF_ATTRIBUTE`, `PHMAP_MUST_USE_RESULT`, etc.
- Utility control macros: `PHMAP_IF_CONSTEXPR`, `PHMAP_BUILTIN_UNREACHABLE`, `PHMAP_ASSERT`, exception emulation macros (`PHMAP_INTERNAL_TRY`...).

**Dependencies**  
- Compiler predefined macros and `__has_*` probes.
- Includes SIMD headers conditionally (`emmintrin.h`, `tmmintrin.h`).

**Integration role**  
All other headers depend on these flags/macros to choose ABI, exception behavior, threading utilities, and fallback implementations.

**Risks**  
- Build-system-defined macros can unintentionally alter semantics globally.
- Cross-compiling/older toolchains may hit unsupported detection paths.
- Macro-heavy API can hide behavior differences between debug/release and compiler families.

**Study notes**  
Treat this file as the “truth table” for feature behavior; when behavior differs by environment, inspect resolved macros first.

---

## FILE: `sources/graphics/vulkan-validation-layers/layers/external/parallel_hashmap/phmap_dump.h`

**Purpose**  
Binary dump/load support for phmap containers (primarily raw and parallel hash sets/maps), including lightweight stream archives and optional cereal adapters.

**Important symbols/configuration**  
- Trivial-copyability trait: `type_traits_internal::IsTriviallyCopyable` (with older libstdc++ fallback).
- Raw/parallel container serialization methods: `raw_hash_set::phmap_dump/load`, `parallel_hash_set::phmap_dump/load`.
- Versioning constants: `s_version_base`, `s_version`.
- Archive wrappers: `BinaryOutputArchive`, `BinaryInputArchive`.
- Conditional enablement: disabled with `PHMAP_NON_DETERMINISTIC` or `PHMAP_DISABLE_DUMP`.
- Optional cereal overloads gated by `CEREAL_SIZE_TYPE`.

**Dependencies**  
- Includes `phmap.h` and iostream/fstream.
- Expects container internals (`size_`, `capacity_`, `ctrl_`, `slots_`) and lock types.

**Integration role**  
Adds persistence/migration path for trivially copyable key/value layouts; useful for fast snapshots and reloads of large hash containers.

**Risks**  
- Archive I/O methods always return `true`; stream failure is not checked.
- Binary format is tightly coupled to internal layout/endianness/word size; portability across architectures/builds is limited.
- Only trivially copyable `value_type` is supported; misuse is compile-time blocked.

**Study notes**  
Use only when producer/consumer ABI and phmap version/layout are controlled; for robust cross-platform persistence, a schema-aware format is safer.

---

## FILE: `sources/graphics/vulkan-validation-layers/layers/external/parallel_hashmap/phmap_fwd_decl.h`

**Purpose**  
Forward declarations and aliases for phmap container families and default trait wiring, minimizing include cost in dependent headers.

**Important symbols/configuration**  
- `phmap::Hash` aliasing to `absl::Hash` when `PHMAP_USE_ABSL_HASH` is enabled.
- Forward declarations for flat/node and parallel hash containers plus btree containers.
- Default template aliases for mutex-enabled parallel containers: `parallel_*_m`.
- Internal default trait aliases: `priv::hash_default_hash`, `priv::hash_default_eq`, allocator/pair aliases.

**Dependencies**  
- Minimal std includes (`memory`, `utility`, `mutex`).
- Optional Abseil hash forward declaration when needed.

**Integration role**  
Lets users/reference headers mention container types without including full implementation headers, reducing compile dependencies.

**Risks**  
- Must stay synchronized with real class templates in implementation headers.
- Conditional `PHMAP_USE_ABSL_HASH` path can cause mismatches if Abseil headers/config are inconsistent.

**Study notes**  
Use this header for API boundaries; include full `phmap.h` only where definitions/instantiations are required.

---

## FILE: `sources/graphics/vulkan-validation-layers/layers/external/parallel_hashmap/phmap_utils.h`

**Purpose**  
Minimal hashing utilities: default `phmap::Hash` implementations, hash mixing/combining, and multi-field hash-state composition.

**Important symbols/configuration**  
- Mix/fold helpers: `phmap_mix<4/8>`, `fold_if_needed<4/8>`.
- Trait detection for ADL hash: `has_hash_value` (uses `hash_value(const T&)` if available).
- Default hash functor template and scalar specializations (`bool`, ints, floats, doubles, etc.) when not using Abseil hash.
- Combiner implementations (`Combiner<H,4/8>`) inspired by Boost hash combine style.
- Hash composition API: `HashStateBase<H>::combine(...)`, `using HashState = HashStateBase<size_t>`.
- Hash for aggregates: `Hash<std::pair<...>>`, `Hash<std::tuple<...>>` (non-Abseil mode).

**Dependencies**  
- Includes `phmap_bits.h` for `umul128`/bit utilities and config-driven macros.
- Uses standard `std::hash`, tuple metaprogramming, and type traits.

**Integration role**  
Supplies default hashing behavior for container templates and a convenient way to define custom composite hashes.

**Risks**  
- `float`/`double` hashing uses `reinterpret_cast` pointer punning, which can be strict-aliasing-sensitive on some compilers.
- Hash quality/perf differs between 32-bit and 64-bit paths and between Abseil/non-Abseil builds.
- ADL `hash_value` discovery can introduce surprising overload resolution if namespaces are crowded.

**Study notes**  
For custom key types, prefer defining either `hash_value(const T&)` or a dedicated `phmap::Hash<T>` specialization and validate avalanche quality for hot-key distributions.


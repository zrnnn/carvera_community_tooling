# Official Makera/Carvera tool library for Kiri:Moto

[`makera-carvera-3.175mm.km`](makera-carvera-3.175mm.km) is a directly
importable Kiri:Moto CAM tool library containing the 91 individual tools
with a 3.175 mm (1/8 inch) shank in Makera's current official CNC-bit
catalog. Bundle products are excluded because they only package tools that
already exist as individual catalog variants.

Makera's current product pages are the primary source. The community Fusion
360 libraries are retained as a secondary source for fields that Makera
does not publish and as an automated comparison target.

This is a repository-only export. It is not loaded by or linked from the
website interface in `index.html`.

## Important before generating G-code

The imported tool numbers `101` through `191` are unique library
placeholders. They are **not Carvera ATC slot numbers**. Kiri:Moto inserts a
tool's `number` into its tool-change G-code, normally as `M6 T{tool}`.

Before exporting G-code, set every tool used by the job to its actual
Carvera tool slot. For the original six-position Carvera ATC this is
normally `1` through `6`. Verify the resulting tool-change commands before
running the job.

Catalog dimensions describe complete tools, not installed stick-out.
Always verify reach, holder clearance, workholding, feeds, and speeds for
the actual setup.

## Import

1. Open Kiri:Moto in CAM mode.
2. Open the tool library.
3. Select **Import** and choose `makera-carvera-3.175mm.km`.
4. Confirm **Import tool definitions?**
5. Review the imported tools.
6. Set used tools to their real Carvera ATC slot numbers.
7. Select **Save**.

Kiri:Moto 4.7.0 merges tools by numeric `id`; it does not overwrite an
existing tool with the same ID. Delete the previous 89-tool version before
importing this corrected 91-tool version.

In the current Kiri:Moto 4.7.0 code, the tool dialog can reopen after an
import with **Save** disabled even though the tools are present in memory.
If that occurs, edit an imported tool field and change it back; **Save**
then becomes available.

## Files

- [`makera-carvera-3.175mm.km`](makera-carvera-3.175mm.km): native
  Kiri:Moto tool import, encoded as Base64 UTF-8 JSON.
- [`makera-carvera-3.175mm.json`](makera-carvera-3.175mm.json):
  human-readable decoded copy of the exact `.km` payload.
- [`build_library.py`](build_library.py): deterministic generator.
- [`verify_library.py`](verify_library.py): payload, schema, geometry, and
  optional community CSV verifier.

Regenerate and verify:

```sh
python3 kirimoto/build_library.py
python3 kirimoto/verify_library.py
```

## Primary official sources

The catalog was checked on 2026-06-28:

- [Makera CNC Bits collection](https://www.makera.com/collections/cnc-bits)
- [Ball Nose](https://www.makera.com/products/two-flute-ball-nose-bit-1-8-shank)
  and [Ball Nose for Metal](https://www.makera.com/products/two-flute-ball-nose-bit-for-metal-1-8-shank)
- [Corn](https://www.makera.com/products/tin-coating-corn-bit-1-8-shank)
  and [Drill](https://www.makera.com/products/tin-coating-drill-bit-1-8-shank)
- [Engraving](https://www.makera.com/products/single-flute-engraving-bit-1-8-shank)
  and [Engraving for Metal](https://www.makera.com/products/single-flute-engraving-bit-for-metal-1-8-shank)
- [Spiral O](https://www.makera.com/products/spiral-o-single-flute-bit-1-8-shank)
  and [Spiral O for Metal](https://www.makera.com/products/spiral-o-single-flute-bit-for-metal-1-8-shank)
- [Thread Milling](https://www.makera.com/products/thread-milling-bit-1-8-shank)
- [Chamfering](https://www.makera.com/products/chamfering-bit)
- [UV Solder Mask Removal](https://www.makera.com/products/uv-solder-mask-removal-tool-1-8-shank)

Secondary sources:

- [Carvera Community Profiles commit `a496b2d`](https://github.com/Carvera-Community/Carvera_Community_Profiles/commit/a496b2d42ebef71936c7b9e9df7233e86367aa48)
- [Kiri:Moto 4.7.0 implementation commit `c2eca07`](https://github.com/GridSpace/grid-apps/commit/c2eca07ed29614e7c477bd53b1369889182bae2e)
- [Kiri:Moto CAM tool documentation](https://docs.grid.space/kiri-moto/CAM/tools)

## Official catalog corrections

The official-first export intentionally differs from the community Fusion
libraries in these places:

- Ball Nose for Metal `1.5 mm`: cutting length corrected from `4 mm` to
  Makera's official `4.5 mm`.
- Spiral O General: official `2.5 x 15 mm` variant added.
- UV Solder Mask Removal Tool added with 3.175 mm shaft, 0.3 mm tip,
  30-degree included angle, and approximately 50 mm overall length.
- Thread mills use Makera's published diameters and thread lengths:
  `M1 0.7 x 3`, `M2 1.5 x 6`, `M2.5 1.95 x 7.5`, `M3 2.4 x 9`,
  `M4 3.15 x 12`, and `M5 4 x 15` mm.
- Unconfirmed `118deg` drill labels and unconfirmed flute counts were
  removed from Corn, Drill, Chamfer, and Thread names.
- The incorrect community variant link for the `3.175 x 22 mm` Ball Nose
  and the obsolete Chamfer product path are not propagated into the Kiri
  payload. Kiri:Moto has no product-URL field.

## Catalog coverage

| Official Makera family | Official tools | Community tools | Kiri:Moto type |
| --- | ---: | ---: | --- |
| Ball Nose | 10 | 10 | `ballmill` |
| Corn | 20 | 20 | `endmill` |
| Drill | 30 | 30 | `drill` |
| Engraving | 10 | 10 | `tapermill` |
| Spiral O | 13 | 12 | `endmill` |
| Chamfer | 1 | 1 | `tapermill` |
| Thread Milling | 6 | 6 | `endmill` approximation |
| UV Solder Mask Removal | 1 | 0 | `tapermill` approximation |
| **Total** | **91** | **89** |  |

The community source contains 470 material-preset rows for its 89 physical
tools. Kiri:Moto tool libraries do not store material presets.

## Field mapping

| Kiri:Moto field | Source or derivation |
| --- | --- |
| `id` | stable library ID in the reserved `3175xxx` range |
| `number` | placeholder `101`-`191`; change to the real ATC slot |
| `name` | normalized official family and published geometry |
| `type` | nearest supported Kiri:Moto CAM type |
| `metric` | always `true` |
| `shaft_diam` | official shank diameter, always `3.175` mm |
| `shaft_len` | overall length minus modeled cutting/taper length |
| `flute_diam` | official cutting diameter or taper maximum diameter |
| `flute_len` | official cutting/thread length, or calculated cone height |
| `taper_tip` | official engraving/chamfer/UV tip diameter |
| `taper_angle` | official half-angle for tapered tools |

Kiri:Moto has no tool-library fields for feeds, spindle speeds, coolant,
material presets, stepdown, stepover, flute count, product URL, holder,
drill point angle, or multi-segment shoulder/neck geometry. Feeds and
speeds must be configured in the CAM operation for the selected material.

## Geometry decisions and limitations

### Engraving and chamfer tools

Kiri:Moto derives the cone from maximum diameter, tip diameter, and cone
height. The generator calculates:

```text
flute_len = (flute_diam - taper_tip) / (2 * tan(official half-angle))
```

This reproduces Makera's published included angle and tip diameter. Exact
engraving cutting-edge lengths are not published and are therefore not
claimed in the names.

### Drills

Makera publishes drill diameter and drill length, which are represented
directly. Makera does not publish a point angle on the current product page,
and Kiri:Moto exposes no point-angle import field. No point angle is claimed
in the library.

### Corn and Spiral O cutters

Kiri:Moto has no Corn or O-flute types. They are represented as flat
`endmill` tools. Published diameter and cutting length are exact. Tooth
form is not modeled.

For long Spiral O variants, Makera publishes only “38 mm or more” as the
overall length. Exact 42/45/60 mm overall lengths remain sourced from the
community Fusion geometry. The added `2.5 x 15 mm` variant uses 38 mm.

### Thread mills

Kiri:Moto has no thread-mill geometry. Each tool is a conservative
cylindrical `endmill` approximation using Makera's published cutter
diameter and thread length. Names contain `Thread APPROX` and the official
60-degree included angle. The M5 tool has a 4 mm cutting diameter on a
3.175 mm shaft, which Kiri:Moto cannot reproduce exactly.

### UV solder-mask removal tool

The official tool is spring-loaded and contains a customized engraving
tip. Kiri:Moto cannot model spring travel or the internal mechanism. It is
represented as a 30-degree `tapermill` with 0.3 mm tip, 3.175 mm maximum
diameter, and 50 mm overall length. Its name contains `UV Mask APPROX`.

### Shoulder and holder geometry

Kiri:Moto supports one cutting segment followed by one shaft segment and
does not store holder geometry. Reduced necks, holders, collars, and actual
installed stick-out are not represented.

## Verification

The verifier checks:

- Base64 decoding and equality of `.km` and `.json`;
- Kiri:Moto root record and complete tool field sets;
- 91 unique IDs, names, and placeholder numbers;
- metric units and 3.175 mm shaft diameter for every tool;
- Kiri:Moto type totals and taper geometry;
- the official catalog corrections and additions;
- all 89 community source tools plus the two official additions.

To repeat the optional community comparison:

```sh
python3 kirimoto/verify_library.py \
  --source-dir "/path/to/Carvera_Community_Profiles/CAM_Post_Processors/Fusion360-profiles/Tool Files/csv"
```

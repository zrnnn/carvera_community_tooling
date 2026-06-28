# Carvera Community Tool Library

[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-live-6bd3ff)](https://zrnnn.github.io/carvera_community_tooling/)
[![License: MIT](https://img.shields.io/badge/License-MIT-8ff0c4.svg)](LICENSE)

A searchable, single-page reference for Carvera and Carvera Air Fusion 360 tool presets.

**Live site:** [zrnnn.github.io/carvera_community_tooling](https://zrnnn.github.io/carvera_community_tooling/)

The application loads community-maintained CSV exports from [Carvera Community Profiles](https://github.com/Carvera-Community/Carvera_Community_Profiles). It does not modify the source presets.

## Repository-only exports

The [`kirimoto`](kirimoto/) directory contains a directly importable
Kiri:Moto library for all 91 individual tools with a 3.175 mm (1/8 inch)
shank in Makera's current official CNC-bit catalog. This download is kept
in the repository and is not part of the website interface.

## Features

- Search and filters for material, category, diameter, flute count, and product links
- Sortable feeds, speeds, dimensions, and engagement values
- Metric and imperial display modes, including common fractional-inch dimensions
- Full preset details with copyable text and JSON
- Shareable filtered views stored in the URL
- Local multi-file CSV fallback if online loading is unavailable
- Partial-source failure reporting, request timeouts, and safe reload cancellation
- Keyboard-operable table, sorting controls, and dialogs
- Responsive desktop, tablet, and mobile layout
- One self-contained HTML file with no runtime dependencies or tracking

## Use locally

Open `index.html` directly in a current browser. An HTTP server is optional:

```sh
python3 -m http.server 8000
```

Then open `http://localhost:8000`.

## Data behavior

The application requests seven CSV files from:

`Carvera-Community/Carvera_Community_Profiles/CAM_Post_Processors/Fusion360-profiles/Tool Files/csv`

The upstream `main` branch is used intentionally so the reference follows community preset updates. The application validates expected fields, reports source-level failures, ignores non-HTTP(S) product links, and allows local CSV files as a fallback.

## GitHub Pages

The live site is published from the repository root on the `gh-pages` branch. Release commits are pushed unchanged to both `main` and `gh-pages`, so the published files match the tagged source.

Repository configuration:

1. Open **Settings → Pages**.
2. Set **Source** to **Deploy from a branch**.
3. Select `gh-pages` and `/ (root)`.

## Keyboard controls

- `Ctrl+K` / `Cmd+K`: focus search
- `Enter` / `Space` on a column heading: sort
- `Arrow Up` / `Arrow Down` on a result row: move through results
- `Enter` / `Space` on a result row: open details
- `Escape`: close a dialog

## Browser support

The release targets current Chrome/Chromium, Firefox, Safari, and Edge versions with native `<dialog>`, `fetch`, and ES2022 support.

## Safety

Displayed values are community presets and starting references, not guaranteed-safe cutting parameters. Validate with a test cut and account for workholding, tool stick-out, runout, chip evacuation, material quality, and machine condition.

## Release verification

The manual release and regression procedure is documented in [TEST_PLAN.md](TEST_PLAN.md). Release changes are listed in [CHANGELOG.md](CHANGELOG.md).

## License

[MIT](LICENSE)

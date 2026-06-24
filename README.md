<<<<<<< HEAD
# carvera_community_tooling
a simple single page html to display tool profiles for carvera tools
=======
# Carvera Community Tool Library

A single-page community reference tool for Carvera and Carvera Air Fusion 360 tool presets.

The tool loads the CSV exports from the [Carvera Community Profiles](https://github.com/Carvera-Community/Carvera_Community_Profiles) repository and provides a searchable, filterable browser for feeds, speeds, tool dimensions, material presets and machining parameters.

## Features

- Single HTML file
- No build step
- Loads all supported Makera / Carvera CSV tool preset files
- Search by tool, material, diameter, tool category and preset metadata
- Filter by:
  - material preset
  - tool category
  - diameter
  - flute count
  - product link availability
- Metric / imperial display switch
- Imperial conversion for:
  - mm → inch
  - mm/min → IPM
  - mm/tooth → inch/tooth
  - m/min → SFM
- Common inch tool sizes are shown as fractions where possible, e.g. `1/8″`
- Click any row to open a centered detail popup
- Copy parameters or JSON from the detail popup
- Local CSV fallback loader if GitHub access is blocked

## Usage

Open `index.html` in a browser.

For GitHub Pages:

1. Upload this repository to GitHub.
2. Go to **Settings → Pages**.
3. Set source to the default branch and root folder.
4. Open the published Pages URL.

## Data source

The app loads CSV tool files from:

`Carvera-Community/Carvera_Community_Profiles/CAM_Post_Processors/Fusion360-profiles/Tool Files/csv`

This tool is a community reference interface. It does not own or modify the source presets.

## Safety note

These values are community/Fusion presets and should be treated as starting references, not guaranteed safe cutting parameters. Always validate with a test cut. Workholding, tool stick-out, runout, chip evacuation, material quality and machine condition can require major adjustments.

## License

No license is currently included. Add a license before wider public release if you want others to reuse or modify the code under defined terms.
>>>>>>> 12d337f (Add Carvera Community Tool Library single-page site)

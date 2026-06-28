# Changelog

All notable changes to this project are documented here.

## [Unreleased]

### Added

- Repository-only Kiri:Moto 4.7.0 library with all 91 individual tools in
  Makera's current official 3.175 mm catalog
- Human-readable JSON control copy and deterministic library generator
- Automated payload, schema, geometry, official override, and community CSV
  verification
- Detailed Kiri:Moto field mapping, source coverage, import instructions,
  ATC-number warning, and geometry limitation documentation

## [1.0.0] - 2026-06-27

### Added

- Documented, reproducible `gh-pages` branch deployment
- Release test plan and expanded project documentation
- Keyboard navigation for sortable headings and result rows
- Application version, project links, favicon, and social metadata
- Source-level timeout, partial-failure, and cancellation handling

### Changed

- Online CSV sources now load concurrently
- Expected Fusion CSV schema-marker columns no longer create false warnings
- Missing values always sort after populated values
- Metric table headings now show their units
- Mobile summary cards remain compact in two columns
- Source wording consistently identifies the presets as community-maintained
- Boolean preset values display as `Yes` or `No`

### Security

- External product links are restricted to HTTP and HTTPS URLs
- External links use `noopener noreferrer`
- Sort keys restored from URLs are restricted to known columns

### Fixed

- Online reload and local import can no longer overwrite each other
- Local file errors are reported without discarding successfully imported files
- Invalid nested link/button markup in the detail dialog
- Missing accessible label for the local CSV picker
- Missing keyboard operation and sort state announcements
- Merge-conflict markers and outdated license information in the README

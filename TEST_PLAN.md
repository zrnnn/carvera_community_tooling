# Release Test Plan

This plan is the release gate for the Carvera Community Tool Library. Record the tested commit, date, browser versions, data totals, failures, and final decision for every release.

## Acceptance criteria

- No unresolved critical or high-severity defects
- No merge-conflict markers, JavaScript syntax errors, or unexpected console errors
- Every configured source reaches a terminal state; partial failures are visible
- Current upstream source totals equal the displayed total
- Search, filters, sorting, unit conversion, details, copying, and deep links pass
- Online reload and local import cannot overwrite newer data
- All interactive controls are keyboard operable with visible focus
- Desktop and mobile layouts remain usable without page-level horizontal overflow
- GitHub Pages deployment succeeds and the live version matches the release

## 1. Repository and static checks

1. Confirm the intended branch and clean release scope with `git status`.
2. Run `git diff --check`.
3. Search all tracked text files for merge-conflict markers.
4. Compile the inline JavaScript with `new Function`.
5. Confirm one `<h1>`, one table caption, explicit form labels, and valid link/button nesting.

Expected: every check passes without warnings.

## 2. Online data loading

1. Open the page with an empty cache.
2. Wait for all seven configured sources.
3. Compare each source row count with the displayed total.
4. Confirm zero warnings for the known Fusion schema-marker column.
5. Confirm materials, categories, and unique-tool statistics are non-zero.
6. Reload while a request is active.
7. Start a local import while online loading is active.
8. Simulate one source failure and one timeout.

Expected: the newest operation wins; controls recover; complete, partial, and failed states are clearly distinguished.

## 3. CSV parser and local fallback

Test CSV files containing:

- quoted commas
- quoted line breaks
- escaped quotes
- UTF-8 BOM
- CRLF and LF endings
- missing optional cells
- extra cells
- a missing required column
- an invalid file mixed with a valid file

Expected: valid rows import, malformed structure produces source warnings or errors, and successful files remain available.

## 4. Search and filters

1. Search by tool name, material, category, metric diameter, and fractional inch.
2. Exercise each select and checkbox independently.
3. Combine all filters.
4. Confirm the active-filter count.
5. Confirm empty-result messaging.
6. Reset filters.

Expected: every displayed row satisfies every active condition.

## 5. Sorting and table modes

1. Sort every column ascending and descending.
2. Confirm numeric rather than lexical ordering for numeric fields.
3. Confirm missing values remain last in both directions.
4. Activate sorting by mouse, `Enter`, and `Space`.
5. Toggle compact and full table modes.

Expected: sort indicator, `aria-sort`, row order, and compact-column visibility agree.

## 6. Units and calculations

Reference checks:

- `25.4 mm` → `1 in`
- `3.175 mm` → `1/8 in`
- `25.4 mm/min` → `1 IPM`
- `1 m/min` → approximately `3.28084 SFM`
- thread pitch conversion → `25.4 / pitch` TPI

Confirm that table headings, detail values, copied parameters, and JSON identify the selected display units.

## 7. Details, links, and copying

1. Open details by mouse and keyboard.
2. Inspect all parameter groups and missing-value placeholders.
3. Copy parameters, JSON, and a filtered-view URL.
4. Reload the copied deep link.
5. Test valid HTTP(S), malformed, and non-HTTP(S) product links.
6. Close dialogs using the close button and `Escape`.

Expected: safe links open in a new isolated tab; unsafe links are not rendered.

## 8. Accessibility

1. Navigate the full interface using only the keyboard.
2. Confirm visible focus for controls, links, headings, and rows.
3. Confirm result rows support arrow navigation.
4. Inspect labels, landmarks, heading order, table caption, status live regions, dialog names, and `aria-sort`.
5. Check text and focus contrast against WCAG 2.2 AA.
6. Perform a screen-reader smoke test.

## 9. Responsive and visual checks

Test widths: `390`, `520`, `760`, `1180`, `1440`, and `1920` CSS pixels.

At each width inspect:

- hero and summary metrics
- filters and action buttons
- table scrolling and sticky first column
- detail, source, and help dialogs
- long tool names and product URLs
- loading, empty, partial, and failure states

Expected: no clipped controls or page-level horizontal overflow. Table-level horizontal scrolling is intentional.

## 10. Performance and compatibility

1. Record cold-load time and individual CSV durations.
2. Measure repeated full-table filtering and rendering.
3. Confirm responsive typing with all current rows rendered.
4. Run smoke tests in current Chrome/Chromium, Firefox, Safari, and Edge.

Target: normal filtering/rendering under `100 ms` on a current desktop browser with the present dataset.

## 11. Deployment and rollback

1. Confirm GitHub Pages source is `gh-pages` and `/ (root)`.
2. Push the release commit to `main`.
3. Push the exact same commit to `gh-pages`.
4. Open the live URL with a cache-busting query.
5. Confirm the displayed version, source totals, core interactions, and HTTPS.
6. Create and push the `v1.0.0` tag.
7. If deployment fails, reset `gh-pages` to the previous published commit and push it.

# Design Notes

## Static vs JS Fallback
Static scraping is attempted first. If insufficient content is found, JS rendering is used.

## Wait Strategy for JS
Network idle and small fixed waits.

## Click & Scroll Strategy
Clicks buttons containing 'more' and scrolls three times.

## Section Grouping & Labels
Uses semantic tags and headings.

## Noise Filtering & Truncation
Raw HTML is truncated to manageable length.

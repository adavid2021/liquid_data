# Feature: Liquipedia Scraper

## Branch
`feat/liquipedia-scraper`

## Summary
A Python script that scrapes the Liquipedia homepage and extracts the text from the first element with class `wiki-card__link`.

## Design
- Uses `requests` to fetch the page HTML.
- Uses `BeautifulSoup` from `bs4` to parse and find the target element.
- Prints the extracted text to stdout.

## Acceptance Criteria
- [ ] Script fetches the Liquipedia homepage successfully.
- [ ] Script extracts text from the first `.wiki-card__link` element.
- [ ] Script prints the result to stdout.

## Dependencies
None.

## Status
In Progress

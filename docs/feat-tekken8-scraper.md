# Feature: Tekken 8 Tournament Scraper

## Branch
`feat/tekken8-scraper`

## Summary
Scrapes Liquipedia's Tekken 8 tournaments page to build a local SQLite database of players and events. Extracts tournament details (name, date, tier, prize pool, location) and player placements (winner, runner-up) from the tournaments listing.

## Design
- Scrapes `https://liquipedia.net/fighters/Tekken_8/Tournaments` for the master event list.
- Uses `requests` + `BeautifulSoup` for HTML parsing.
- Stores data in a local SQLite database (`tekken8.db`).
- Three tables: `players`, `events`, `player_results`.
- Players are deduplicated by their Liquipedia URL slug.

## Acceptance Criteria
- [ ] Scraper fetches and parses the Tekken 8 tournaments page.
- [ ] Events are stored with name, date, tier, prize pool, and location.
- [ ] Players are stored with tag, country, and liquipedia URL.
- [ ] Player results link players to events with placement, characters, and prize.
- [ ] Database is queryable after scraping.

## Dependencies
- docs/feat-liquipedia-scraper.md (prior scraping work)

## Status
In Progress

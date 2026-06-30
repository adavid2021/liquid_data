import sqlite3
import re
import requests
from bs4 import BeautifulSoup

DB_PATH = "tekken8.db"
TOURNAMENTS_URL = "https://liquipedia.net/fighters/Tekken_8/Tournaments"
HEADERS = {
    "User-Agent": "LiquidDataScraper/1.0 (educational project)",
    "Accept-Language": "en-US,en;q=0.9",
}


def create_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.executescript("""
        CREATE TABLE IF NOT EXISTS players (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tag TEXT NOT NULL,
            country TEXT,
            liquipedia_url TEXT UNIQUE
        );

        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            date TEXT,
            tier TEXT,
            prize_pool TEXT,
            participants TEXT,
            location TEXT,
            liquipedia_url TEXT UNIQUE
        );

        CREATE TABLE IF NOT EXISTS player_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            player_id INTEGER NOT NULL,
            event_id INTEGER NOT NULL,
            placement TEXT,
            characters TEXT,
            FOREIGN KEY (player_id) REFERENCES players(id),
            FOREIGN KEY (event_id) REFERENCES events(id),
            UNIQUE(player_id, event_id, placement)
        );
    """)
    conn.commit()
    return conn


def get_or_create_player(conn, tag, country, liquipedia_url):
    c = conn.cursor()
    c.execute("SELECT id FROM players WHERE liquipedia_url = ?", (liquipedia_url,))
    row = c.fetchone()
    if row:
        return row[0]
    c.execute(
        "INSERT INTO players (tag, country, liquipedia_url) VALUES (?, ?, ?)",
        (tag, country, liquipedia_url),
    )
    conn.commit()
    return c.lastrowid


def get_or_create_event(conn, name, date, tier, prize_pool, participants, location, liquipedia_url):
    c = conn.cursor()
    c.execute("SELECT id FROM events WHERE liquipedia_url = ?", (liquipedia_url,))
    row = c.fetchone()
    if row:
        return row[0]
    c.execute(
        "INSERT INTO events (name, date, tier, prize_pool, participants, location, liquipedia_url) "
        "VALUES (?, ?, ?, ?, ?, ?, ?)",
        (name, date, tier, prize_pool, participants, location, liquipedia_url),
    )
    conn.commit()
    return c.lastrowid


def parse_placement_cell(cell):
    """Extract player tag, country, characters, and liquipedia URL from a FirstPlace/SecondPlace cell."""
    if not cell:
        return None

    text = cell.get_text(strip=True)
    if not text:
        return None

    # Get player link
    player_link = cell.find("a", href=re.compile(r"^/fighters/"))
    if not player_link:
        return None

    tag = player_link.get_text(strip=True)
    liquipedia_url = player_link.get("href", "")
    if not tag:
        return None

    # Get country from flag image (title attribute on country flag imgs)
    country = None
    for img in cell.find_all("img"):
        title = img.get("title", "")
        src = img.get("src", "")
        if title and "_hd.png" in src:
            country = title
            break

    # Get characters from T8 icon images
    characters = []
    for img in cell.find_all("img"):
        src = img.get("src", "")
        title = img.get("title", "") or img.get("alt", "")
        if "_T8_icon" in src or "_T8_Icon" in src:
            if title:
                characters.append(title)

    return {
        "tag": tag,
        "country": country,
        "characters": ", ".join(characters) if characters else None,
        "liquipedia_url": liquipedia_url,
    }


def scrape_tournaments():
    print(f"Fetching {TOURNAMENTS_URL}...")
    resp = requests.get(TOURNAMENTS_URL, headers=HEADERS)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    conn = create_db()

    # The page uses div-based tables: div.tournament-card > div.divRow > div.divCell
    rows = soup.find_all("div", class_="divRow")

    for row in rows:
        cells = row.find_all("div", class_="divCell")
        if not cells:
            continue

        # Find the Tournament cell
        tournament_cell = None
        for cell in cells:
            classes = cell.get("class", [])
            if "Tournament" in classes:
                tournament_cell = cell
                break

        if not tournament_cell:
            continue

        # Get event name and URL from tournament cell
        event_link_tag = None
        for a in tournament_cell.find_all("a"):
            href = a.get("href", "")
            text = a.get_text(strip=True)
            if text and "/fighters/" in href and "/Tekken_8" not in href:
                event_link_tag = a
                break

        if not event_link_tag:
            continue

        event_name = event_link_tag.get_text(strip=True)
        event_url = event_link_tag.get("href", "")

        # Determine tier from row classes
        row_classes = row.get("class", [])
        tier = "Premier" if "tournament-card-premier" in row_classes else "Standard"

        # Extract other fields by cell class patterns
        date_text = None
        prize_text = None
        participants_text = None
        location_text = None

        for cell in cells:
            classes = cell.get("class", [])
            text = cell.get_text(strip=True)

            # Match by class patterns
            class_str = " ".join(classes)

            if "EventDetails-Left-55" in class_str:
                date_text = text
            elif "EventDetails-Right-45" in class_str:
                prize_text = text if text != "-" else None
            elif "EventDetails-Left-40" in class_str:
                participants_text = text if text else None
            elif "EventDetails-Right-60" in class_str:
                location_text = text if text else None

        # Get winner and runner-up from Placement cells
        first_place_cell = row.find("div", class_="FirstPlace")
        second_place_cell = row.find("div", class_="SecondPlace")

        winner = parse_placement_cell(first_place_cell)
        runner_up = parse_placement_cell(second_place_cell)

        # Store event
        event_id = get_or_create_event(
            conn, event_name, date_text, tier, prize_text,
            participants_text, location_text, event_url,
        )

        # Store players and results
        for placement_label, player_info in [("1st", winner), ("2nd", runner_up)]:
            if not player_info:
                continue
            player_id = get_or_create_player(
                conn,
                player_info["tag"],
                player_info["country"],
                player_info["liquipedia_url"],
            )
            try:
                conn.execute(
                    "INSERT INTO player_results (player_id, event_id, placement, characters) "
                    "VALUES (?, ?, ?, ?)",
                    (player_id, event_id, placement_label, player_info["characters"]),
                )
            except sqlite3.IntegrityError:
                pass

    conn.commit()

    # Print summary
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM events")
    total_events = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM players")
    total_players = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM player_results")
    total_results = c.fetchone()[0]

    print(f"\nScraping complete!")
    print(f"  Events:  {total_events}")
    print(f"  Players: {total_players}")
    print(f"  Results: {total_results}")

    print("\n--- Sample Events ---")
    for row in c.execute("SELECT name, date, tier, prize_pool, location FROM events LIMIT 10"):
        print(f"  {row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]}")

    print("\n--- Sample Players ---")
    for row in c.execute("SELECT tag, country FROM players LIMIT 10"):
        print(f"  {row[0]} ({row[1]})")

    print("\n--- Sample Results ---")
    for row in c.execute("""
        SELECT p.tag, e.name, pr.placement, pr.characters
        FROM player_results pr
        JOIN players p ON pr.player_id = p.id
        JOIN events e ON pr.event_id = e.id
        LIMIT 10
    """):
        print(f"  {row[0]} @ {row[1]} -> {row[2]} (chars: {row[3]})")

    conn.close()


if __name__ == "__main__":
    scrape_tournaments()

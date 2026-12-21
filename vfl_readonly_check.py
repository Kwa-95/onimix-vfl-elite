
import requests
import time

SPORT_ID = "sr:sport:202120001"

LEAGUES = {
    1: ("sv:category:202120001", "sv:league:1", "England"),
    2: ("sv:category:202120002", "sv:league:2", "Spain"),
    3: ("sv:category:202120003", "sv:league:3", "Italy"),
    4: ("sv:category:202120004", "sv:league:4", "Germany"),
    5: ("sv:category:202120005", "sv:league:5", "France"),
}

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json",
}

def extract_events(data):
    if isinstance(data, list):
        return data

    if isinstance(data, dict):
        if isinstance(data.get("events"), list):
            return data["events"]

        tournaments = data.get("tournaments", [])
        if isinstance(tournaments, list):
            events = []
            for tournament in tournaments:
                events.extend(tournament.get("events", []))
            return events

    return []

def check_country(country):
    print(f"\nTesting SportyBet country: {country.upper()}")
    total = 0

    for league_id, (category, tournament, name) in LEAGUES.items():
        url = (
            f"https://www.sportybet.com/api/{country}/"
            "factsCenter/wapConfigurableUpcomingEvents"
        )

        params = {
            "sportId": SPORT_ID,
            "categoryId": category,
            "tournamentId": tournament,
            "_t": int(time.time() * 1000),
        }

        try:
            response = requests.get(
                url,
                params=params,
                headers=HEADERS,
                timeout=20,
            )

            print(f"\n{name}: HTTP {response.status_code}")
            response.raise_for_status()

            payload = response.json()
            events = extract_events(payload.get("data", []))

            total += len(events)
            print(f"Upcoming fixtures: {len(events)}")

            for event in events[:3]:
                home = event.get("homeTeamName", "Unknown")
                away = event.get("awayTeamName", "Unknown")
                print(f"  {home} vs {away}")

        except Exception as error:
            print(f"Could not retrieve {name}: {error}")

    print(f"\n{country.upper()} TOTAL FIXTURES: {total}")
    return total

if __name__ == "__main__":
    print("VFOOTBALL READ-ONLY CONNECTIVITY TEST")
    print("No booking requests or Telegram messages will be sent.")

    gh_count = check_country("gh")
    ng_count = check_country("ng")

    print("\nTEST FINISHED")
    print(f"Ghana fixtures: {gh_count}")
    print(f"Nigeria fixtures: {ng_count}")

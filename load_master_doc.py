import datetime
import re
import requests
import csv
import io
from classes import *

__all__ = ["load"]

SHEET_ID = "1q7k6jKzm7_2Mj6uzmzkGJFDkUBP5TA0_CHYHg4Q0YOE"

"""Gids:
Directory: 2081010834
Events vs Teams: 1757431515
Weekly Meetings: 356282740
Resources and Tournaments: 1908681063
Scilympiad ID: 1536588670
"""

def load_tournaments():
    tournaments = []

    rows = load_tab(1908681063, dictreader=False)

    for row in rows[3:]:
        row += [""] * (13 - len(row))

        name = row[2].strip()

        if name:
            tournaments.append({
                "name": name,
                "dates": [],
                "location": row[5],
                "format": row[6],
                "teams": row[7]
            })

        if tournaments and row[3].strip():
            tournaments[-1]["dates"].append({
                "date": row[3],
                "time": row[4]
            })

    for i, tournament in enumerate(tournaments):
        new_dates = []

        for entry in tournament["dates"]:
            raw = entry["date"]
            time = entry["time"]

            matches = re.findall(r"(\d{1,2})/(\d{1,2})", raw)

            if len(matches) == 1:
                month, day = map(int, matches[0])

                extra = re.search(r"/\d{1,2},\s*(\d{1,2})", raw)
                days = [day]

                if extra:
                    days.append(int(extra.group(1)))

                pairs = [(month, d) for d in days]
            else:
                pairs = [(int(m), int(d)) for m, d in matches]

            for month, day in pairs:
                year = 2026 if month >= 8 else 2027

                new_dates.append({
                    "date": datetime.date(year, month, day),
                    "time": time
                })

        tournament["dates"] = new_dates

        tournaments[i] = Tournament(tournament)

    return tournaments

def load_tab(gid, dictreader=True):
    url = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=csv&gid={gid}"

    response = requests.get(url)
    response.raise_for_status()

    if dictreader:
        data = list(csv.DictReader(io.StringIO(response.text)))
    else:
        data = list(csv.reader(io.StringIO(response.text)))

    return data

def get_person_events(person_name, events_vs_teams):
    person_name = person_name.lower().strip()
    other = {
        "andrew kwac": "andrew k",
        "andrew song-liang": "andrew s",
        "benjamin lin": "benjamin lin",
        "benjamin lee": "benjamin lee",
    }

    person_name = other.get(person_name, person_name.split()[0])
    person_events = []
    for event in events_vs_teams:
        for team in ("Red", "Blue", "Yellow", "Green"):
            for name in event[team].split(","):
                print(person_name, name)
                if person_name == name.lower().strip():
                    person_events.append(event["Event"])

    return person_events

def load_scioly(tournaments):
    other = {
        "andrew kwac": "andrew k",
        "andrew song-liang": "andrew s",
        "benjamin lin": "benjamin lin",
        "benjamin lee": "benjamin lee",
    }

    directory = load_tab(2081010834)
    events_vs_teams = load_tab(1757431515)

    people = []
    for person_data in directory:
        people.append(Person(person_data, []))

    scioly = Scioly([], tournaments, people)
    for team_name in ("Red", "Blue", "Yellow", "Green"):
        team = Team(team_name, [])
        for event_data in events_vs_teams:
            event = Event([], event_data)
            for person in people:
                search_name = person.data["Name"].lower().strip()
                search_name = other.get(search_name, search_name.split()[0])
                for name in event_data[team_name].split(","):
                    if search_name == name.lower().strip():
                        person.events.append(event)
                        event.people.append(person)

            team.events.append(event)

        scioly.teams.append(team)

    return scioly

def load():
    tournaments = load_tournaments()
    scioly = load_scioly(tournaments)
    return scioly

if __name__ == "__main__":
    data = load()
    print(data)

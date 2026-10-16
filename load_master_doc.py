import requests
import csv
import io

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

def get_directory():
    directory = load_tab(2081010834)
    return directory

def load_events_vs_teams():
    return load_tab(1757431515)

if __name__ == "__main__":
    data = load_tournaments()
    print(data)

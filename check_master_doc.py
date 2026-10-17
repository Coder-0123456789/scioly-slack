import load_master_doc
import datetime
import re
from rapidfuzz import process, fuzz
from collections import defaultdict

tournaments_sent = []

def convert_dates(tournaments):
    for tournament in tournaments:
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

    return tournaments


def get_upcoming():
    tournaments = load_master_doc.load_tournaments()
    tournaments = convert_dates(tournaments)
    blocks = [{
				"type": "header",
				"text": {
					"type": "plain_text",
					"text": "Upcoming Tournaments"
				}
			}]
    for tournament in tournaments:
        header = {"type": "section", "text":
            {"type": "mrkdwn", "text": f"*{tournament["name"]}*"}
        }

        fields = [
            {"type": "mrkdwn", "text":
                (
                    f"```In {(tournament["dates"][0]["date"] - datetime.date.today()).days} days\n"
                    f"{", and ".join([i["date"].strftime("%a, %b %d") for i in tournament["dates"]])}```"
                )
            },
            {"type": "mrkdwn", "text":
                f"```At {tournament["location"]}```"
            },
            {"type": "mrkdwn", "text":
                "```" + tournament["format"] + "```"
            },
            {"type": "mrkdwn", "text":
                f"```{tournament["teams"]} teams```"
            }
        ]
        blocks.append(header)
        blocks.append({"type": "section", "fields": fields})

    return blocks

def get_person_events(person_name):
    person_name = person_name.lower().strip()
    other = {
        "andrew kwac": "andrew k",
        "andrew song-liang": "andrew s",
        "benjamin lin": "benjamin lin",
        "benjamin lee": "benjamin lee",
    }

    person_name = other.get(person_name, person_name.split()[0])
    events_vs_teams = load_master_doc.load_events_vs_teams()
    person_events = []
    for event in events_vs_teams:
        for team in ("Red", "Blue", "Yellow", "Green"):
            for name in event[team].split(","):
                print(person_name, name)
                if person_name == name.lower().strip():
                    person_events.append(event["Event"])

    return person_events

def search_person(query):
    directory = load_master_doc.get_directory()

    people = [i["Name"] for i in directory]

    results = process.extract(
        query,
        people,
        scorer=fuzz.WRatio,
        limit=3,
        score_cutoff=50
    )

    blocks = [{
        "type": "header",
        "text": {
            "type": "plain_text",
            "text": f"Results for search \"{query}\""
        }
    }]

    for result in results:
        result = result[0]

        header = {"type": "section", "text":
            {"type": "mrkdwn", "text": f"*{result}*"}
        }

        directory_info = next(
            (t for t in directory if t["Name"] == result), defaultdict(str)
        )

        fields = [
            {"type": "mrkdwn", "text":
                f"```Email: {directory_info["Email"]}```"
            },
            {"type": "mrkdwn", "text":
                f"```Phone number: {directory_info["Mobile"]}```"
            },
            {"type": "mrkdwn", "text":
                f"```Grade: {directory_info["Grade"]}```"
            },
            {"type": "mrkdwn", "text":
                f"```Team: {directory_info["Team"]}```"
            },
            {"type": "mrkdwn", "text":
                f"```Events: {", ".join(get_person_events(result))}```"
             }
        ]

        blocks.append(header)
        blocks.append({
            "type": "section",
            "fields": fields
        })

    return blocks

def get_tournament_if_less_than_7_days():
    tournaments = load_master_doc.load_tournaments()
    tournaments = convert_dates(tournaments)

    blocks = []

    for tournament in tournaments:
        days_left = (tournament["dates"][0]["date"] - datetime.date.today()).days

        if days_left < 7 and tournament['name'] not in tournaments_sent:
            tournaments_sent.append(tournament['name'])
            header = {
                "type": "header", "text": {
                    "type": "plain_text",
                    "text": f"{tournament['name']} is coming in {days_left} days! Make sure to prepare!"
                }
            }
            mention = {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": "<!everyone>"
                }
            }
            fields = [
                {"type": "mrkdwn", "text":
                    (
                        f"```In {(tournament["dates"][0]["date"] - datetime.date.today()).days} days\n"
                        f"{", and ".join([i["date"].strftime("%a, %b %d") for i in tournament["dates"]])}```"
                    )
                 },
                {"type": "mrkdwn", "text":
                    f"```At {tournament["location"]}```"
                 },
                {"type": "mrkdwn", "text":
                    "```" + tournament["format"] + "```"
                 },
                {"type": "mrkdwn", "text":
                    f"```{tournament["teams"]} teams```"
                 }
            ]
            blocks.append(header)
            blocks.append(mention)
            blocks.append({
                "type": "section",
                "fields": fields
            })

    return blocks

import load_master_doc
from rapidfuzz import process, fuzz

tournaments_sent = []

scioly = load_master_doc.load()

def get_upcoming():
    tournaments = scioly.tournaments
    blocks = [{
        "type": "header",
        "text": {
            "type": "plain_text",
            "text": "Upcoming Tournaments"
        }
	}]

    upcoming_tournaments = [i for i in tournaments if i.is_upcoming()]

    for tournament in upcoming_tournaments:
        tournament.add_to_blocks(blocks)

    return blocks

def search_person(query):
    people = [i.data["Name"] for i in scioly.people]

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

        person = next(
            (t for t in scioly.people if t.data["Name"] == result), None
        )

        if person:
            person.add_to_blocks(blocks)
        else:
            blocks.append({
                "type": "section",
                "text": {
                    "type": "plain_text",
                    "text": f"An error occurred. Please tell <!U0C5DM42RC5> about the error."
                }
            })

    return blocks

def update():
    global scioly
    scioly = load_master_doc.load()

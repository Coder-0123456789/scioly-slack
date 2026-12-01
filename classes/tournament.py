import datetime

class Tournament:
    def __init__(self, json_data):
        self.data = json_data

    def is_upcoming(self):
        return self.data["dates"][0]["date"] > datetime.date.today()
        
    def add_to_blocks(self, blocks):
        header = {"type": "section", "text":
            {"type": "mrkdwn", "text": f"*{self.data["name"]}*"}
                  }

        fields = [
            {"type": "mrkdwn", "text":
                (
                    f"```In {(self.data["dates"][0]["date"] - datetime.date.today()).days} days\n"
                    f"{", and ".join([i["date"].strftime("%a, %b %d") for i in self.data["dates"]])}```"
                )
             },
            {"type": "mrkdwn", "text":
                f"```At {self.data["location"]}```"
             },
            {"type": "mrkdwn", "text":
                "```" + self.data["format"] + "```"
             },
            {"type": "mrkdwn", "text":
                f"```{self.data["teams"]} teams```"
             }
        ]
        blocks.append(header)
        blocks.append({"type": "section", "fields": fields})

    def __str__(self):
        return f"""
Data: {self.data}
"""

    def __repr__(self):
        return str(self)

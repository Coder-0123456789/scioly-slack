class Person:
    def __init__(self, json_data, events):
        self.data = json_data
        self.events = events
        
    def add_to_blocks(self, blocks):
        header = {"type": "section", "text":
            {"type": "mrkdwn", "text": f"*{self.data['Name']}*"}
                  }

        fields = [
            {"type": "mrkdwn", "text":
                f"```Email: {self.data["Email"]}```"
             },
            {"type": "mrkdwn", "text":
                f"```Phone number: {self.data["Mobile"]}```"
             },
            {"type": "mrkdwn", "text":
                f"```Grade: {self.data["Grade"]}```"
             },
            {"type": "mrkdwn", "text":
                f"```Team: {self.data["Team"]}```"
             },
            {"type": "mrkdwn", "text":
                f"```Events: {", ".join([i.data["Event"] for i in self.events])}```"
             }
        ]

        blocks.append(header)
        blocks.append({
            "type": "section",
            "fields": fields
        })

    def __str__(self):
        return f"""
Data: {self.data}
"""

    def __repr__(self):
        return str(self)
        
class Event:
    def __init__(self, people, json_data):
        self.people = people
        self.data = json_data

    def __str__(self):
        return f"""
People: {self.people}
Data: {self.data}
"""

    def __repr__(self):
        return str(self)

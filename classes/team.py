class Team:
    def __init__(self, name, events):
        self.name = name
        self.events = events

    def __str__(self):
        return f"""
Name: {self.name}
Events: {self.events}
"""

    def __repr__(self):
        return str(self)

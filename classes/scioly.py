class Scioly:
    def __init__(self, teams, tournaments, people):
        self.teams = teams
        self.tournaments = tournaments
        self.people = people

    def __str__(self):
        return f"""
Teams: {self.teams}
Tournaments: {self.tournaments}
People: {self.people}
"""

    def __repr__(self):
        return str(self)

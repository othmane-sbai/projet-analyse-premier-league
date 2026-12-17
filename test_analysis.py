import sqlite3
import unittest

import pandas as pd
from analyse import analyze_season_data


class SeasonTest(unittest.TestCase):
    def test_season(self):
        raw = pd.read_csv('premier_league_2324.csv')
        teams = pd.DataFrame({'name': sorted(set(raw.HomeTeam) | set(raw.AwayTeam))})
        ids = dict(zip(teams.name, teams.index))
        matches = pd.DataFrame(dict(match_date=raw.Date, home_team_id=raw.HomeTeam.map(ids),
                                    away_team_id=raw.AwayTeam.map(ids), home_goals=raw.FTHG,
                                    away_goals=raw.FTAG, result=raw.FTR))
        with sqlite3.connect(':memory:') as db:
            teams.to_sql('teams', db, index_label='id')
            matches.to_sql('matches', db, index=False)
            table, goals, venue = analyze_season_data(db)
        self.assertEqual(len(table), 20)
        self.assertEqual(table['Points'].sum(), 1058)
        self.assertEqual(table['Points'].iloc[:2].tolist(), [91, 89])
        self.assertAlmostEqual(goals, 1246 / 380)
        self.assertTrue((venue.home_played + venue.away_played == 38).all())

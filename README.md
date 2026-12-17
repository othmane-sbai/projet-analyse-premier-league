# Premier League 2023–24

Rebuild the 2023–24 league table from a match CSV and compare home and away points. To explore the result immediately, open the included Excel workbook. To check the calculations without MySQL, run the SQLite test below.

**Stack** · Python, pandas, MySQL, Excel, openpyxl, Tableau

[Windows setup](#windows-setup) · [Architecture](#architecture) · [Evidence and results](#evidence-and-results) · [Limitations](#limitations-and-next-steps)

## Project structure

```text
premier_league_2324.csv          One record per fixture
schema.sql                      MySQL table definitions
import_data.py                  Date parsing, team lookup and fixture import
analyse.py                      Standings and workbook export
test_analysis.py                In-memory regression check
analyse_premier_league_2324.xlsx  Saved workbook
dashboard.png                   Tableau chart preview
```

## Windows setup

From the repository root, run these commands in PowerShell. Use a fresh environment so the project dependencies stay isolated.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### Run without a database server

```powershell
python -m unittest
```

Expect one passing test. It checks 20 teams, 1,058 total points, the leading pair, average goals and 38 matches per club. The source CSV stays unchanged.

### Rebuild the workbook

For immediate review open `analyse_premier_league_2324.xlsx`. Create an empty MySQL database named `premier_league` and execute `schema.sql` in it. Set `DB_USER` and `DB_PASSWORD` in your local environment. Optionally set `DB_HOST` and `DB_NAME`. The `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_HOST` and `MYSQL_DATABASE` names are also supported as fallbacks; `DB_*` values take precedence when both are set.

```powershell
python import_data.py
python analyse.py
```

The importer defaults to the CSV next to the script, even when launched from another directory. To use another CSV, run `python import_data.py path/to/file.csv`; `python import_data.py --help` shows usage. Missing files and failed database connections exit with a non-zero status. Analysis rejects an empty matches table, and the exported ranking column is labelled `Rang`.

The test runs the season query against SQLite in memory. The full import requires MySQL. The export replaces the workbook. In Tableau, plot points from the Classement sheet by team.

## Check a fresh import

Run these queries in the same MySQL database as the importer.

```sql
SELECT COUNT(*) AS clubs FROM teams;
SELECT COUNT(*) AS fixtures,
       SUM(home_goals + away_goals) AS goals,
       SUM(CASE WHEN result = 'D' THEN 2 ELSE 3 END) AS points
FROM matches;
```

| Check | Expected | What a mismatch suggests |
|---|---:|---|
| Clubs | 20 | Check spelling and leading spaces in team names. |
| Fixtures | 380 | Check the season file and the home/away uniqueness constraint. |
| Goals | 1,246 | Confirm the import uses full-time scores. |
| Total points | 1,058 | Check that each draw awards one point to both teams. |

## Read the workbook

![Tableau points by club](dashboard.png)

Open **Classement** and check that Manchester City has 91 points. In **Performances Domicile-Ext**, Arsenal's 47 home points and 42 away points add to 89. The **Statistiques Générales** sheet rounds goals per fixture to 3.28.

To recreate the chart in Tableau, connect to the workbook, select the standings sheet, put the team field on Rows and Points on Columns, then sort descending. Format Points as a whole number.

If MySQL reports a missing table, confirm the selected schema with `SELECT DATABASE();` and run `schema.sql` there. If Excel blocks export, close the workbook before starting the analysis again.

## Architecture

```mermaid
flowchart TD
CSV[Match CSV] --> Import[Team ID mapping] --> DB[MySQL teams and matches] --> Views[Home and away team rows] --> Excel[Three Excel sheets] --> Tableau[Points by club]
```

`import_data.py` selects 16 fields, parses day-first dates and maps team names to IDs. The query in `analyse.py` joins teams twice. Each match becomes two team perspectives. A win earns three points and a draw earns one. Standings sort by points, goal difference and goals scored. The season data comes from [Football-Data](https://www.football-data.co.uk/englandm.php), file E0. `dashboard.png` shows a Tableau points chart. No editable Tableau workbook is included.

## Evidence and results

A local recount of `premier_league_2324.csv` found 380 distinct home–away fixtures across 20 clubs, with 175 home wins, 82 draws and 123 away wins. The 1,246 goals average 3.28 per match. Manchester City earned 91 points and Arsenal 89, matching `Classement` rows 2–3. The home/away sheet assigns Arsenal 47 home points and 42 away. These are regulation-based totals before any administrative deductions.

## Limitations and next steps

The unique home/away key assumes one season per database. Reimporting an existing fixture refreshes its date only. Add season IDs and a correction workflow before combining seasons. Official point deductions require a separate adjustment table.

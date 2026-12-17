# Premier League 2023–24

How do home and away results contribute to each club’s final points total?

**Stack** · Python, pandas, MySQL, Excel, openpyxl, Tableau

## Architecture

```mermaid
flowchart TD
CSV[Match CSV] --> Import[Team ID mapping] --> DB[MySQL teams and matches] --> Views[Home and away team rows] --> Excel[Three Excel sheets] --> Tableau[Points by club]
```

`import_data.py` selects 16 fields, parses day-first dates and maps team names to IDs. The query in `analyse.py` joins teams twice. Each match becomes two team perspectives. A win earns three points and a draw earns one. Standings sort by points, goal difference and goals scored. The season data comes from [Football-Data](https://www.football-data.co.uk/englandm.php), file E0. `dashboard.png` shows a Tableau points chart. No editable Tableau workbook is included.

## Evidence and results

A local recount of `premier_league_2324.csv` found 380 distinct home–away fixtures across 20 clubs, with 175 home wins, 82 draws and 123 away wins. The 1,246 goals average 3.28 per match. Manchester City earned 91 points and Arsenal 89, matching `Classement` rows 2–3. The home/away sheet assigns Arsenal 47 home points and 42 away. These are regulation-based totals before any administrative deductions.

## Local setup

Use PowerShell from the repository root. Create a virtual environment with `python -m venv .venv` and activate it with `.\.venv\Scripts\Activate.ps1`.

For immediate review open `analyse_premier_league_2324.xlsx`. Create an empty MySQL database named `premier_league` and execute `schema.sql` in it. Set `DB_USER` and `DB_PASSWORD` in your local environment. Optionally set `DB_HOST` and `DB_NAME`. The `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_HOST` and `MYSQL_DATABASE` names are also supported as fallbacks; `DB_*` values take precedence when both are set.

```powershell
python -m pip install -r requirements.txt
python -m unittest
python import_data.py
python analyse.py
```

The importer defaults to the CSV next to the script, even when launched from another directory. To use another CSV, run `python import_data.py path/to/file.csv`; `python import_data.py --help` shows usage. Missing files and failed database connections exit with a non-zero status. Analysis rejects an empty matches table, and the exported ranking column is labelled `Rang`.

The test runs the season query against SQLite in memory. The full import requires MySQL. The export replaces the workbook. In Tableau, plot points from the Classement sheet by team.

## Limitations and next steps

The unique home/away key assumes one season per database. Reimporting an existing fixture refreshes its date only. Add season IDs and a correction workflow before combining seasons. Official point deductions require a separate adjustment table.

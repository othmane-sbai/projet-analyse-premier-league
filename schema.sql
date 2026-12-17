CREATE TABLE IF NOT EXISTS teams (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS matches (
  match_date DATE NOT NULL,
  home_team_id INT NOT NULL,
  away_team_id INT NOT NULL,
  result CHAR(1) NOT NULL,
  home_goals INT,
  home_shots INT,
  home_shots_on_target INT,
  home_corners INT,
  home_yellow_cards INT,
  home_red_cards INT,
  away_goals INT,
  away_shots INT,
  away_shots_on_target INT,
  away_corners INT,
  away_yellow_cards INT,
  away_red_cards INT,
  UNIQUE (home_team_id, away_team_id),
  FOREIGN KEY (home_team_id) REFERENCES teams(id),
  FOREIGN KEY (away_team_id) REFERENCES teams(id)
);

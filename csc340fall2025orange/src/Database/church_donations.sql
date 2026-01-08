PRAGMA foreign_keys = ON;
PRAGMA journal_mode = WAL;
PRAGMA user_version = 1;

CREATE TABLE IF NOT EXISTS donors (
  id INTEGER PRIMARY KEY,
  first_name TEXT NOT NULL,
  last_name  TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS donations (
  id INTEGER PRIMARY KEY,
  day INTEGER NOT NULL CHECK(day BETWEEN 1 AND 31),
  month TEXT NOT NULL,
  year INTEGER NOT NULL CHECK(year BETWEEN 1900 AND 2100),
  first_name TEXT NOT NULL,
  last_name  TEXT NOT NULL,
  dept1 TEXT,
  dept2 TEXT,
  dept3 TEXT,
  amount NUMERIC NOT NULL CHECK(amount >= 0),
  donor_id INTEGER,
  is_cash INTEGER NOT NULL DEFAULT 0 CHECK(is_cash IN (0,1)),
  check_num TEXT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (donor_id) REFERENCES donors(id)
    ON UPDATE CASCADE
    ON DELETE SET NULL
);

CREATE INDEX IF NOT EXISTS idx_donations_date
  ON donations(year, month, day);

CREATE INDEX IF NOT EXISTS idx_donations_name
  ON donations(last_name, first_name);

CREATE INDEX IF NOT EXISTS idx_donations_donor
  ON donations(donor_id);

CREATE VIEW IF NOT EXISTS donation_entry_view AS
SELECT
  id,
  day,
  month,
  year,
  first_name,
  last_name,
  dept1,
  dept2,
  dept3,
  amount,
  donor_id,
  is_cash,
  check_num,
  created_at
FROM donations;

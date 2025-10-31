DROP TABLE IF EXISTS courses;

CREATE TABLE courses (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  department TEXT NOT NULL,
  teacher TEXT NOT NULL,
  semester TEXT NOT NULL,
  description TEXT NOT NULL
);

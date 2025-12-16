from pathlib import Path
from dotenv import load_dotenv, find_dotenv
import os


BASE_DIR = Path(__file__).resolve().parent.parent

ENV_PATH = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(ENV_PATH)

DB_HOST = os.getenv("DB_HOST")
DB_PORT = int(os.getenv("DB_PORT", 5432))
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_NAME = os.getenv("DB_NAME")

FILE_NAME_ROOMS = os.getenv("FILE_NAME_ROOMS")
FILE_NAME_STUD = os.getenv("FILE_NAME_STUD")
SCHEMA = os.getenv("SCHEMA")


DATA_DIR = (BASE_DIR / os.getenv("DATA_DIR")).resolve()
OUTPUT_DIR = (BASE_DIR / os.getenv("OUTPUT_DIR")).resolve()

STUD_PATH = os.getenv("STUD_PATH")
ROOM_PATH = os.getenv("ROOM_PATH")

QUERIES = {
    "Select_count_rooms": f"""
        SELECT r.name, COUNT(s.room_id) AS student_count
        FROM {SCHEMA}.rooms r
        LEFT JOIN {SCHEMA}.students s ON r.rooms_id = s.room_id
        GROUP BY r.name
        ORDER BY student_count DESC;
    """,
    "Select_low_5ages": f"""
        SELECT r.name, ROUND(AVG(EXTRACT(YEAR FROM age(current_date, s.birthday)))) AS avg_age
        FROM {SCHEMA}.rooms r
        INNER JOIN {SCHEMA}.students s ON r.rooms_id = s.room_id
        GROUP BY r.name
        ORDER BY avg_age ASC
        LIMIT 5;
    """,
    "Select_high_between_ages": f"""
        SELECT r.name,
               MAX(ROUND(EXTRACT(YEAR FROM age(current_date, s.birthday))))
               - MIN(ROUND(EXTRACT(YEAR FROM age(current_date, s.birthday)))) AS age_range
        FROM {SCHEMA}.rooms r
        INNER JOIN {SCHEMA}.students s ON r.rooms_id = s.room_id
        GROUP BY r.name
        ORDER BY age_range DESC
        LIMIT 5;
    """,
    "Select_genders": f"""
        SELECT r.rooms_id, r.name
        FROM {SCHEMA}.rooms r
        JOIN {SCHEMA}.students s ON s.room_id = r.rooms_id
        GROUP BY r.rooms_id, r.name
        HAVING COUNT(DISTINCT s.sex) > 1;
    """
}

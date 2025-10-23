"""
enrollment-service microservice (Flask + psycopg2)

Purpose
-------
This microservice manages student course enrollments.
It depends on student-profile and course-service for student and course data.
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import psycopg2
import os
import time
import requests

app = Flask(__name__)
CORS(app)


DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://enrolluser:enrollpass@enrollment-db:5432/enrollmentdb"
)

STUDENT_SERVICE_URL = os.getenv("STUDENT_SERVICE_URL", "http://student-profile:5001")
COURSE_SERVICE_URL = os.getenv("COURSE_SERVICE_URL", "http://course-service:5002")


max_retries = 20
for i in range(max_retries):
    try:
        conn = psycopg2.connect(DATABASE_URL)
        print("Connected to enrollment DB!")
        conn.close()
        break
    except psycopg2.OperationalError:
        print(f"Enrollment DB not ready ({i+1}/{max_retries}), retrying in 2s...")
        time.sleep(2)
else:
    raise Exception(f"Cannot connect to enrollment DB after {max_retries} retries")


def get_connection():
    """Return a new PostgreSQL connection."""
    return psycopg2.connect(DATABASE_URL)


@app.route("/health")
def health():
    return jsonify({"status": "enrollment-service running"}), 200



@app.route("/enroll", methods=["POST"])
def enroll():
    data = request.get_json() or {}
    student_id = data.get("student_id")
    course_id = data.get("course_id")

    if not student_id or not course_id:
        return jsonify({"error": "student_id and course_id required"}), 400

    # Check student exists
    resp = requests.get(f"{STUDENT_SERVICE_URL}/students/{student_id}")
    if resp.status_code != 200:
        return jsonify({"error": "Student not found"}), 404

    # Check course exists
    resp = requests.get(f"{COURSE_SERVICE_URL}/courses/{course_id}")
    if resp.status_code != 200:
        return jsonify({"error": "Course not found"}), 404

    # Insert enrollment into DB
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO enrollments (student_id, course_id) VALUES (%s, %s) RETURNING id",
        (student_id, course_id)
    )
    new_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()

    return jsonify({"id": new_id, "student_id": student_id, "course_id": course_id}), 201




@app.route("/enrollments", methods=["GET"])
def get_enrollments():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, student_id, course_id FROM enrollments ORDER BY id ASC")
    rows = cur.fetchall()
    cur.close()
    conn.close()

    enrollments = [{"id": r[0], "student_id": r[1], "course_id": r[2]} for r in rows]
    return jsonify(enrollments), 200



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003, debug=True)
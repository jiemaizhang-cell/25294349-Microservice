from flask import Flask, jsonify, request
from flask_cors import CORS
import psycopg2
import os
import json
import time


DB_USER = os.getenv("DB_USER", "student")
DB_PASSWORD = os.getenv("DB_PASSWORD", "password")
DB_HOST = os.getenv("DB_HOST", "course-db")  
DB_NAME = os.getenv("DB_NAME", "courses")   
SQLALCHEMY_DATABASE_URI = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:5432/{DB_NAME}"
SQLALCHEMY_TRACK_MODIFICATIONS = False
app = Flask(__name__)
CORS(app)


DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgres://courseuser:coursepass@course-db:5432/coursesdb"
)


max_retries = 20
for i in range(max_retries):
    try:
        conn = psycopg2.connect(DATABASE_URL)
        print("Connected to DB!")
        conn.close()
        break
    except psycopg2.OperationalError:
        print(f"DB connection failed ({i+1}/{max_retries}), retrying in 2s...")
        time.sleep(2)
else:
    raise Exception(f"Could not connect to the database after {max_retries} retries")

def get_connection():
    return psycopg2.connect(DATABASE_URL)



@app.route("/")
def home():
    return "Hello from course-service (with Postgres DB)! CRUD is ready."



@app.route("/courses", methods=["GET"])
def get_courses():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, name, credits FROM courses ORDER BY id ASC")
    rows = cur.fetchall()
    cur.close()
    conn.close()

    courses = [{"id": r[0], "name": r[1], "credits": r[2]} for r in rows]
    return jsonify(courses), 200



@app.route("/courses/<int:course_id>", methods=["GET"])
def get_course(course_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, name, credits FROM courses WHERE id=%s", (course_id,))
    row = cur.fetchone()
    cur.close()
    conn.close()

    if not row:
        return jsonify({"error": "Course not found"}), 404

    course = {"id": row[0], "name": row[1], "credits": row[2]}
    return jsonify(course), 200



@app.route("/courses", methods=["POST"])
def add_course():
    data = request.get_json() or {}
    if "name" not in data or "credits" not in data:
        return jsonify({"error": "name and credits are required"}), 400

    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO courses (name, credits) VALUES (%s, %s) RETURNING id",
        (data["name"], data["credits"])
    )
    new_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()

    return jsonify({"id": new_id, "name": data["name"], "credits": data["credits"]}), 201



@app.route("/courses/<int:course_id>", methods=["PUT"])
def update_course(course_id):
    data = request.get_json() or {}
    fields = []
    values = []

    if "name" in data:
        fields.append("name=%s")
        values.append(data["name"])
    if "credits" in data:
        fields.append("credits=%s")
        values.append(data["credits"])

    if not fields:
        return jsonify({"error": "No updatable fields provided"}), 400

    values.append(course_id)
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        f"UPDATE courses SET {', '.join(fields)} WHERE id=%s RETURNING id, name, credits",
        tuple(values)
    )
    row = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()

    if not row:
        return jsonify({"error": "Course not found"}), 404

    return jsonify({"id": row[0], "name": row[1], "credits": row[2]}), 200



@app.route("/courses/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM courses WHERE id=%s RETURNING id", (course_id,))
    deleted = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()

    if not deleted:
        return jsonify({"error": "Course not found"}), 404

    return jsonify({"message": "Deleted"}), 200



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002, debug=True)
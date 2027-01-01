
from flask import Flask, request, jsonify
from flask_cors import CORS
import psycopg2
from psycopg2.extras import RealDictCursor
import os
import time

app = Flask(__name__)
CORS(app)


def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "database"),
        database=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
        port=os.getenv("DB_PORT", "5432")
    )


def init_db():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS movies (
            id SERIAL PRIMARY KEY,
            movie_id VARCHAR(50),
            movie_name VARCHAR(255) NOT NULL,
            release_date VARCHAR(50),
            director VARCHAR(255),
            cast_members TEXT,
            budget VARCHAR(100),
            duration VARCHAR(50),
            rating VARCHAR(20)
        )
    """)

    conn.commit()
    cur.close()
    conn.close()


def wait_for_database():
    for attempt in range(10):
        try:
            init_db()
            print("Database connected successfully!")
            return
        except psycopg2.Error as e:
            print(f"Database attempt {attempt + 1}: {e}")
            time.sleep(5)

    raise RuntimeError("Database connection failed")


@app.route("/health")
def health():
    try:
        conn = get_db_connection()
        conn.close()
        return jsonify({"status": "healthy"})
    except psycopg2.Error:
        return jsonify({"status": "unhealthy"}), 503


@app.route("/api/movies", methods=["GET"])
def get_movies():
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)

    cur.execute("SELECT * FROM movies ORDER BY id DESC")
    movies = cur.fetchall()

    cur.close()
    conn.close()

    return jsonify(movies)


@app.route("/api/movies", methods=["POST"])
def add_movie():
    data = request.get_json() or {}

    if not data.get("movie_name"):
        return jsonify({"error": "Movie name required"}), 400

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO movies
        (movie_id, movie_name, release_date, director,
         cast_members, budget, duration, rating)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
        RETURNING id
    """, (
        data.get("movie_id", ""),
        data["movie_name"],
        data.get("release_date", ""),
        data.get("director", ""),
        data.get("cast_members", ""),
        data.get("budget", ""),
        data.get("duration", ""),
        data.get("rating", "")
    ))

    movie_id = cur.fetchone()[0]

    conn.commit()
    cur.close()
    conn.close()

    return jsonify({"message": "Movie added", "id": movie_id}), 201


@app.route("/api/movies/<int:movie_id>", methods=["PUT"])
def update_movie(movie_id):
    data = request.get_json() or {}

    if not data.get("movie_name"):
        return jsonify({"error": "Movie name required"}), 400

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE movies SET
        movie_id=%s, movie_name=%s, release_date=%s,
        director=%s, cast_members=%s, budget=%s,
        duration=%s, rating=%s
        WHERE id=%s
    """, (
        data.get("movie_id", ""),
        data["movie_name"],
        data.get("release_date", ""),
        data.get("director", ""),
        data.get("cast_members", ""),
        data.get("budget", ""),
        data.get("duration", ""),
        data.get("rating", ""),
        movie_id
    ))

    updated = cur.rowcount

    conn.commit()
    cur.close()
    conn.close()

    if not updated:
        return jsonify({"error": "Movie not found"}), 404

    return jsonify({"message": "Movie updated"})


@app.route("/api/movies/<int:movie_id>", methods=["DELETE"])
def delete_movie(movie_id):
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM movies WHERE id=%s",
        (movie_id,)
    )

    deleted = cur.rowcount

    conn.commit()
    cur.close()
    conn.close()

    if not deleted:
        return jsonify({"error": "Movie not found"}), 404

    return jsonify({"message": "Movie deleted"})


@app.route("/api/movies/search", methods=["GET"])
def search_movies():
    keyword = request.args.get("q", "")

    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)

    cur.execute("""
        SELECT * FROM movies
        WHERE movie_name ILIKE %s
        OR director ILIKE %s
        OR movie_id ILIKE %s
        ORDER BY id DESC
    """, (
        f"%{keyword}%",
        f"%{keyword}%",
        f"%{keyword}%"
    ))

    movies = cur.fetchall()

    cur.close()
    conn.close()

    return jsonify(movies)


wait_for_database()


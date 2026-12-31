from flask import Flask, request, jsonify
from database.database import init_db, get_connection

app = Flask(
    __name__,
    static_folder="frontend",
    static_url_path="/static"
)


@app.route("/")
def home():
    return app.send_static_file("index.html")


# ADD COMPLAINT
@app.route("/api/complaints", methods=["POST"])
def add_complaint():

    data = request.get_json()

    if not data:
        return jsonify({"error": "Invalid request"}), 400

    name = data.get("student_name", "").strip()
    roll = data.get("roll_number", "").strip()
    category = data.get("category", "").strip()
    description = data.get("description", "").strip()

    if not all([name, roll, category, description]):
        return jsonify({"error": "All fields are required"}), 400

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO complaints
        (student_name, roll_number, category, description)
        VALUES (?, ?, ?, ?)
    """, (name, roll, category, description))

    conn.commit()

    complaint_id = cursor.lastrowid

    conn.close()

    return jsonify({
        "message": "Complaint added successfully",
        "id": complaint_id
    }), 201


# VIEW ALL COMPLAINTS
@app.route("/api/complaints", methods=["GET"])
def get_complaints():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM complaints
        ORDER BY id DESC
    """)

    complaints = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return jsonify(complaints)


# UPDATE STATUS
@app.route("/api/complaints/<int:id>/status", methods=["PATCH"])
def update_status(id):

    data = request.get_json()

    if not data:
        return jsonify({"error": "Invalid request"}), 400

    status = data.get("status")

    if status not in ["Pending", "In Progress", "Resolved"]:
        return jsonify({"error": "Invalid status"}), 400

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE complaints
        SET status = ?
        WHERE id = ?
    """, (status, id))

    conn.commit()

    updated = cursor.rowcount

    conn.close()

    if updated == 0:
        return jsonify({"error": "Complaint not found"}), 404

    return jsonify({"message": "Status updated successfully"})


# DELETE COMPLAINT
@app.route("/api/complaints/<int:id>", methods=["DELETE"])
def delete_complaint(id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM complaints WHERE id = ?",
        (id,)
    )

    conn.commit()

    deleted = cursor.rowcount

    conn.close()

    if deleted == 0:
        return jsonify({"error": "Complaint not found"}), 404

    return jsonify({"message": "Complaint deleted successfully"})


if __name__ == "__main__":

    init_db()

    app.run(host="0.0.0.0", port=5000, debug=False)
#code
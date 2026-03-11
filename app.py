from flask import Flask, render_template, request, redirect, session
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "dronefleetsecret"

DATABASE = "instance/dronefleet.db"


# Create database from schema
def init_db():
    if not os.path.exists("instance"):
        os.makedirs("instance")

    conn = sqlite3.connect(DATABASE)

    with open("database/schema.sql", "r") as f:
        conn.executescript(f.read())

    conn.commit()
    conn.close()
#login route
@app.route("/login", methods=["GET","POST"])
def login():

    error = None

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "admin123":
            session["user"] = username
            return redirect("/")

        else:
            error = "Invalid username or password"

    return render_template("login.html", error=error)
# Home route
@app.route("/")
def home():

    if "user" not in session:
        return redirect("/login")
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM drones")
    total_drones = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM missions")
    total_missions = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM battery_logs WHERE battery_level < 20")
    low_battery = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM collision_logs WHERE distance < 10")
    collision_count = cursor.fetchone()[0]

    conn.close()

    return render_template(
        "dashboard.html",
        total_drones=total_drones,
        total_missions=total_missions,
        low_battery=low_battery,
        collision_count=collision_count
    )

# 🚁 Drone Management
@app.route("/drones", methods=["GET","POST"])
def drones():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    if request.method == "POST":

        drone_id = request.form["drone_id"]
        model = request.form["model"]
        manufacturer = request.form["manufacturer"]
        flight_time = request.form["max_flight_time"]
        payload = request.form["max_payload"]

        try:
            cursor.execute(
            "INSERT INTO drones (drone_id,model,manufacturer,max_flight_time,max_payload,status) VALUES (?,?,?,?,?,?)",
            (drone_id,model,manufacturer,flight_time,payload,"Available")
            )

            conn.commit()

        except sqlite3.IntegrityError:
            conn.close()
            return "❌ Drone ID already exists!"

    cursor.execute("SELECT drone_id,model,manufacturer,max_flight_time,max_payload FROM drones")
    drones = cursor.fetchall()

    conn.close()

    return render_template("drones.html", drones=drones)


# 🔴 DELETE DRONE
@app.route("/delete_drone/<drone_id>")
def delete_drone(drone_id):

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM drones WHERE drone_id=?", (drone_id,))
    conn.commit()

    conn.close()

    return redirect("/drones")


# 🚁 Mission Scheduling
@app.route("/missions", methods=["GET","POST"])
def missions():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    if request.method == "POST":

        mission_type = request.form["mission_type"]
        start = request.form["start_time"]
        end = request.form["end_time"]
        origin = request.form["origin"]
        destination = request.form["destination"]
        priority = request.form["priority"]
        drone_id = request.form["drone_id"]

        cursor.execute("""
        SELECT * FROM missions
        WHERE assigned_drone_id = ?
        AND (
            (? BETWEEN start_time AND end_time)
            OR
            (? BETWEEN start_time AND end_time)
        )
        """, (drone_id, start, end))

        conflict = cursor.fetchone()

        if conflict:
            conn.close()
            return "❌ Mission overlaps with existing mission for this drone!"

        else:
            cursor.execute(
            "INSERT INTO missions (mission_type,start_time,end_time,origin_location,destination_location,priority_level,assigned_drone_id) VALUES (?,?,?,?,?,?,?)",
            (mission_type,start,end,origin,destination,priority,drone_id)
            )

            conn.commit()

    cursor.execute("SELECT mission_id,mission_type,start_time,end_time,origin_location,destination_location,assigned_drone_id FROM missions")
    missions = cursor.fetchall()

    conn.close()

    return render_template("missions.html", missions=missions)


# 🔋 Battery Monitoring
@app.route("/battery", methods=["GET","POST"])
def battery():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    if request.method == "POST":

        drone_id = request.form["drone_id"]
        battery_level = int(request.form["battery_level"])   # convert to integer

        cursor.execute(
        "INSERT INTO battery_logs (drone_id,battery_level,timestamp) VALUES (?,?,datetime('now'))",
        (drone_id,battery_level)
        )

        conn.commit()

    cursor.execute("SELECT drone_id,battery_level FROM battery_logs ORDER BY log_id DESC")
    logs = cursor.fetchall()

    conn.close()

    return render_template("battery.html", logs=logs)
# 🚫 No Fly Zones
@app.route("/nofly", methods=["GET","POST"])
def nofly():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    if request.method == "POST":

        name = request.form["zone_name"]
        lat = request.form["latitude"]
        lon = request.form["longitude"]
        radius = request.form["radius"]

        cursor.execute(
        "INSERT INTO nofly_zones (zone_name,latitude,longitude,radius) VALUES (?,?,?,?)",
        (name,lat,lon,radius)
        )

        conn.commit()

    cursor.execute("SELECT zone_name,latitude,longitude,radius FROM nofly_zones")
    zones = cursor.fetchall()

    conn.close()

    return render_template("nofly.html", zones=zones)
# 🚁 Collision Logs
@app.route("/collision", methods=["GET","POST"])
def collision():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    if request.method == "POST":

        drone1 = request.form["drone1"]
        drone2 = request.form["drone2"]
        distance = request.form["distance"]

        cursor.execute(
        "INSERT INTO collision_logs (drone1_id,drone2_id,distance,timestamp) VALUES (?,?,?,datetime('now'))",
        (drone1,drone2,distance)
        )

        conn.commit()

    cursor.execute("SELECT drone1_id,drone2_id,distance FROM collision_logs ORDER BY log_id DESC")
    logs = cursor.fetchall()

    conn.close()

    return render_template("collision.html", logs=logs)
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/login")
# Run app
if __name__ == "__main__":
    init_db()
    app.run(debug=True)
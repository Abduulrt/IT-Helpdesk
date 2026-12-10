import os
from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "bytt-denne-hemmelige-nokkel")

# Databaseinnstillinger. Endre disse hvis MariaDB er satt opp annerledes.
DB_CONFIG = {
    "host": os.environ.get("DB_HOST", "localhost"),
    "user": os.environ.get("DB_USER", "helpdesk"),
    "password": os.environ.get("DB_PASSWORD", "Helpdesk123!"),
    "database": os.environ.get("DB_NAME", "helpdesk_db")
}

def get_db_connection():
    """Lager en tilkobling til MariaDB."""
    return mysql.connector.connect(**DB_CONFIG)

def get_all_tickets():
    """Henter alle supportsaker fra databasen."""
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("""
        SELECT id, name, email, category, description, priority, status, created_at
        FROM tickets
        ORDER BY created_at DESC
    """)
    tickets = cursor.fetchall()
    cursor.close()
    connection.close()
    return tickets

@app.route("/")
def index():
    """Viser oversikten over alle supportsaker."""
    try:
        tickets = get_all_tickets()
        return render_template("index.html", tickets=tickets)
    except Error as error:
        return render_template("error.html", message=str(error)), 500

@app.route("/new", methods=["GET", "POST"])
def new_ticket():
    """Lar en bruker registrere en ny supportsak."""
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        category = request.form.get("category", "").strip()
        description = request.form.get("description", "").strip()
        priority = request.form.get("priority", "Middels")

        if not name or not email or not category or not description:
            flash("Fyll ut alle feltene.", "error")
            return render_template("new_ticket.html")

        if priority not in ["Lav", "Middels", "Høy"]:
            priority = "Middels"

        try:
            connection = get_db_connection()
            cursor = connection.cursor()
            cursor.execute("""
                INSERT INTO tickets (name, email, category, description, priority, status)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (name, email, category, description, priority, "Ny"))
            connection.commit()
            cursor.close()
            connection.close()
            flash("Supportsaken er registrert.", "success")
            return redirect(url_for("index"))
        except Error as error:
            flash(f"Kunne ikke lagre saken: {error}", "error")

    return render_template("new_ticket.html")

@app.route("/update/<int:ticket_id>", methods=["POST"])
def update_ticket(ticket_id):
    """Endrer status på en supportsak."""
    new_status = request.form.get("status")
    allowed_statuses = ["Ny", "Under arbeid", "Ferdig"]

    if new_status not in allowed_statuses:
        flash("Ugyldig status.", "error")
        return redirect(url_for("index"))

    try:
        connection = get_db_connection()
        cursor = connection.cursor()
        cursor.execute(
            "UPDATE tickets SET status = %s WHERE id = %s",
            (new_status, ticket_id)
        )
        connection.commit()
        cursor.close()
        connection.close()
        flash("Statusen er oppdatert.", "success")
    except Error as error:
        flash(f"Kunne ikke oppdatere saken: {error}", "error")

    return redirect(url_for("index"))

if __name__ == "__main__":
    # 0.0.0.0 gjør serveren tilgjengelig på lokalnettverket.
    app.run(host="0.0.0.0", port=5000, debug=False)

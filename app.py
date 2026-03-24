from flask import Flask, render_template, request
import sqlite3
from flask_mail import Mail, Message




app = Flask(__name__)

# Email configuration
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USERNAME'] = 'yourgmail@gmail.com'
app.config['MAIL_PASSWORD'] = 'your_app_password'
app.config['MAIL_USE_TLS'] = False
app.config['MAIL_USE_SSL'] = True

mail = Mail(app)

@app.route("/admin")
def admin():

    conn = sqlite3.connect("restaurant.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM reservations")
    data = cur.fetchall()

    conn.close()

    return render_template("admin.html", reservations=data)

@app.route("/", methods=["GET","POST"])
def index():
    message = ""  # default

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        date = request.form["date"]
        time = request.form["time"]
        guests = request.form["guests"]

        conn = sqlite3.connect("restaurant.db")
        cur = conn.cursor()

        cur.execute("INSERT INTO reservations (name,email,phone,date,time,guests) VALUES (?,?,?,?,?,?)",
                    (name,email,phone,date,time,guests))

        conn.commit()
        conn.close()

        message = "✅ Reservation Successful! See you soon 🍽️"

    return render_template("index.html", message=message)


@app.route("/contact", methods=["POST"])
def contact():

    name = request.form["name"]
    email = request.form["email"]
    message = request.form["message"]

    msg = Message(
        "New Contact Message",
        sender="yourgmail@gmail.com",
        recipients=["owner@gmail.com"]
    )

    msg.body = f"""
    New message from restaurant website

    Name: {name}
    Email: {email}

    Message:
    {message}
    """

    mail.send(msg)

    return "Message Sent Successfully!"
if __name__ == "__main__":
    app.run(debug=True)
@app.route("/contact")
def contact_page():
    return render_template("contact.html")

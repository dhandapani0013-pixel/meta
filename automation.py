from flask import Flask, request
import gspread
from google.oauth2.service_account import Credentials

app = Flask(__name__)

# Google API Setup
SCOPES = [
        "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

creds = Credentials.from_service_account_file(
    "service_account.json",
    scopes=SCOPES
)

client = gspread.authorize(creds)

# Replace with your Google Sheet name
sheet = client.open_by_key("1cdEXrHSjPK8_Wff9RYZ4SUn9zKoo06XTIPoaDXrlRo0").sheet1


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]

        # Add a new row to Google Sheets
        sheet.append_row([name, email, phone])

        return f"""
        <h2>Form Submitted Successfully!</h2>

        <p><b>Name:</b> {name}</p>
        <p><b>Email:</b> {email}</p>
        <p><b>Phone:</b> {phone}</p>

        <h3>Data Saved to Google Sheets ✅</h3>

        <a href="/">Go Back</a>
        """

    return """
    <!DOCTYPE html>
    <html>
    <head>
    <title>Registration Form</title>
    </head>

    <body>

    <h2>Registration Form</h2>

    <form method="POST">

    <input type="text" name="name" placeholder="Enter Name" required><br><br>

    <input type="email" name="email" placeholder="Enter Email" required><br><br>

    <input type="text" name="phone" placeholder="Enter Phone Number" required><br><br>

    <button type="submit">Submit</button>

    </form>

    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
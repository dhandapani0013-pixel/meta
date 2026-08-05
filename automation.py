from flask import Flask, request
import pandas as pd
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]

        new_data = pd.DataFrame({
            "Name": [name],
            "Email": [email],
            "Phone": [phone]
        })

        file_name = "customers.xlsx"

        if os.path.exists(file_name):
            existing_data = pd.read_excel(file_name)
            updated_data = pd.concat([existing_data, new_data], ignore_index=True)
        else:
            updated_data = new_data

        updated_data.to_excel(file_name, index=False)

        return f"""
        <h2>Form Submitted Successfully!</h2>

        <p><b>Name:</b> {name}</p>
        <p><b>Email:</b> {email}</p>
        <p><b>Phone:</b> {phone}</p>

        <h3>Data Saved to Excel</h3>

        <a href="/">Go Back</a>
        """

    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Registration Form</title>
        <style>

        body{
            font-family:Arial;
            background:#f4f4f4;
        }

        .container{
            width:400px;
            margin:auto;
            margin-top:50px;
            background:black;
            padding:20px;
            border-radius:10px;
        }

        h2{
            color:white;
            text-align:center;
        }

        input{
            width:100%;
            padding:10px;
            margin-bottom:15px;
        }

        button{
            width:100%;
            padding:12px;
            background:blue;
            color:white;
            border:none;
            cursor:pointer;
        }

        </style>
    </head>

    <body>

    <div class="container">

    <h2>Registration Form</h2>

    <form method="POST">

    <input type="text" name="name" placeholder="Enter Name" required>

    <input type="email" name="email" placeholder="Enter Email" required>

    <input type="text" name="phone" placeholder="Enter Phone Number" required>

    <button type="submit">Submit</button>

    </form>

    </div>

    </body>

    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
from flask import Flask, render_template, request, jsonify, session, redirect, url_for
import pymysql
from werkzeug.security import generate_password_hash, check_password_hash
import pandas as pd
from rapidfuzz import process
import job_pred
import coll_compare
import college_pred

pymysql.install_as_MySQLdb()
app = Flask(__name__)
app.secret_key = "your_secret_key"  # Change this for security
colleges = 'SSGMC_Hackathon/static/colleges.csv'  # Update the correct path

def get_db_connection():
    """Establish a database connection."""
    try:
        conn = pymysql.connect(
            host="localhost",
            user="root",       # Change if using a different MySQL user
            password="",       # Default password is empty in XAMPP
            database="ssgmc_hackathon",
            cursorclass=pymysql.cursors.DictCursor  # Ensures results are dictionaries
        )
        return conn
    except pymysql.MySQLError as e:
        print("Error connecting to MySQL:", e)
        return None

def create_users_table():
    """Create the users table if it does not exist."""
    conn = get_db_connection()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    email VARCHAR(255) UNIQUE NOT NULL,
                    mobileNo VARCHAR(15) UNIQUE NOT NULL,
                    password VARCHAR(255) NOT NULL,
                    userType ENUM('student', 'jobseeker') NOT NULL
                )
            """)
            conn.commit()
            print("Table 'users' checked/created successfully.")
        except pymysql.MySQLError as e:
            print("Error creating table:", e)
        finally:
            conn.close()

# Ensure the table exists before starting the server
create_users_table()

# Home route
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/search")
def search():
    df=pd.read_csv(colleges)
    query = request.args.get("query", "").strip().lower()
    category = request.args.get("category", "all")

    if not query:
        return jsonify([])  # Return empty list if no query

    if category == "colleges":
        results = df[df["College Name"].str.lower().str.contains(query, na=False)]
    else:
        results = pd.DataFrame()  # Return empty DataFrame if invalid category

    # Replace NaN values with empty strings or appropriate defaults
    results = results.fillna("N/A")

    return jsonify(results.to_dict(orient="records"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")  

    try:
        data = request.get_json()  
        email = data.get("email")
        password = data.get("password")
        role = data.get("role")

        if not email or not password:
            return jsonify({"success": False, "error": "Missing email or password!"})

        conn = get_db_connection()
        if not conn:
            return jsonify({"success": False, "error": "Database connection failed!"})

        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
        user = cursor.fetchone()
        conn.close()

        if user and check_password_hash(user["password"], password):
            session["email"] = email  # Store session
            return jsonify({"success": True, "redirect_url": "/"})
        
        return jsonify({"success": False, "error": "Invalid credentials!"})

    except Exception as e:
        return jsonify({"success": False, "error": str(e)})


# Signup route
@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        email = request.form.get("email")
        mobileNo = request.form.get("phone")
        password = request.form.get("password")
        userType = request.form.get("role")

        if not email or not mobileNo or not password or not userType:
            return render_template("createacc.html", error="All fields are required!")

        hashed_password = generate_password_hash(password)

        try:
            conn = get_db_connection()
            if conn:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO users (email, mobileNo, password, userType) VALUES (%s, %s, %s, %s)",
                    (email, mobileNo, hashed_password, userType)
                )
                conn.commit()
                cursor.close()
                conn.close()
                return redirect("/login")
        except pymysql.IntegrityError:
            return render_template("createacc.html", error="Email or Phone number already exists!")
        except pymysql.MySQLError as e:
            print("Database Error:", e)
            return render_template("createacc.html", error="Database error, try again later!")

    return render_template("createacc.html")


@app.route("/college/<name>")
def college_details(name):
    collegesdf=pd.read_csv(colleges)
    college_row = collegesdf[collegesdf["College Name"] == name]

    if college_row.empty:
        return "College not found", 404

    college = college_row.iloc[0].to_dict()  # Convert the first matching row to a dictionary

    return render_template("collegedetails.html", college=college)

@app.route("/colleges")
def college():
    return render_template("college_pred.html")


@app.route('/get_colleges', methods=['GET'])
def get_colleges():
    percentile = request.args.get('percentile', type=float) 
    score_type = request.args.get('score_type', type=str)

    if percentile is None or score_type is None:
        return jsonify({"error": "Missing percentile or score_type"}), 400

    col_list = college_pred.get_matching_colleges(percentile, score_type)

    college_data = col_list.to_dict(orient="records") 

    return jsonify({"colleges": college_data})

@app.route('/jobs')
def jobs():
    return render_template("job_pred.html")

@app.route("/predict_job", methods=["POST"])
def predict_job_route():
    data = request.json

    city = data.get("city")
    category1 = data.get("branch")  # Assuming "Your Branch" is the first category
    category2 = data.get("category")  # "Preferred Category"

    if not city or not category1 or not category2:
        return jsonify({"error": "All fields are required"}), 400

    # Get job predictions
    job_count, job_titles, job_descriptions, company_names = job_pred.get_jobs(city, category1, category2, df = pd.read_csv("SSGMC_Hackathon/static/jobs_new.csv"))

    response = {
        "job_count": job_count,
        "job_titles": job_titles,
        "job_descriptions": job_descriptions,
        "company_names": company_names,
    }

    return jsonify(response)


@app.route("/compare")
def compare():
    return render_template("coll_compare.html")   

@app.route('/compare_colleges', methods=['POST'])
def compareCol():
    data = request.json
    college1 = data.get("college1")
    college2 = data.get("college2")

    if not college1 or not college2:
        return jsonify({"error": "Both college names are required"}), 400

    comparison, better_college = coll_compare.compare_colleges(college1, college2)

    if comparison is None:
        return jsonify({"error": "One or both colleges not found"}), 404

    return jsonify({"comparison": comparison.to_dict(orient="records"), "better_college": better_college})

@app.route("/chatbot")
def chatbot():
    return render_template("chatbot.html")
# Logout route
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)

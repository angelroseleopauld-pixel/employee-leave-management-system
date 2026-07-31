from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# -------------------------------
# Login Page
# -------------------------------
@app.route("/")
def index():
    return render_template("aindex.html")


# -------------------------------
# Login Validation
# -------------------------------
@app.route("/login", methods=["POST"])
def login():

    employee_id = request.form.get("employeeId")
    password = request.form.get("password")

    # Sample Login
    if employee_id == "EMP001" and password == "1234":
        return redirect(url_for("portal"))

    return "Invalid Employee ID or Password"


# -------------------------------
# Leave Application Page
# -------------------------------
@app.route("/portal")
def portal():
    return render_template("bportal.html")


# -------------------------------
# Submit Leave Application
# -------------------------------
@app.route("/leave/apply", methods=["POST"])
def apply_leave():

    employee_name = request.form.get("employeeName")
    employee_id = request.form.get("employeeId")
    email = request.form.get("email")
    department = request.form.get("department")
    manager = request.form.get("manager")
    leave_type = request.form.get("leaveType")
    from_date = request.form.get("fromDate")
    to_date = request.form.get("toDate")
    from_time = request.form.get("fromTime")
    to_time = request.form.get("toTime")
    reason = request.form.get("reason")

    # Print in terminal (for testing)
    print("Employee Name :", employee_name)
    print("Employee ID   :", employee_id)
    print("Email         :", email)
    print("Department    :", department)
    print("Manager       :", manager)
    print("Leave Type    :", leave_type)
    print("From Date     :", from_date)
    print("To Date       :", to_date)
    print("From Time     :", from_time)
    print("To Time       :", to_time)
    print("Reason        :", reason)

    return render_template("csuccess.html")


# -------------------------------
# Leave History Page
# -------------------------------
@app.route("/history")
def history():
    return render_template("dhistory.html")


# -------------------------------
# Run Application
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True)
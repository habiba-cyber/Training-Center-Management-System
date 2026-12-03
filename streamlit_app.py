import streamlit as st
import pandas as pd
import os
from datetime import datetime

FILE_PATH = "students_data.csv"

# Login Function
def login():
    st.title("Login - Training Center Management System")
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False

    if not st.session_state.logged_in:
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        if st.button("Login"):
            admin_user = os.environ.get("ADMIN_USER", "admin")
            admin_pass = os.environ.get("ADMIN_PASS", "change-me-locally")
            if username == admin_user and password == admin_pass:
                st.session_state.logged_in = True
                st.success("Login successful!")
            else:
                st.error("Invalid credentials")
    return st.session_state.logged_in

# 📤 Load students
def load_students():
    if os.path.exists(FILE_PATH):
        try:
            df = pd.read_csv(FILE_PATH)
            expected_cols = ["Roll No", "Name", "Email", "Phone", "Age", "Course"]
            if all(col in df.columns for col in expected_cols):
                return df
        except:
            pass
    return pd.DataFrame(columns=["Roll No", "Name", "Email", "Phone", "Age", "Course"])

# 🔢 Generate unique roll number
def generate_roll_number():
    df = load_students()
    year = datetime.now().year
    if df.empty:
        return f"{year}-001"
    last_roll = df["Roll No"].iloc[-1]
    last_number = int(last_roll.split("-")[1])
    new_number = str(last_number + 1).zfill(3)
    return f"{year}-{new_number}"

# 📥 Save student
def save_student(student):
    df = pd.DataFrame([student])
    if os.path.exists(FILE_PATH):
        df.to_csv(FILE_PATH, mode='a', index=False, header=False)
    else:
        df.to_csv(FILE_PATH, index=False)

# 🗑️ Delete student
def delete_student(roll_no):
    df = load_students()
    df = df[df["Roll No"] != roll_no]
    df.to_csv(FILE_PATH, index=False)

# ✏️ Update student
def update_student(roll_no, updated_data):
    df = load_students()
    for key, value in updated_data.items():
        if key in df.columns:
            df.loc[df["Roll No"] == roll_no, key] = value
    df.to_csv(FILE_PATH, index=False)

# 🎓 Dashboard
def dashboard():
    st.title("🎓 Training Center Dashboard")

    if st.button("🔓 Logout"):
        st.session_state.logged_in = False
        st.experimental_rerun()

    courses = ["Office Management", "Web Developer", "Digital Designing", "Video Editing", "Freelancing"]
    menu = ["Enroll Student", "View All", "Update Student", "Delete Student"]
    choice = st.sidebar.radio("📋 Select Option", menu)

    if choice == "Enroll Student":
        st.subheader("📥 Enroll New Student")
        roll_no = generate_roll_number()
        st.info(f"Auto-generated Roll No: **{roll_no}**")
        name = st.text_input("Full Name")
        email = st.text_input("Email")
        phone = st.text_input("Phone")
        age = st.number_input("Age", 10, 100)
        course = st.selectbox("Select Course", courses)
        if st.button("Enroll"):
            if name and email:
                student = {"Roll No": roll_no, "Name": name, "Email": email, "Phone": phone, "Age": age, "Course": course}
                save_student(student)
                st.success(f"{name} enrolled in {course} with Roll No {roll_no}!")
            else:
                st.warning("Name and Email are required!")

    elif choice == "View All":
        st.subheader("📋 All Enrolled Students")
        df = load_students()
        if not df.empty:
            st.dataframe(df)
        else:
            st.info("No student records found.")

    elif choice == "Update Student":
        st.subheader("✏️ Update Student Info")
        df = load_students()
        if not df.empty:
            selected_roll = st.selectbox("Select Roll No to Update", df["Roll No"].unique())
            student = df[df["Roll No"] == selected_roll]
            if not student.empty:
                student = student.iloc[0]
                name = st.text_input("Name", student["Name"])
                email = st.text_input("Email", student["Email"])
                phone = st.text_input("Phone", student["Phone"])
                age = st.number_input("Age", 10, 100, int(student["Age"]))
                course = st.selectbox("Course", courses, index=courses.index(student["Course"]))
                if st.button("Update"):
                    updated_data = {
                        "Roll No": selected_roll,
                        "Name": name,
                        "Email": email,
                        "Phone": phone,
                        "Age": age,
                        "Course": course
                    }
                    update_student(selected_roll, updated_data)
                    st.success("Student updated successfully!")
            else:
                st.warning("Student not found.")
        else:
            st.warning("No student data to update.")

    elif choice == "Delete Student":
        st.subheader("🗑️ Delete Student Record")
        df = load_students()
        if not df.empty:
            selected_roll = st.selectbox("Select Roll No to Delete", df["Roll No"].unique())
            if st.button("Delete"):
                delete_student(selected_roll)
                st.success("Student deleted successfully!")
        else:
            st.warning("No student data to delete.")

# Run the App
if __name__ == "__main__":
    if login():
        dashboard()

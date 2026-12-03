# Training Center Management System

A lightweight student enrollment and administration dashboard built with **Streamlit** and **Pandas**, backed by persistent CSV storage (`students_data.csv`).

## Features

- **Session-Based Login**: Protects dashboard access using Streamlit session state authentication
- **Auto Roll-Number Generation**: Automatically assigns sequential annual roll numbers in `YYYY-001` format based on existing records
- **Full CSV CRUD Operations**:
  - **Enroll Student**: Add new students with Name, Email, Phone, Age, and Course (`Office Management`, `Web Developer`, `Digital Designing`, `Video Editing`, `Freelancing`)
  - **View All**: Browse all enrolled student records in an interactive table
  - **Update Student**: Select a student by Roll No and edit their profile or course
  - **Delete Student**: Remove student records by Roll No

## Project Structure

```text
Traning Center management system/
├── streamlit_app.py
├── students_data.csv
├── README.md
└── .gitignore
```

## Tech Stack

- **Python**
- **Streamlit**
- **Pandas**

## Getting Started

1. **Install dependencies:**
   ```bash
   pip install streamlit pandas
   ```

2. **Configure environment variables (optional):**
   Set `ADMIN_USER` (default: `admin`) and `ADMIN_PASS` (default: `change-me-locally`) before running in production.

3. **Run the application:**
   ```bash
   streamlit run streamlit_app.py
   ```

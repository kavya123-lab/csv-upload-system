#  CSV Upload & Processing System

##  Overview
This project is a CSV file upload and processing system built using Django. It allows users to upload CSV files, validate the data, store it in a database, and display it with search, filtering, and pagination features.

---

##  Features
- Upload CSV files
- Validate file type and structure
- Handle invalid rows gracefully
- Update existing records (Upsert logic)
- Search by name or email
- Filter by age
- Pagination for efficient data handling
- Clean and responsive Bootstrap UI

---

## 🛠️ Tech Stack
- Backend: Django
- Database: SQLite
- Data Processing: Pandas
- Frontend: HTML + Bootstrap

---

## 📂 CSV Format
The CSV file must contain the following columns:

name,email,age

### Example:
John Doe,john@gmail.com,25

---

## ⚙️ Setup Instructions

### 1. Clone the repository
git clone https://github.com/kavya123-lab/csv-upload-system.git

cd csv_project
### 2. Install dependencies
pip install -r requirements.txt
### 3. Run migrations
python manage.py migrate
### 4. Run server
python manage.py runserver
### 5. Open in browser
http://127.0.0.1:8000/

---

## 📸 Screenshot

(Add your screenshot below after uploading image)

![App Screenshot](screenshot.png)

---

## 🎥 Demo Video
https://drive.google.com/file/d/1LEl5Yc5GoRzHtFuUhlHw4YT0ncy5DLBa/view?usp=drive_link
---

##  Design Decisions
- Used a fixed schema for structured data validation
- Implemented upsert logic using Django’s `update_or_create`
- Used pandas for efficient CSV parsing
- Handled malformed rows using `on_bad_lines='skip'`
- Added search, filter, and pagination for better user experience

---

##  Future Improvements
- Drag and drop file upload
- Progress bar for uploads
- Export filtered data
- Support dynamic CSV formats

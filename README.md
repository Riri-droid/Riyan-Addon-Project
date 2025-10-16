# Web Application Projects

This workspace contains two Python Flask web applications:

## Project 1: BMI Calculator

A web-based Body Mass Index (BMI) calculator where users can enter their height and weight to check their BMI category.

### Features
- Calculate BMI based on height (cm) and weight (kg)
- Display BMI value and category
- Color-coded results for different BMI categories:
  - **Underweight**: BMI < 18.5 (Blue)
  - **Normal**: 18.5 ≤ BMI < 24.9 (Green)
  - **Overweight**: 25 ≤ BMI < 29.9 (Orange)
  - **Obese**: BMI ≥ 30 (Red)

### How to Run
1. Navigate to the BMI_Calculator directory:
   ```bash
   cd BMI_Calculator
   ```

2. Run the Flask application:
   ```bash
   python app.py
   ```

3. Open your browser and go to: `http://localhost:5000`

---

## Project 2: To-Do List App

A web-based To-Do List application where users can add, view, and delete tasks.

### Features
- Add new tasks
- View all tasks in a dynamic list
- Delete individual tasks
- Clear all tasks at once
- Tasks are stored persistently in a JSON file
- Task statistics display

### How to Run
1. Navigate to the ToDo_List_App directory:
   ```bash
   cd ToDo_List_App
   ```

2. Run the Flask application:
   ```bash
   python app.py
   ```

3. Open your browser and go to: `http://localhost:5001`

---

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Setup Instructions

1. **Install Python Dependencies**
   
   From the root directory (`Addon`), run:
   ```bash
   pip install -r requirements.txt
   ```

   Or install Flask directly:
   ```bash
   pip install Flask
   ```

2. **Verify Installation**
   ```bash
   python -m flask --version
   ```

---

## Project Structure

```
Addon/
├── BMI_Calculator/
│   ├── app.py                 # Flask backend for BMI calculator
│   ├── templates/
│   │   └── index.html        # HTML template
│   └── static/
│       └── style.css         # CSS styling
│
├── ToDo_List_App/
│   ├── app.py                 # Flask backend for To-Do list
│   ├── tasks.json            # Task storage (created automatically)
│   ├── templates/
│   │   └── index.html        # HTML template
│   └── static/
│       └── style.css         # CSS styling
│
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

---

## Technologies Used
- **Backend**: Python, Flask
- **Frontend**: HTML, CSS
- **Storage**: JSON (for To-Do List)
- **Platform**: Cross-platform (Windows, Linux, macOS)

---

## Notes

- Both applications run on different ports to avoid conflicts:
  - BMI Calculator: Port 5000
  - To-Do List App: Port 5001

- The To-Do List app stores tasks in `tasks.json` file in the same directory as `app.py`

- Both applications are set to run in debug mode for development purposes

---

## Troubleshooting

### Flask not found
If you get an error that Flask is not found, make sure you've installed it:
```bash
pip install Flask
```

### Port already in use
If the port is already in use, you can change the port number in the `app.py` file:
```python
app.run(debug=True, port=XXXX)  # Change XXXX to desired port
```

### Permission errors
On Linux/macOS, you may need to use `python3` instead of `python`:
```bash
python3 app.py
```

---

## Future Enhancements

### BMI Calculator
- Add metric/imperial unit conversion
- Show BMI history
- Add weight recommendations

### To-Do List
- Add task priorities
- Add due dates
- Add task categories/tags
- Add task completion status (mark as done)
- Add task editing functionality

---

## License
These projects are for educational purposes.

---

## Author
Created as part of a Python Flask web development learning project.

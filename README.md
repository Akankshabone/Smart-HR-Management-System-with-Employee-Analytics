# HR Management System

## Overview
This is a comprehensive HR Management System built with Python, featuring both a web-based interface using Flask and a command-line interface. The system allows for employee management, data analytics, and visualization.

## Technologies Used

### Backend
- **Python 3.x**: Core programming language
- **Flask**: Web framework for the web application
- **SQLite**: Lightweight database for data storage
- **Pandas**: Data manipulation and analysis library
- **Matplotlib**: Data visualization library

### Frontend
- **HTML5**: Markup language for web pages
- **CSS3**: Styling for web pages
- **Jinja2**: Templating engine (built into Flask)

### Additional Libraries
- **asyncio**: For asynchronous operations
- **sqlite3**: Python's built-in SQLite interface

## Project Structure

```
hr_project/
├── app.py              # Main Flask application
├── main.py             # Command-line interface
├── models.py           # Employee data models (OOP)
├── crud.py             # CRUD operations for employees
├── db.py               # Database connection and table creation
├── auth.py             # Authentication logic
├── analytics.py        # Data analysis and visualization
├── utils.py            # Utility functions and validations
├── requirements.txt    # Python dependencies
├── hr.db               # SQLite database file (created at runtime)
├── __pycache__/        # Python bytecode cache
├── static/             # Static files (CSS, JS, images)
└── templates/          # HTML templates
    ├── login.html
    ├── dashboard.html
    ├── add_employee.html
    ├── update.html
    └── charts.html
```

## Features

### Web Application (Flask)
- **User Authentication**: Simple login system with session management
- **Dashboard**: Overview of employee statistics (total count, average salary)
- **Employee Management**:
  - Add new employees
  - View all employees
  - Update employee information
  - Delete employees
- **Analytics & Visualization**: Charts showing salary distribution by department

### Command-Line Interface
- All CRUD operations for employees
- Data analytics dashboard
- Data visualization (matplotlib plots)
- Asynchronous data fetching demo

### Data Models
- **Person**: Base class with ID and name
- **Employee**: Inherits from Person, adds department and role
- **SalariedEmployee**: Inherits from Employee, adds salary with calculation logic
- **ContractEmployee**: Inherits from Employee, adds hours and rate for contract workers

## Installation and Setup

### Prerequisites
- Python 3.6 or higher
- pip (Python package installer)

### Step-by-Step Installation

1. **Clone or Download the Project**
   ```
   # If using git
   git clone <repository-url>
   cd hr_project
   ```

2. **Install Dependencies**
   ```
   pip install flask pandas matplotlib
   ```
   Note: Update `requirements.txt` with all dependencies if needed.

3. **Database Setup**
   The database will be created automatically when you run the application. The `create_table()` function in `db.py` creates the `employees` table with the following schema:
   - id: INTEGER PRIMARY KEY AUTOINCREMENT
   - name: TEXT
   - dept: TEXT
   - role: TEXT
   - salary: REAL
   - type: TEXT (SalariedEmployee or ContractEmployee)

4. **Run the Web Application**
   ```
   python app.py
   ```
   - Open your browser and go to `http://localhost:5000`
   - Login with username: `admin`, password: `123`

5. **Run the Command-Line Interface (Alternative)**
   ```
   python main.py
   ```
   Follow the menu options to interact with the system.

## Usage

### Web Interface
1. **Login**: Use the default credentials (admin/123)
2. **Dashboard**: View employee statistics
3. **Add Employee**: Fill the form to add new employees
4. **Update/Delete**: Use the dashboard links to modify or remove employees
5. **Charts**: View salary analytics by department

### CLI Interface
1. Run `python main.py`
2. Choose from the menu:
   - Add, view, update, or delete employees
   - View dashboard statistics
   - Generate visualizations
   - Test async functionality

## API Endpoints (Flask Routes)

- `GET/POST /`: Login page
- `GET /logout`: Logout
- `GET /dashboard`: Main dashboard
- `GET/POST /add`: Add new employee
- `GET/POST /update/<id>`: Update employee
- `GET /delete/<id>`: Delete employee
- `GET /charts`: Analytics charts

## Data Analysis Features

- **Dashboard Metrics**: Total employees, average salary, max salary
- **Department-wise Analysis**: Average salary by department
- **Visualization**: Bar charts for salary distribution
- **Filtering**: High salary employees filter

## Security Features

- Session-based authentication
- Protected routes (redirect to login if not authenticated)
- Input validation for names and salaries

## Future Enhancements

- User registration and role-based access control
- More advanced analytics and reporting
- REST API endpoints
- Email notifications
- Employee attendance tracking
- Payroll management
- Integration with external HR systems

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open-source. Please check the license file for details.

## Support

For issues or questions, please create an issue in the repository or contact the development team.
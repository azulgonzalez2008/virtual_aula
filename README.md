# Virtual Classroom Application

This project is a virtual classroom application built using Flask, designed to facilitate online learning through user authentication, course management, student assignments, content publication, and evaluation management.

## Features

- **User Authentication**: Secure login and registration for users.
- **Course Management**: Create, modify, and delete courses.
- **Assignment Management**: Create and manage assignments for courses.
- **Evaluation Management**: Create and manage evaluations for courses.
- **Responsive Design**: User-friendly interface with HTML, CSS, and JavaScript.

## Project Structure

```
virtual-classroom-app
├── app
│   ├── __init__.py
│   ├── models
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── course.py
│   │   ├── assignment.py
│   │   └── evaluation.py
│   ├── routes
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── courses.py
│   │   ├── assignments.py
│   │   └── evaluations.py
│   ├── templates
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── login.html
│   │   ├── dashboard.html
│   │   └── course.html
│   ├── static
│   │   ├── css
│   │   │   └── style.css
│   │   └── js
│   │       └── main.js
│   └── utils
│       ├── __init__.py
│       └── db.py
├── config.py
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd virtual-classroom-app
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

4. Set up the database:
   - Configure your database settings in `config.py`.
   - Run the necessary migrations (if applicable).

## Running the Application

To start the Flask application, run the following command:
```
flask run
```

Visit `http://127.0.0.1:5000` in your web browser to access the application.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.

## License

This project is licensed under the MIT License - see the LICENSE file for details.
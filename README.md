# Personal Portfolio Website System

This project is a complete, full-stack portfolio website system built with Python and Flask. It allows individuals to create a professional online presence by showcasing their work, skills, and experience.

## Features

*   **User Management:** Secure user registration and login system.
*   **Profile Creation:** Users can create and edit a personal profile with their name, bio, skills, and work experience.
*   **Project Showcase:** A dedicated section for users to upload and manage their projects, including titles, descriptions, and images.
*   **Blog/News:** A built-in blog for users to post updates, articles, or news.
*   **Contact Form:** A simple and functional contact form that sends an email to the user.
*   **Public Views:** Public-facing routes for visitors to view a user's portfolio, including their profile, projects, and blog.
*   **Responsive Design:** The application is designed to work smoothly on mobile, tablet, and desktop screens.
*   **Content Management:** Users have full control to edit their profile, projects, and blog posts.
*   **Database Migrations:** Database schema changes are managed with Flask-Migrate.

## Getting Started

These instructions will get you a copy of the project up and running on your local machine for development and testing purposes.

### Prerequisites

*   Python 3.x
*   pip

### Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/your-username/portfolio-website.git
    cd portfolio-website
    ```

2.  **Create and activate a virtual environment:**

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up environment variables:**

    Create a `.env` file in the root of the project and add the following environment variables. You can use the `.env.example` file as a template.

    ```
    SECRET_KEY=your-super-secret-key
    EMAIL_USER=your-email@example.com
    EMAIL_PASS=your-email-password
    EMAIL_RECIPIENT=your-recipient-email@example.com
    ```

5.  **Initialize the database:**

    ```bash
    export FLASK_APP=app.py
    flask db upgrade
    ```

6.  **Run the application:**

    ```bash
    python app.py
    ```

    The application will be running at `http://127.0.0.1:5000`.

## Running the Tests

To run the automated tests for this system, use the following command:

```bash
python test_app.py
```

## Built With

*   [Flask](https://flask.palletsprojects.com/) - The web framework used
*   [Flask-SQLAlchemy](https://flask-sqlalchemy.palletsprojects.com/) - ORM for database management
*   [Flask-Migrate](https://flask-migrate.readthedocs.io/) - For handling database migrations
*   [Flask-Bcrypt](https://flask-bcrypt.readthedocs.io/) - For password hashing
*   [Flask-Login](https://flask-login.readthedocs.io/) - For managing user sessions
*   [Flask-WTF](https://flask-wtf.readthedocs.io/) - For handling forms
*   [Pillow](https://python-pillow.org/) - For image processing

## License

This project is licensed under the MIT License - see the [LICENSE.md](LICENSE.md) file for details.

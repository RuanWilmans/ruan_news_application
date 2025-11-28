Sports News App - Capstone Project


 Summary
 This is the final project for my HyperionDev Software Engineering bootcamp.  It is a Django web app where anyone can read sports news stories, journalists can send in new stories, and editors can read and approve them.

 The project uses:

 - Django 5 - A bespoke user model with roles (Reader, Journalist, Editor) - MariaDB as the main database for the app
 - Use Django REST Framework to make a basic JSON API
 - Sphinx for writing documentation
 - Optional Docker support for executing the project in a container

 Setting up a virtual environment locally
 ==============================
 1. Make a virtual environment and turn it on:

     python -m venv .venv .venv\Scripts\activate # Windows

 2. Set up the dependencies:

     pip install -r requirements.txt

 3. Make a .env file in the root of the project that has at least

     DJANGO_SECRET_KEY=change-me DB_NAME=news_app DB_USER=news_user DB_PASSWORD=Strong! Pass123 DB_HOST=127.0.0.1 DB_PORT=3306

 4. Check that MariaDB is running and that the database and user are there.

 5. Use the migrations:

     migrate python manage.py

 6. Make a superuser so you can go into the admin site:

     python manage.py  makesuperuser

 7. Start the server for development:

     python manage.py runserver

 8. Use a browser to go to http://127.0.0.1:8000/ to see the site.

 Roles and registration for users
 ===========================
 - Journalists and readers sign up at `/accounts/register/`
 - Once they sign up, they are logged in and taken to the main page.
 - The Django admin makes editors, who can read articles on the review page.

 Creating the Sphinx documentation
 =================================
 The "docs/" folder has the Sphinx project.

 To make the HTML docs on Windows::

     cd docs .\make.bat html

 The HTML files that were made are in `docs_build_html`.  To read the documentation, open `docs\_build\html\index.html` in a web browser.

 Using Docker to run the project
 There is also a simple Dockerfile in the repository that lets you run the app in a container.

 To make the Docker image from the project's root:

     docker build -t sports-news-app .

 To run the container and make it available on port 8000:

     docker run -p 8000:8000 sports-news-app

 After that, go to your browser and type in http://127.0.0.1:8000/.

 A note regarding the database
 -----------------------
 As needed for the capstone project, the primary project is set up to use MariaDB.  I utilize a small SQLite database inside the optional Docker container (managed by the `USE_DOCKER` environment variable in `settings.py`) so that the container can run on its own without needing a separate MariaDB server.
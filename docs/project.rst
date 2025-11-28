Sports News Application
=======================

Overview
--------

The Sports News Application is a small Django project that lets users
read and publish sports articles.

The system supports three types of users:

* **Readers** – can browse the home page and read approved articles.
* **Journalists** – can write new articles and newsletters.
* **Editors** – review and approve articles before they appear on the site.

Main Features
-------------

* Public home page that lists all approved sports articles.
* Custom user model with roles for Readers, Journalists and Editors.
* Relationship between **publishers**, **journalists** and **articles**.
* Articles must be approved by an editor before they are visible.
* Simple newsletter model that can be linked to a publisher or journalist.
* REST API endpoints for:

  * All approved articles.
  * Articles for a specific publisher.
  * Articles for a specific journalist.

Data Model Summary
------------------

The main Django models are:

* ``Publisher`` – represents a publishing organisation. It has a name,
  a description, and relationships to editor and journalist users.
* ``Article`` – a news article with a title, body, publisher, journalist,
  approval flag and created date.
* ``Newsletter`` – a short newsletter that can be linked to a publisher
  and a journalist.

Each model contains docstrings that explain its purpose and the most
important fields. These docstrings are used by Sphinx to generate
API documentation.

How to Run the Project
----------------------

1. Create and activate a virtual environment.
2. Install the dependencies from ``requirements.txt``::

     python -m pip install -r requirements.txt

3. Set up the MySQL database and update the ``.env`` file if needed.
4. Run the database migrations::

     python manage.py migrate

5. Create a superuser::

     python manage.py createsuperuser

6. Start the development server::

     python manage.py runserver

The site will be available at ``http://127.0.0.1:8000/``.

How to Build the Documentation
------------------------------

From the ``docs`` folder, build the HTML documentation with:

.. code-block:: bash

   make html

(or on Windows, use ``make.bat html``)

The generated HTML files will be placed in ``docs/_build/html``.
Open ``index.html`` in a browser to view the documentation.

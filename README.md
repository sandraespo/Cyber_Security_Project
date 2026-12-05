# Cyber Security Project - Journal

The polls application is the original Django tutorial application. It is not part of the cybersecurity project or its vulnerability demonstrations.
The course project features and security flaws are in the accounts and journal applications.
The project contains intentional security flaws for learning. Run it locally only.

## Installation

### Install the project

You need Linux, Python 3.10.12, and Git. To install the project, run:

```bash
git clone https://github.com/sandraespo/Cyber_Security_Project.git
cd Cyber_Security_Project
python3 -m pip install --user -r requirements.txt
```

## Command line operations

### Run the project

To start the website, run:

```bash
python3 manage.py migrate
python3 manage.py runserver
```

Open <http://127.0.0.1:8000/> in your browser.

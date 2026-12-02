# TaskOrbit - Task & Workflow Management

**Build Organise Track Complete**

TaskOrbit is a full-stack task management application built with Python, Flask, PostgreSQL, HTML, CSS and JavaScript.

### Features
- Create, update and delete tasks.
- Mark tasks as completed or pending.
- Filter tasks by status.
- Dashboard with task statistics.
- Persistent PostgreSQL storage.

### Technology Stack
- Python 3.12 & Flask
- PostgreSQL & Psycopg
- HTML, CSS & JavaScript
- Git & GitHub

### Setup

Clone the repository:

git clone https://github.com/datawithshreekant/task-orbit-app.git
cd task-orbit-app

Create and activate a virtual environment:

python3 -m venv .venv
source .venv/bin/activate

Install dependencies:

pip install -r requirements.txt

Configure your PostgreSQL credentials in a local .env file using .env.example as a reference.

Start the application:

python -m flask --app app run --debug

Open http://127.0.0.1:5000 in your browser.

### DevOps Roadmap
Jenkins CI/CD - Docker - SonarQube -Trivy - Kubernetes - Helm - Argo CD - Prometheus - Grafana

### Project Status
Full-stack application completed. DevOps implementation in progress.

**GitHub:** https://github.com/datawithshreekant/task-orbit-app
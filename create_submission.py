
import os
import shutil
import zipfile
from docx import Document
from docx.shared import Inches, Pt

BASE = "/root/docker-fullstack-assignment"
OUTPUT = BASE + "/Docker_Madan_Submission"
ZIP_PATH = BASE + "/Docker_Madan_Submission.zip"

if os.path.exists(OUTPUT):
    shutil.rmtree(OUTPUT)

SOURCE = OUTPUT + "/Source_Code"
SHOTS = OUTPUT + "/Screenshots"
DOCS = OUTPUT + "/Documentation"

os.makedirs(SOURCE)
os.makedirs(SHOTS)
os.makedirs(DOCS)

# Copy source code
for folder in ["frontend", "backend"]:
    shutil.copytree(
        BASE + "/" + folder,
        SOURCE + "/" + folder,
        ignore=shutil.ignore_patterns(
            "node_modules", "__pycache__", "*.pyc"
        )
    )

for name in ["docker-compose.yml", ".gitignore"]:
    path = BASE + "/" + name
    if os.path.isfile(path):
        shutil.copy2(path, SOURCE)

# Copy all seven screenshots
for name in os.listdir(BASE + "/Screenshots"):
    path = BASE + "/Screenshots/" + name
    if os.path.isfile(path):
        shutil.copy2(path, SHOTS)

# Create README
readme = """# Docker Full Stack Application

## Technologies
- Frontend: Node.js and Express
- Backend: Python and Flask
- Containerization: Docker
- Orchestration: Docker Compose
- Cloud: AWS EC2 Amazon Linux 2023

## Application URLs
- Frontend: http://13.235.82.73:3000
- Backend: http://13.235.82.73:5000

## Start Application
docker compose up -d --build

## Check Containers
docker ps

## View Logs
docker compose logs

## Stop Application
docker compose down

## Docker Hub
Frontend: https://hub.docker.com/r/madanmohan629/my-frontend
Backend: https://hub.docker.com/r/madanmohan629/my-backend

## GitHub
https://github.com/madanmohan258/Docker_Madan

## Submission
Includes source code, screenshots and project report.
"""

with open(OUTPUT + "/README.md", "w") as f:
    f.write(readme)

# Create Word report
doc = Document()
doc.add_heading("Docker Full Stack Application", 0)
doc.add_paragraph("Project Assignment Report")

sections = [
    ("1. Project Overview",
     "A full-stack application deployed on AWS EC2 using Docker."),
    ("2. Technology Stack",
     "Node.js, Express, Python, Flask, Docker and Docker Compose."),
    ("3. Architecture",
     "Frontend runs on port 3000. Backend runs on port 5000. "
     "Both services run in separate Docker containers."),
    ("4. Deployment",
     "Docker was installed on Amazon Linux 2023 EC2. "
     "Docker Compose was used to build and run both services."),
    ("5. Testing",
     "The frontend and backend endpoints were tested successfully."),
    ("6. Docker Hub",
     "madanmohan629/my-frontend:v1\n"
     "madanmohan629/my-backend:v1"),
    ("7. GitHub",
     "https://github.com/madanmohan258/Docker_Madan"),
    ("8. Screenshots",
     "Seven project screenshots are included in the submission."),
    ("9. Conclusion",
     "The full-stack application was containerized and deployed "
     "successfully using Docker Compose on AWS EC2.")
]

for heading, content in sections:
    doc.add_heading(heading, level=1)
    doc.add_paragraph(content)

report = DOCS + "/Docker_Assignment_Report.docx"
doc.save(report)

# Create ZIP
if os.path.exists(ZIP_PATH):
    os.remove(ZIP_PATH)

with zipfile.ZipFile(ZIP_PATH, "w", zipfile.ZIP_DEFLATED) as archive:
    for root, dirs, files in os.walk(OUTPUT):
        for name in files:
            path = os.path.join(root, name)
            archive.write(path, os.path.relpath(path, BASE))

print("Submission created successfully")
print("Screenshots:", len(os.listdir(SHOTS)))
print("Report:", report)
print("ZIP:", ZIP_PATH)


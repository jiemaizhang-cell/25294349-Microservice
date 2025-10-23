INFS605 Microservices - Programming Assignment 2This project is the submission for Programming Assignment 2 in the INFS605 Microservices course.

This project is a prototype for a "Student Services Dashboard" for a startup company named "Osborne.Al".

It demonstrates a microservices-based application designed, implemented, containerized, and deployed using Docker and Docker Compose

System ArchitectureThe system is composed of multiple, loosely coupled services, each running in its own Docker container 3 and connected via a custom bridge network named microservices-net.

The architecture includes:
A.Three Backend Microservices: 
    1.student-profile (Port 5001): Manages student data (e.g., name, email)
    2/.course-service (Port 5002): Manages course catalogue data (e.g., course code, name). This is based on the "Course Catalogue Service" suggestion
    3.enrollment-service (Port 5003): Manages student enrollments in courses and communicates with the student and course services.
B.Three Dedicated Databases:
    1.student-db (Postgres on 5432): Persistence for the student-profile service.
    2.course-db (Postgres on 5433): Persistence for the course-service.
    3.enrollment-db (Postgres on 5434): Persistence for the enrollment-service.
C.One Frontend:admin-frontend (Port 3000): 
    A React admin UI for interacting with the backend APIs.
D.One Database Management Tool:adminer (Port 9090): 
    A lightweight database management tool for inspecting all three PostgreSQL databases.

Architecture Diagram
As required by the assignment, here is the system's architecture diagram:

Directory Structure

INFS605-ASSIGNMENT2-STARTER-FILES-MAIN/
├── course-init.sql/
│   └── init.sql
├── course-service/
│   ├── app.py
│   ├── Dockerfile
│   ├── init.sql
│   ├── requirements.txt
│   └── wait-for-db.sh
├── enrollment-init.sql/
│   └── init.sql
├── enrollment-service/
│   ├── app.py
│   ├── Dockerfile
│   ├── init.sql
│   ├── requirements.txt
│   └── wait-for-db.sh
├── frontend/
├── postgres/
│   └── init.sql
├── student-profile/
│   ├── app.py
│   ├── Dockerfile
│   ├── init.sql
│   ├── requirements.txt
│   └── wait-for-it.sh
├── .gitignore
├── docker-compose
├── docker-compose.yml
├── screenshots
├── LICENSE
└── README.md

Technologies UsedBackend: 
Python + Flask 
Frontend: React
Database: PostgreSQL 
Containerization: Docker + Docker Compose 
Configuration: YAML 

Getting Started
1. Prerequisites
Docker
Docker Compose 
(Optional) Git 

2.Get the Code
In your terminal, clone this repository:Bashgit clone <YOUR-REPOSITORY-URL>
cd INFS605-ASSIGNMENT2-STARTER-FILES-MAIN

3. Build and Run the System
This fulfills the requirement for setup and usage instructions.
If you are on Docker Desktop (Windows/Mac), ensure it is running.
In the project's root directory (where docker-compose.yml is located), open a terminal and run:Bashdocker compose up -d --build

Note: We are using docker compose, not the legacy docker-compose. If you encounter a ContainerConfig error, see the troubleshooting section below.

The system should now be running. You can access the different services at these URLs:
React Frontend: http://localhost:3000
Student Service API: http://localhost:5001
Course Service API: http://localhost:5002
Enrollment Service API: http://localhost:5003

4. Accessing the Databases (Adminer)
For easy debugging and data inspection, the Adminer service is deployed on port 9090.
Visit: http://localhost:9090
Use the following credentials to log in to any of the databases (the server field must be the service name from docker-compose.yml):

Service,Server (Host),Username,Password,Database Name

Student DB,student-db,student,password,students
Course DB,course-db,courseuser,coursepass,coursesdb
Enrollment DB,enrollment-db,enrolluser,enrollpass,enrollmentdb

API EndpointsThe system exposes a RESTful API with multiple endpoints for each service, fulfilling the requirement for at least 2 endpoints
Student Profile Service (http://localhost:5001)
GET /students – List all students
GET /students/<id> – Get a single student
POST /students – Create a new student (JSON: { "name", "email" })
PUT /students/<id> – Update a student (JSON: { "name"?, "email"? })
DELETE /students/<id> – Delete a student

Course Catalogue Service (http://localhost:5002)
GET /courses – List all courses
POST /courses – Create a new course (JSON: { "code", "name", "description" })
GET /courses/<id> – Get details for a single course
DELETE /courses/<id> – Delete a course

Enrollment Service (http://localhost:5003)
POST /enroll – Enroll a student in a course (JSON: { "student_id", "course_id" })
GET /enrollments/student/<student_id> – List all courses for a specific student
GET /enrollments/course/<course_id> – List all students in a specific course
DELETE /unenroll – Unenroll a student from a course (JSON: { "student_id", "course_id" })

Screenshots
As required by the submission, I chose the screenshots to show.


Troubleshooting
Error: API returns "relation ... does not exist"
Symptom: The system starts, but APIs for course-service (port 5002) or enrollment-service (port 5003) return a 500 Server Error. The container logs (e.g., docker compose logs course-service) show an error: OperationalError: (psycopg2.errors.UndefinedTable) relation "courses" does not exist.

Cause: This error means the required tables (courses, enrollments) were never created in their databases. This happens when the course-db and enrollment-db services in docker-compose.yml are missing the volumes mapping to load their init.sql files on startup.

Fix: You must update your docker-compose.yml file. Add the volumes mapping to the course-db and enrollment-db services, just as the student-db service has.
# Campus Complaint Management System

## Project Overview

Campus Complaint Management System is a web-based application
that allows students to submit complaints related to campus facilities.

Students can register complaints and track their complaint status.

## Problem Statement

In colleges, students face difficulties reporting problems
related to classrooms, laboratories, Wi-Fi and hostel facilities.

Manual complaint management makes tracking and resolving
complaints difficult.

This system provides a simple digital solution.

## Technologies Used

- HTML
- CSS
- JavaScript
- Python
- Flask
- SQLite
- Git and GitHub
- Docker

## Features

1. Submit student complaints.
2. View all complaints.
3. Update complaint status.
4. Delete complaints.
5. Dashboard with complaint statistics.
6. Store complaint details in SQLite database.

## Complaint Categories

- Classroom
- Wi-Fi
- Laboratory
- Hostel
- Other

## Project Structure

Campus-Complaint-System/

    frontend/
        index.html
        style.css
        script.js

    backend/
        __init__.py

    database/
        __init__.py
        database.py
        schema.sql

    tests/
        test_cases.md

    app.py
    requirements.txt
    Dockerfile
    README.md

## How to Run the Project

### Step 1: Install dependencies

    pip install -r requirements.txt

### Step 2: Run the application

    python app.py

### Step 3: Open browser

    http://localhost:5000

## Docker Deployment

### Build Docker Image

    docker build -t campus-complaint-system .

### Run Docker Container

    docker run -d -p 5000:5000 --name campus-app campus-complaint-system

### Access Application

    http://localhost:5000

## Team Members

1. Member 1 - Frontend Development
2. Member 2 - Backend Development
3. Member 3 - Database Development
4. Member 4 - Testing and Documentation
# Skill to Role Finder

**Live demo:** https://skill-to-role-finder.onrender.com

Many freshers apply for jobs without knowing which roles match their skills.
This web app shows their best-fit roles, the skills they are missing,
and builds a simple resume.

## Features
- Live role match while typing skills
- Top 3 roles with skill gaps
- Learning plan for the chosen role
- Simple resume that can be saved as PDF

## Roles covered
MIS Executive, Data Analyst, Web Developer, Python Developer, Technical Support

## How matching works
Each role has core and extra skills. A core skill counts 2 points
and an extra skill counts 1 point. The score is shown as a percentage.

## Built with
Python, Flask, HTML, CSS, JavaScript

## Run locally (Windows)
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    python app.py

Then open http://127.0.0.1:5000

## Planned improvements
- Resume upload
- Job application tracker
- More roles based on real job descriptions

## Author
Neha Kumariotice, consent and a delete option.

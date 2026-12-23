# FresherFit: from idea to deployment

## 1. Define the problem
Freshers apply widely without knowing which roles fit them.
Talk to 10-15 freshers. Ask what they applied for, what replies they got and what confused them.

## 2. Fix the first version's scope
In: profile form, top 3 roles, skill gaps, printable resume.
Later: login, database, resume upload, AI wording, application tracker.

## 3. Research the roles
The skills in roles.json are a starting guess. Read 30-40 fresher job posts per role,
count the skills, and update the file. Use the same spelling users will type, or add it to ALIASES.

## 4. Design
Form -> Flask -> compare skills with roles.json -> results and resume.
Score: core skill = 2 points, extra skill = 1 point.

## 5. Run on your computer
Install Python 3, open this folder in a terminal:

    python -m venv venv
    venv\Scripts\activate        (Mac/Linux: source venv/bin/activate)
    pip install -r requirements.txt
    python app.py

Open http://127.0.0.1:5000

## 6. Test
- Enter only "Excel, SQL": MIS Executive should rank near the top.
- Enter "HTML, CSS, JavaScript, Git": Web Developer should be first.
- Try empty optional fields and a phone screen.
- Print to PDF, then copy the PDF text. It should paste in reading order.

## 7. Push to GitHub
Create an empty repository on github.com, then:

    git init
    git add .
    git commit -m "First version"
    git branch -M main
    git remote add origin YOUR_REPOSITORY_URL
    git push -u origin main

## 8. Deploy on Render
1. Sign in to render.com with GitHub.
2. New > Web Service > choose your repository.
3. Build command: pip install -r requirements.txt
4. Start command: gunicorn app:app
5. Choose the free instance if offered (check its current limits) and deploy.

Every later git push updates the site.

## 9. After launch
Ask 20 freshers to try it. Fix confusion first.
Before storing anyone's details, add a privacy notice, consent and a delete option.

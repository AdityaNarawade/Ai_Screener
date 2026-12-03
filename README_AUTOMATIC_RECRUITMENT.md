# TalentRank – Automatic Resume Intake and Recruitment Workspace

## Features added
- Public careers page: `/careers`
- Public job application page: `/apply/<job_id>`
- Automatic PDF text extraction and job-specific scoring after a candidate submits
- AI recommendation: Shortlisted / Not Shortlisted based on the job's configured minimum match score
- Admin workspace: `/admin`
- Job creation and applicant management
- Admin status decisions: New, Reviewed, Interview, Hired, Rejected
- Recruitment inbox intake through IMAP; optional background worker polls the inbox every 60 seconds even when the admin dashboard is closed
- Email subject routing: include `[JOB:123]` in the email subject when multiple jobs are open. If no job ID is present, the system imports only when exactly one job is open.

## Setup on Windows
1. Extract the ZIP and open the `Ai_resume_Screening` folder in VS Code.
2. Create and activate a virtual environment:
   ```powershell
   py -3.12 -m venv .venv
   .venv\Scripts\activate
   ```
3. Install dependencies:
   ```powershell
   python -m pip install -r requirements.txt
   ```
4. Create a MySQL database named `talentrank_db` (or change `DB_NAME` in `.env`).
5. Copy `.env.example` to `.env` and enter your MySQL details and a long random `FLASK_SECRET_KEY`.
6. Register your own account at `/register` after starting the app.
7. Run the SQL migration in MySQL Workbench: `workflow_schema.sql`. If your `users` table already has a `role` column, skip the `ALTER TABLE users ADD COLUMN role...` line.
8. Promote your account to admin, replacing the email:
   ```sql
   UPDATE users SET role='admin' WHERE email='your-email@example.com';
   ```
9. Sign out and sign in again so the admin role is loaded into your session.
10. Start the app:
   ```powershell
   python app.py
   ```
11. Open `http://127.0.0.1:5000/admin` to create jobs. Candidates use `http://127.0.0.1:5000/careers`.

## Configure email intake
- Enable IMAP access for the recruitment mailbox.
- For Gmail, use an app password (with 2-Step Verification enabled), not your normal account password.
- Set `IMAP_HOST`, `IMAP_PORT`, `IMAP_USER`, `IMAP_PASSWORD`, and `IMAP_FOLDER` in `.env`.
- In emails, attach a text-readable PDF resume. If more than one job is open, put `[JOB:JOB_ID]` in the subject, e.g. `Application [JOB:4]`.
- Set `ENABLE_EMAIL_BACKGROUND_SYNC=1` to enable continuous 60-second polling in the app process (Render config enables this). You can also click **Sync recruitment inbox** from the admin dashboard.

## Render deployment notes
- Use a managed/cloud MySQL database; Render cannot connect to your computer's `localhost` database.
- Set all DB and FLASK environment variables in Render. Set `UPLOAD_FOLDER=/var/data/resumes` and attach a persistent disk mounted at `/var/data`.
- Set the IMAP variables in Render to enable inbox import.
- `Procfile` starts Gunicorn with one worker. Keep one worker if relying on the legacy in-memory CSV export cache.
- The included background thread polls the mailbox while the web process is running when `ENABLE_EMAIL_BACKGROUND_SYNC=1`. Keep a single Render web instance / one Gunicorn worker to avoid duplicate polling. For larger production workloads, move mailbox polling to a dedicated worker service.

## Important
- AI scores are recommendations, not hiring decisions. Admins make final decisions.
- Only PDF resumes are accepted; scanned/image-only PDFs may not contain extractable text and can be rejected as unreadable.
- The original manual `/screen` workflow remains available. It still relies on the legacy tables (`jobs`, `candidates`, `resumes`, `screening_results`, `candidate_skills`) that must already exist if you use that older screen.
- Do not commit `.env`, real candidate resumes, mailbox passwords, or database credentials to GitHub.

# TalentRank role-based portal update

## What's changed
- Login now redirects admins to `/admin`, candidates to `/candidate`, and recruiters to the existing resume-screening workspace.
- Registration now offers Candidate or Recruiter account types. Public registration never offers Admin; an administrator must grant that role directly in MySQL.
- Candidate workspace lists applications associated with the signed-in candidate email and shows current status, AI match score, and available jobs.
- Candidate application form now includes drag-and-drop PDF upload, file-size/type checks, inline validation, completion progress, accessible error feedback, and submit-state feedback.
- Existing admin dashboard, charts, job management, resume screening, and email intake have been retained.

## Existing users
Existing accounts keep their current database role. A user who needs the candidate workspace should have their account role set to `candidate`; an admin remains `admin`.
Example SQL (replace the email):
```sql
USE talentrank_db;
UPDATE users SET role='candidate' WHERE email='candidate@example.com';
```
Admin promotion:
```sql
UPDATE users SET role='admin' WHERE email='admin@example.com';
```
Log out and sign in again after changing a role because the role is stored in the session.

## Run locally
```bash
pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:5000`.

Candidate application records are linked to a candidate account by matching the application email to the signed-in account email. A candidate should apply using the same email address used for registration.

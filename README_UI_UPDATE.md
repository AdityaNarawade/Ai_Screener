# TalentRank dashboard and candidate portal update

This update keeps one shared visual design across the admin workspace and public candidate portal while keeping their actions separate:

- Admin: create job openings, view analytics, search/filter applicants and jobs, download resumes, update candidate status, and manually sync the recruitment inbox.
- Candidate: browse/search/sort open jobs, view role details, submit a PDF resume, and see the AI match result after submission.
- Admin analytics: applications by job, AI recommendation split, average match score by job, and candidate pipeline status.

## Important behavior

1. Publishing a job creates a job opening, not an application. Its applicant count and average score will be zero until candidates submit resumes.
2. Charts are populated from the MySQL `job_postings` and `applications` tables when the admin dashboard loads. Refresh the dashboard to load newly received applications and updated counts.
3. Chart.js is loaded from its public CDN, so the browser needs internet access to render charts.
4. Candidate pages are public and do not require a candidate account. Admin access remains restricted to accounts whose `users.role` is `admin`.
5. The candidate portal and admin dashboard share `static/portal.css`; their navigation and available actions are role-specific.

## Apply the update

Replace the project folder with this updated folder, keep your existing `.env` and database credentials, install packages from `requirements.txt`, and run the existing SQL setup scripts if the workflow tables have not yet been created.

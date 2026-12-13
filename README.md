## Deployment
The application is deployed live at: **https://skilllink-rafanan-jamescarl-g06.onrender.com/**

## Test Accounts
| Role | Username | Password |
| :--- | :--- | :--- |
| Admin | admin | (Your admin password) |
| Student | carld | (Your student password) |

## Deployment Steps (Render + Supabase)
1. Created a Supabase PostgreSQL database and configured connection strings.
2. Set up a Render Web Service using gunicorn as the WSGI server.
3. Added all environment variables (SECRET_KEY, DB credentials) to Render.
4. Used WhiteNoise to serve static files (`collectstatic`).
5. Set `DEBUG=False` and configured `ALLOWED_HOSTS`.
## Design
SkillLink uses the same dark look as QueueLess: a navy background, one sky-blue accent for buttons and links, green for "I can teach this", and the Instrument Sans font.
All styling lives in one file, `accounts/static/accounts/style.css`, so the templates only use short class names.

Pages: landing page, log in, sign up, student dashboard (your counts and the latest posts), admin dashboard (user stats and newest users), Skill Board (filter by teach/learn and search), post/edit/delete a skill, and profile (photo, counts, your posts).

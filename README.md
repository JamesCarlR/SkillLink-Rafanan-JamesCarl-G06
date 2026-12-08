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
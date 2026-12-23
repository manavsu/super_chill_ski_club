# Super Chill Ski Club

A site for uploading and sharing ski and snowboard videos with friends. It is no longer hosted.

- Sign up, log in, and upload videos
- Browse everyone's videos on the explore page, no account needed
- Delete your own uploads

## How it's built

| Part | Built with |
| --- | --- |
| Frontend | SvelteKit, TypeScript, Tailwind CSS |
| Backend | FastAPI, SQLAlchemy |
| Database | Postgres |
| Video storage | MinIO |

Videos never pass through the backend:

```
1. Browser -> Backend   ask to upload a file
2. Backend -> Browser   temporary upload link (2 hours)
3. Browser -> MinIO     send the video to that link
4. Browser -> Backend   upload finished, save it to Postgres
```

Playback works the same way, with temporary download links. Passwords are hashed with bcrypt, and logins use tokens that expire after a day.

## Running it locally

You need:

- Postgres on `localhost:5432` with a database named `ski`
- MinIO on `localhost:9000` with a bucket named `ski-club`

The Docker Compose files are from the original deployment. They use the `minio/minio` image, which may no longer be available on Docker Hub.

Create these files in `backend/secrets/`, each holding one value:

| File | Value |
| --- | --- |
| `postgres_user.secret` | Postgres user |
| `postgres_password.secret` | Postgres password |
| `minio_access_key.secret` | MinIO access key |
| `minio_secret_key.secret` | MinIO secret key |
| `login_secret.secret` | Any long random string, used to sign logins |

Start the backend on port 8000:

```bash
cd backend
pip install -r requirements.txt
python main.py
```

Start the frontend:

```bash
cd frontend
npm install
npm run dev
```

Then create an account at `/sign_up`.

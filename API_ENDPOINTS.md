# AI Recruitment Platform API Endpoints

Base URL: `/api/v1` unless noted otherwise.

Most protected routes require the `access_token` cookie. Login and refresh set both `access_token` and `refresh_token` as HttpOnly cookies. Frontend requests should use credentials so cookies are sent.

## Authentication

### `POST /api/v1/auth/send-otp`
Send an OTP to the supplied email.

Request body:

```json
{
  "name": "Jane Doe",
  "email": "jane@example.com"
}
```

Response:

```json
{
  "message": "OTP sent successfully"
}
```

### `POST /api/v1/auth/verify-otp`
Verify the OTP for an email address.

Request body:

```json
{
  "email": "jane@example.com",
  "otp": "123456"
}
```

Response:

```json
{
  "message": "Email verified"
}
```

### `POST /api/v1/auth/register`
Register a user after OTP verification.

Request body:

```json
{
  "name": "Jane Doe",
  "email": "jane@example.com",
  "phone": "9876543210",
  "dob": "1998-04-12",
  "role": "CANDIDATE",
  "password": "Password123"
}
```

Field rules:

- `name`: 2-100 characters
- `phone`: 10-15 characters
- `password`: 8-128 characters
- `role`: `CANDIDATE` or `HR`

Response:

```json
{
  "id": "b3b2df08-9eb8-4c8c-9b8f-6a5e3c88ef1e",
  "name": "Jane Doe",
  "email": "jane@example.com",
  "phone": "9876543210",
  "dob": "1998-04-12",
  "role": "CANDIDATE"
}
```

### `POST /api/v1/auth/login`
Log in and set auth cookies.

Request body:

```json
{
  "email": "jane@example.com",
  "password": "Password123"
}
```

Response:

```json
{
  "message": "Login successful"
}
```

Cookies set:

- `access_token`
- `refresh_token`

### `POST /api/v1/auth/refresh`
Refresh access and refresh tokens using the `refresh_token` cookie.

Request body: none

Response:

```json
{
  "message": "Tokens refreshed successfully"
}
```

### `GET /api/v1/auth/me`
Return the current authenticated user.

Response:

```json
{
  "id": "b3b2df08-9eb8-4c8c-9b8f-6a5e3c88ef1e",
  "name": "Jane Doe",
  "email": "jane@example.com",
  "phone": "9876543210",
  "dob": "1998-04-12",
  "role": "CANDIDATE"
}
```

### `POST /api/v1/auth/logout`
Log out the current user and clear auth cookies.

Request body: none

Response:

```json
{
  "message": "Logged out successfully"
}
```

### `GET /api/v1/auth/hr-only-data`
HR-only protected sample route.

Response:

```json
{
  "message": "Welcome HR user Jane Doe"
}
```

## Upload

### `POST /api/v1/upload`
Upload a PDF document and process its chunks.

Request type: `multipart/form-data`

Fields:

- `file`: PDF file only
- `document_type`: one of `RESUME`, `INTERVIEW_NOTES`, `JOB_DESCRIPTION`

Example form payload:

```text
file = resume.pdf
document_type = RESUME
```

Response:

```json
{
  "filename": "resume.pdf",
  "document_type": "RESUME",
  "chunks_processed": 18,
  "message": "Document uploaded successfully."
}
```

## Chat

### `POST /chat`
Ask the AI assistant a question about a document type.

Request body:

```json
{
  "question": "Summarize the candidate's strengths.",
  "doc_type": "RESUME"
}
```

Field rules:

- `question`: required, 1-2000 characters
- `doc_type`: required string

Response:

```json
{
  "answer": "The candidate shows strong backend and API development experience.",
  "route_taken": "resume_analysis"
}
```

## Matching

### `GET /api/v1/matching/jobs`
Find matching jobs for the current user.

Request body: none

Response:

```json
{
  "success": true,
  "total_matches": 2,
  "results": [
    {
      "document_id": "1d2f3d6c-9b6f-4c0a-8c2f-7fd4cc0c00a1",
      "user_id": "b3b2df08-9eb8-4c8c-9b8f-6a5e3c88ef1e",
      "file_name": "backend-engineer-jd.pdf",
      "score": 0.91,
      "best_similarity": 0.96,
      "average_similarity": 0.84,
      "resume_coverage": 0.88,
      "matched_chunks": 14
    }
  ]
}
```

### `GET /api/v1/matching/candidates`
Find matching candidates for the current user.

Request body: none

Response:

```json
{
  "success": true,
  "total_matches": 1,
  "results": [
    {
      "document_id": "1d2f3d6c-9b6f-4c0a-8c2f-7fd4cc0c00a1",
      "user_id": "b3b2df08-9eb8-4c8c-9b8f-6a5e3c88ef1e",
      "file_name": "resume.pdf",
      "score": 0.9,
      "best_similarity": 0.95,
      "average_similarity": 0.83,
      "resume_coverage": 0.87,
      "matched_chunks": 13
    }
  ]
}
```

## Evaluation

### `GET /api/v1/evaluation/candidates/{job_document_id}`
Evaluate candidates against a job document.

Path parameter:

- `job_document_id`: UUID

Query parameter:

- `top_k`: integer from 1 to 20, default 5

Response:

```json
{
  "success": true,
  "total_results": 1,
  "results": [
    {
      "document_id": "1d2f3d6c-9b6f-4c0a-8c2f-7fd4cc0c00a1",
      "file_name": "resume.pdf",
      "semantic_match_score": 0.91,
      "evaluation": {
        "overall_fit": "Strong Match",
        "match_score": 92,
        "recommendation": "Proceed to interview",
        "confidence": 88,
        "matching_skills": ["Python", "FastAPI"],
        "missing_skills": ["Docker"],
        "strengths": ["Strong backend experience"],
        "improvement_areas": ["Containerization"],
        "interview_focus_topics": ["API design", "system design"],
        "resume_improvement_suggestions": ["Add deployment experience"],
        "summary": "The candidate is a strong fit for the role."
      }
    }
  ]
}
```

Important note:

- The backend currently defines the same route twice in `evaluation.py`. The first handler is the one that effectively runs, and it does not use `top_k` in the service call.

## Resume Suggestions

### `GET /api/v1/resume/suggestions/{job_document_id}`
Generate resume improvement suggestions for the current user against a job document.

Path parameter:

- `job_document_id`: UUID

Response:

```json
{
  "overall_feedback": "The resume is strong but could better highlight deployment experience.",
  "improvements": [
    {
      "title": "Add Docker experience",
      "description": "Mention your work with containerization and deployments.",
      "priority": "High"
    }
  ]
}
```

## Interview Questions

### `GET /api/v1/interview/questions/{job_document_id}`
Generate interview questions for the current user against a job document.

Path parameter:

- `job_document_id`: UUID

Response:

```json
{
  "interview_summary": "Focus on backend APIs, data modeling, and deployment.",
  "sections": [
    {
      "title": "Backend Fundamentals",
      "questions": [
        {
          "question": "How do you design a REST API?",
          "reason": "Checks API design knowledge.",
          "difficulty": "Medium"
        }
      ]
    }
  ]
}
```

## Skill Gap

### `GET /api/v1/skill-gap/{job_document_id}`
Generate a skill gap analysis for the current user against a job document.

Path parameter:

- `job_document_id`: UUID

Response:

```json
{
  "overall_gap": "Moderate gap in cloud and container skills.",
  "matched_skills": ["Python", "FastAPI"],
  "missing_skills": ["Docker", "Kubernetes"],
  "learning_priorities": [
    {
      "skill": "Docker",
      "priority": "High",
      "reason": "Needed for deployment workflows."
    }
  ],
  "summary": "The candidate matches core backend skills but needs more deployment experience."
}
```

## Learning Roadmap

### `GET /api/v1/learning-roadmap/{job_document_id}`
Generate a learning roadmap for the current user against a job document.

Path parameter:

- `job_document_id`: UUID

Response:

```json
{
  "overview": "A 6-week plan to close backend and deployment gaps.",
  "total_duration": "6 Weeks",
  "roadmap": [
    {
      "title": "Week 1: Docker basics",
      "duration": "1 Week",
      "topics": ["Images", "Containers", "Dockerfile"],
      "outcome": "Able to containerize a simple app"
    }
  ],
  "final_goal": "Be ready for a backend engineer role with deployment experience."
}
```

## Frontend Notes

- Use `credentials: 'include'` for requests that depend on cookies.
- Treat `GET /api/v1/auth/me` as the source of truth for session state.
- `POST /api/v1/upload` expects `multipart/form-data`, not JSON.
- `POST /chat` is the only non-`/api/v1` endpoint in the current backend.

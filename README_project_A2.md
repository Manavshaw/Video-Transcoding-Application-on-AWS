# Cloud Video Transcoder API

This project was developed for a cloud computing assignment in Australia. The task was to build a containerised video transcoding application and deploy it with AWS services instead of relying on local storage and local user management.

The application is built with FastAPI and runs in Docker. It exposes a REST API where users can register, sign in, upload videos, request transcoding, and download processed files. The project also includes role-based access control, so administrators and normal users do not have the same permissions.

The main goal in this version of the project was to move the application into a cloud-based setup and connect it to managed AWS services for storage, authentication, and configuration.

## Project task

The assignment focused on building a working cloud application that used managed AWS services in a practical way. The application had to support persistent storage, authentication, secure configuration, and a stateless backend design.

In this project, I extended the video transcoder so that:

- video files were stored in Amazon S3
- video metadata was stored in DynamoDB
- authentication was handled with Amazon Cognito
- configuration values were read from Parameter Store
- sensitive values could be handled through Secrets Manager
- the backend remained stateless and suitable for container deployment

## What I implemented

I built a FastAPI REST API with endpoints for authentication, upload, download, transcoding, and administration.

Users can:

- register and log in
- receive a token for authenticated requests
- upload video files
- trigger transcoding
- download transcoded files
- access their own video records

Administrators can:

- view stored video information
- manage videos across users
- use protected admin-only routes

I also connected the application to AWS services so that the important data was stored outside the container.

## AWS services used

### Amazon S3
S3 is used to store uploaded videos and transcoded output files. This makes sense because the application works with large media files, and object storage is a better fit than a relational database or local disk.

### Amazon DynamoDB
DynamoDB is used to store metadata for each video, such as IDs, storage keys, and transcoding status. This gave the project a simple and scalable way to track files without storing the actual video content in a database.

### Amazon Cognito
Cognito is used for authentication and token-based access control. The API accepts bearer tokens so users can make authenticated requests after signing in.

### AWS Systems Manager Parameter Store
Parameter Store is used to keep configuration values outside the source code. This made the application easier to configure across environments.

### AWS Secrets Manager
Secrets Manager was included to support secure handling of sensitive values.

### Route 53
Route 53 was used for domain and DNS setup.

## Application structure

The project contains the following main files and modules:

```text
video-transcoder-api-A2/
├── app.py
├── cache.py
├── db.py
├── Dockerfile
├── processing.py
├── requirements.txt
├── roles.py
├── security.py
├── utils.py
└── routes/
    ├── admin.py
    ├── auth.py
    ├── download.py
    ├── transcode.py
    ├── upload.py
    └── video_routes.py
```

## Main components

- `app.py` starts the FastAPI application and registers routes.
- `db.py` handles database-related logic.
- `processing.py` contains the video processing and transcoding logic.
- `security.py` handles authentication and token validation.
- `utils.py` contains shared helper functions.
- `roles.py` supports access control.
- `routes/auth.py` contains login and authentication routes.
- `routes/upload.py` handles file uploads.
- `routes/download.py` handles file downloads.
- `routes/transcode.py` handles transcoding requests.
- `routes/admin.py` contains admin-only operations.
- `routes/video_routes.py` groups video-related endpoints.

## Design choices

A central part of the assignment was to keep the application stateless. The container should not depend on local state to keep working.

For that reason:

- video files are stored in S3
- metadata is stored in DynamoDB
- authentication is managed by Cognito
- configuration is read from AWS services instead of being hardcoded

Temporary files can still exist during processing, but they are not treated as persistent application state.

## Security and access control

The API uses token-based authentication. After login, the client includes a bearer token in the request headers. The project also separates normal users and administrators through group and role checks.

This means:

- users can manage their own files
- admins have broader access
- protected routes require a valid token

## Technical focus

This project gave me practical experience with:

- FastAPI and REST API design
- Docker-based deployment
- token-based authentication
- S3 object storage
- DynamoDB for metadata
- Cognito for identity management
- cloud-native backend design

## Repository description

FastAPI video transcoder deployed with AWS services. Uses S3 for file storage, DynamoDB for metadata, Cognito for authentication, and Docker for containerised deployment.

## Notes

This repository represents the second stage of the overall coursework. It focuses on cloud services and managed infrastructure around a working video transcoding API.

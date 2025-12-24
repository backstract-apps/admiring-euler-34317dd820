

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-f9a998dd8a3c43868f9cc2e802d8e21f-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY1OTM0ODUsInAiOnsicm9hIjp7Im5zIjpbIjJjMTkwOWU5LWFkMGMtNDJiZi04YWU0LTliN2ZhMGI1OWY0YiJdfSwicnciOnsibnMiOlsiMmMxOTA5ZTktYWQwYy00MmJmLThhZTQtOWI3ZmEwYjU5ZjRiIl19fSwicmlkIjoiZGUxMjRjNDUtYjA5Ny00MWI3LTlkNWEtMjdiYjYwOWI3MmM5In0.93xjwWL6c5QDOOdWOxL3HFLMkbPNmSdBoTYm8p16q_TGst83N9zBNBNY6AmoMJUemhfTs46dqtZE6Jm7jeGQDQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()


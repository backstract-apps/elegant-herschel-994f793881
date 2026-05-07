

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-c896d70139e249d3b7d62e7d422cc7b6-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzgxMzUzMzQsInAiOnsicm9hIjp7Im5zIjpbIjAxOWUwMTFmLWY2MDEtNzVlNS05YjFkLTkyMTNmNGY4ODc5NyJdfSwicnciOnsibnMiOlsiMDE5ZTAxMWYtZjYwMS03NWU1LTliMWQtOTIxM2Y0Zjg4Nzk3Il19fSwicmlkIjoiNmRjMjc1YjctNGUwMy00NGI4LWEwZTUtOTZmNmJlZmQyNjFjIn0.qpxBPdXzuqlhTLd4iE_9WG_mPF9gFki9jx0Oof4SiSad7rcj8yvi9bynddUTG-IDw1mXJYqcAgQHNnEonqX6BQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()


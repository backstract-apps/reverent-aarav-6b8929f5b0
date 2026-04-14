

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-a96c6a881e6c490d8d5bc4cb7186c05c-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzYxNDE0MTcsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ4YTQ3LTE4MDEtN2VlNy1hMzc0LTIxNjEwMDdmNGUwNiJdfSwicnciOnsibnMiOlsiMDE5ZDhhNDctMTgwMS03ZWU3LWEzNzQtMjE2MTAwN2Y0ZTA2Il19fSwicmlkIjoiYmZhMGY2MjAtZGQ3OC00OWY4LTgxNjUtOTExNjAyNWM3ZDQ1In0.ILKjbMb6LjstwhM0x40WSW8amkpXXkPhRgEs1BtpaGuBaYbIPgEHieO02T89LHUcLLoR4V4CFh4ij7IzTU5xAw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()




from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-44b9cb67a7594745a008592a5da1cf52-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjcwODI5OTksInAiOnsicm9hIjp7Im5zIjpbIjlhZjRhMGYxLWZhMjUtNDAxYy1iODBmLTY2NzEzNjE0YmYyYyJdfSwicnciOnsibnMiOlsiOWFmNGEwZjEtZmEyNS00MDFjLWI4MGYtNjY3MTM2MTRiZjJjIl19fSwicmlkIjoiZDQyNGFkMDQtM2Q4Mi00NTRhLWEzYWUtMzBlYjBhZjc1NmQ1In0.Ng79sntg73t1TcGGj5PAi2zb2eULYx4WjJswrGbzAw3BFuGT4vcyPII1PKVwHqwSCGiKoVb5Zdnlbqemh5UlBg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()


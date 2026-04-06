

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-571f0a21e02a48d29f68998f10c4b909-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzU0NzQzNTgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ2Mjg0LWExMDEtN2M0OC04YTA2LWJlOTUyNTEzYTE0NyJdfSwicnciOnsibnMiOlsiMDE5ZDYyODQtYTEwMS03YzQ4LThhMDYtYmU5NTI1MTNhMTQ3Il19fSwicmlkIjoiNTAyMTIwNTctMjU0YS00MTIzLWEyNDctY2I0OTFkMDMyODI1In0.hkeiXAL2vvVa8KsBEF3XdnbMmmuiU7clIe6S2W_YEAMhiqJ_Z01zuc19ebASYJ9pi3IwdsbjbatmORN8jxAkAw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()


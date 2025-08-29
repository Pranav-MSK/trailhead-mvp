from fastapi import FastAPI, Depends
from fastapi.responses import FileResponse
from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from pydantic import BaseModel
from typing import List
import os


# -------- Database setup --------
DATABASE_URL = "sqlite:///./trailhead.db"  # file-based SQLite DB
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

class ResourceDB(Base):
    __tablename__ = "resources"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    url = Column(String)
    description = Column(String, nullable=True)
    type = Column(String, nullable=True)   # e.g., video/pdf/link
    skill = Column(String, nullable=True)  # category/folder

class ProgressDB(Base):
    __tablename__ = "progress"
    id = Column(Integer, primary_key=True, index=True)
    learner = Column(String)  # simple username for now
    resource_id = Column(Integer)
    status = Column(String, default="incomplete")  # complete / incomplete


Base.metadata.create_all(bind=engine)

# -------- FastAPI app --------
app = FastAPI()

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# -------- Pydantic models --------
class Resource(BaseModel):
    title: str
    url: str
    description: str | None = None
    type: str | None = None
    skill: str | None = None

    class Config:
        orm_mode = True   # <-- lets Pydantic read SQLAlchemy objects


class Progress(BaseModel):
    learner: str
    resource_id: int
    status: str = "incomplete"

    class Config:
        orm_mode = True



# -------- Routes --------
@app.get("/")
def home():
    return FileResponse(os.path.join("frontend", "index.html"))

# ----- Resources -----
@app.get("/resources", response_model=List[Resource])
def get_resources(db: Session = Depends(get_db)):
    return db.query(ResourceDB).all()

@app.post("/resources", response_model=Resource)
def add_resource(resource: Resource, db: Session = Depends(get_db)):
    db_resource = ResourceDB(
        title=resource.title,
        url=resource.url,
        description=resource.description,
        type=resource.type,
        skill=resource.skill
    )
    db.add(db_resource)
    db.commit()
    db.refresh(db_resource)
    return {"message": "Resource added!", "resource": db_resource}

# ----- Progress -----
@app.post("/progress", response_model=Progress)
def update_progress(progress: Progress, db: Session = Depends(get_db)):
    db_progress = ProgressDB(
        learner=progress.learner,
        resource_id=progress.resource_id,
        status=progress.status
    )
    db.add(db_progress)
    db.commit()
    db.refresh(db_progress)
    return {"message": "Progress updated!", "progress": db_progress}

@app.get("/progress/{learner}", response_model=List[Progress])
def get_progress(learner: str, db: Session = Depends(get_db)):
    return db.query(ProgressDB).filter(ProgressDB.learner == learner).all()

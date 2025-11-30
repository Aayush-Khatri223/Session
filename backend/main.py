from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import sessionmaker, relationship, declarative_base
from datetime import datetime

DATABASE_URL = "sqlite:///./election.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class PoliticianDB(Base):
    __tablename__ = "politicians"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    number_of_votes = Column(Integer, default=0)
    party = Column(String, nullable=False)
    area = Column(Integer, ForeignKey("constituencies.id"))

class RankingsDB(Base):
    __tablename__ = "rankings"
    id = Column(Integer, primary_key=True, index=True)
    first_politician = Column(Integer, ForeignKey("politicians.id"))
    second_politician = Column(Integer, ForeignKey("politicians.id"))
    third_politician = Column(Integer, ForeignKey("politicians.id"))
    constituency_id = Column(Integer, ForeignKey("constituencies.id"))

class ConstituencyDB(Base):
    __tablename__ = "constituencies"
    id = Column(Integer, primary_key=True, index=True)
    area_name = Column(String, nullable=False)
    rankings = relationship("RankingsDB", backref="constituency")
    politicians = relationship("PoliticianDB", backref="constituency")

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic Models
class Politician(BaseModel):
    id: Optional[int]
    name: str
    number_of_votes: int
    party: str
    area: Optional[int]
    class Config:
        orm_mode = True

class Rankings(BaseModel):
    id: Optional[int]
    first_politician: int
    second_politician: int
    third_politician: int
    constituency_id: int
    class Config:
        orm_mode = True

class Constituency(BaseModel):
    id: Optional[int]
    area_name: str
    class Config:
        orm_mode = True

# CRUD Endpoints for Politician
@app.post("/politicians", response_model=Politician)
def create_politician(politician: Politician):
    db = SessionLocal()
    db_politician = PoliticianDB(**politician.dict(exclude_unset=True))
    db.add(db_politician)
    db.commit()
    db.refresh(db_politician)
    db.close()
    return db_politician

@app.get("/politicians", response_model=List[Politician])
def get_politicians():
    db = SessionLocal()
    politicians = db.query(PoliticianDB).all()
    db.close()
    return politicians

@app.patch("/politicians/{politician_id}", response_model=Politician)
def update_politician(politician_id: int, politician: Politician):
    db = SessionLocal()
    db_politician = db.query(PoliticianDB).filter(PoliticianDB.id == politician_id).first()
    if not db_politician:
        db.close()
        raise HTTPException(status_code=404, detail="Politician not found")
    for key, value in politician.dict(exclude_unset=True).items():
        setattr(db_politician, key, value)
    db.commit()
    db.refresh(db_politician)
    db.close()
    return db_politician

# CRUD Endpoints for Rankings
@app.post("/rankings", response_model=Rankings)
def create_ranking(ranking: Rankings):
    db = SessionLocal()
    db_ranking = RankingsDB(**ranking.dict(exclude_unset=True))
    db.add(db_ranking)
    db.commit()
    db.refresh(db_ranking)
    db.close()
    return db_ranking

@app.get("/rankings", response_model=List[Rankings])
def get_rankings():
    db = SessionLocal()
    rankings = db.query(RankingsDB).all()
    db.close()
    return rankings

@app.patch("/rankings/{ranking_id}", response_model=Rankings)
def update_ranking(ranking_id: int, ranking: Rankings):
    db = SessionLocal()
    db_ranking = db.query(RankingsDB).filter(RankingsDB.id == ranking_id).first()
    if not db_ranking:
        db.close()
        raise HTTPException(status_code=404, detail="Ranking not found")
    for key, value in ranking.dict(exclude_unset=True).items():
        setattr(db_ranking, key, value)
    db.commit()
    db.refresh(db_ranking)
    db.close()
    return db_ranking

# CRUD Endpoints for Constituency
@app.post("/constituencies", response_model=Constituency)
def create_constituency(constituency: Constituency):
    db = SessionLocal()
    db_constituency = ConstituencyDB(**constituency.dict(exclude_unset=True))
    db.add(db_constituency)
    db.commit()
    db.refresh(db_constituency)
    db.close()
    return db_constituency

@app.get("/constituencies", response_model=List[Constituency])
def get_constituencies():
    db = SessionLocal()
    constituencies = db.query(ConstituencyDB).all()
    db.close()
    return constituencies

@app.patch("/constituencies/{constituency_id}", response_model=Constituency)
def update_constituency(constituency_id: int, constituency: Constituency):
    db = SessionLocal()
    db_constituency = db.query(ConstituencyDB).filter(ConstituencyDB.id == constituency_id).first()
    if not db_constituency:
        db.close()
        raise HTTPException(status_code=404, detail="Constituency not found")
    for key, value in constituency.dict(exclude_unset=True).items():
        setattr(db_constituency, key, value)
    db.commit()
    db.refresh(db_constituency)
    db.close()
    return db_constituency

# Custom /rankings endpoint
@app.get("/rankings/all")
def get_all_rankings():
    db = SessionLocal()
    result = []
    constituencies = db.query(ConstituencyDB).all()
    for constituency in constituencies:
        for ranking in constituency.rankings:
            candidates = []
            for pid in [ranking.first_politician, ranking.second_politician, ranking.third_politician]:
                politician = db.query(PoliticianDB).filter(PoliticianDB.id == pid).first()
                if politician:
                    candidates.append({
                        "id": politician.id,
                        "name": politician.name,
                        "party": politician.party,
                        "vote": politician.number_of_votes,
                        "area": politician.area
                    })
            result.append({
                "id": ranking.id,
                "election_area": constituency.area_name,
                "candidates": candidates
            })
    db.close()
    return {
        "id": 1,
        "updated_time": datetime.now().strftime("%H:%M:%S"),
        "data": result
    }

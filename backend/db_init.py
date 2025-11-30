from sqlalchemy import create_engine
engine = create_engine("sqlite:///./election.db", connect_args={"check_same_thread": False})

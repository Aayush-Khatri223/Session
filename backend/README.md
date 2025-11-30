# Election Tracker Backend

This FastAPI project provides backend APIs for an election tracker app using SQLite. It supports management and ranking of politicians in various constituencies.

## Tech Stack
- FastAPI
- SQLite

## Data Models
- Constituency (area_name, rankings)
- Rankings (first_politician, second_politician, third_politician)
- Politician (name, number_of_votes, party)

## API Endpoints
- GET, POST, PATCH for Constituency, Rankings, Politician
- /rankings endpoint: Returns rankings of all constituencies in the required format

## Setup
1. Install dependencies: `pip install fastapi uvicorn sqlalchemy`
2. Run the server: `uvicorn main:app --reload`

## Usage
- Access API docs at `/docs` after starting the server.
- Use endpoints to manage constituencies, politicians, and rankings.

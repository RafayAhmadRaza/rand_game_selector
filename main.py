import pandas as pd
from fastapi import FastAPI

path = 'games.csv'
app = FastAPI()

@app.get("/")
def root():
    return {"Message":"Game Selector API is running!"}

@app.get("/list_all_games")
def get_all_games():
    df = pd.read_csv(path)
    
    return df.to_json()

@app.get("/list_all_unplayed_games")
def get_unplayed_games():
    df = pd.read_csv(path)

    unplayed = df[df['status'] == 'Unplayed']

    return unplayed.to_json()

@app.get('/list_all_played_games')
def get_played_games():
    df = pd.read_csv(path)

    played = df[df["status"].str.casefold().isin(["finished", "playing"])]
    if not played.empty:
        return played.to_json()
    else:
        return {'empty'}


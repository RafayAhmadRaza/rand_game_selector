from insertor import create_csv,insert_csv, Game
from selector import rand_selection
from updater import update_status
import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles

from fastapi.middleware.cors import CORSMiddleware


path = 'games.csv'
app = FastAPI()
app.mount("/",StaticFiles(directory='ui',html=True),name="ui")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/root")
def root():
    return {"Message":"Game Selector API is running!"}

@app.get("/list_all_games")
def get_all_games():
    
    df = create_csv(path)
    
    return df.to_dict(orient="records")

@app.get("/list_all_unplayed_games")
def get_unplayed_games():
    df = create_csv(path)

    unplayed = df[df['status'] == 'Unplayed']

    return unplayed.to_dict(orient="records")

@app.get('/list_all_played_games')
def get_played_games():
    df = create_csv(path)

    played = df[df["status"].str.casefold().isin(["finished", "playing"])]
    if not played.empty:
        return played.to_dict(orient="records")
    else:
        return {'Messge':'empty'}


@app.get("/finished_games")
def get_fin_game():
    df=create_csv(path)
    available_games = df[
        df["status"].str.casefold().isin(["finished"])
    ]



    return available_games.to_dict(orient='records')
@app.get("/select_game")
def select_rand_game():
    df = create_csv(path)
    name,plat,genre = rand_selection(df)
    return {"name":name,"platform":plat,'genre':genre} 



@app.post("/add_game")
def add_game(game:Game):
    df = create_csv(path)
    df = insert_csv(path,df,game)
    return df.to_dict(orient="records")




@app.post("/update_status")
def update(name:str,status:str):
    df = create_csv(path)

    df = update_status(path,name,df,status=status)
    return df.to_dict(orient="records")


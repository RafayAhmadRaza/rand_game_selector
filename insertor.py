from fastapi import HTTPException
import pandas as pd
from typing_extensions import TypedDict
import os

class Game(TypedDict):
    name:str
    platform:str
    status: str
    genre:str

def create_csv(path:str)->pd.DataFrame:
    if os.path.exists(path):
        return pd.read_csv(path)
    else:
        df = pd.DataFrame(columns=["name","platform","status","genre"])
        df.to_csv(path,index=False)
        return df

def insert_csv(path:str,df:pd.DataFrame,game:Game)->pd.DataFrame:
    new = pd.DataFrame([game])
    if game["name"].casefold() in df["name"].str.casefold().values:
        raise HTTPException(
        status_code=409,
        detail="Game already in CSV"
    )

    else:
        df = pd.concat([df,new],ignore_index=True)
        df.to_csv(path,index=False)
        return df

def main():
    path = "games.csv"
    df = create_csv(path)
    while True:
        name = input("Enter Game Name: ")

        if not name.strip():
            break

        platform=input("Enter Platform name: ")
        genre = input("Enter Genre name: ")
        status="Unplayed"    
        game:Game = {
        "name":name,"platform":platform,"genre":genre,"status":status}
        df = insert_csv(path,df,game)

        print(df)
        print("Game Added")

        if input("Add another game? (y/n): ").lower()!="y":
            break
    print("Thank you for using this!")

if __name__=="__main__":
    main()
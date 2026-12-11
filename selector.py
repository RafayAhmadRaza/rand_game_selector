from updater import update_status
import pandas as pd
import random
import os


path = "games.csv"

def rand_selection(df):
    if df.empty:
        return 404
    available_games = df[
        ~df["status"].str.casefold().isin(["finished", "playing"])
    ]
    if available_games.empty:
        return "No eligible games found!"
        

    selection = random.randint(0,len(available_games)-1)
    

    df = update_status(path,available_games.iloc[selection]['name'],df,"Playing")

    return available_games.iloc[selection]['name']

def main():
    try:
        df = pd.read_csv(path)
        print(df)
        rand_selection(df)
    except FileNotFoundError:
        raise FileNotFoundError(f"{path} does not exist, Please run insertor.py")
        return



if __name__ == "__main__":
    main()
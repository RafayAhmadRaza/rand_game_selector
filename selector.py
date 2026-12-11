from updater import update_status
import pandas as pd
import random
import os


path = "games.csv"

def rand_selection(df):
    
    available_games = df[
        ~df["status"].str.casefold().isin(["finished", "playing"])
    ]
    if available_games.empty:
        print("No eligible games found!")
        return

    selection = random.randint(0,len(available_games)-1)
    
    print(f"Your game is: {available_games.iloc[selection]['name']}")

    df = update_status(path,available_games.iloc[selection]['name'],df,"Playing")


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
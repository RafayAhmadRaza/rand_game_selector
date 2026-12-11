import pandas as pd
import random
import os


path = "games.csv"

def rand_selection(df):
    selection = random.randint(0,len(df)-1)
    print(f"Your game is: {df.iloc[selection]['name']}")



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
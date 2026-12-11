
from fastapi import HTTPException
import pandas as pd

def update_status(path: str, name: str, df: pd.DataFrame, status: str ="Finished",):
    matches = df["name"].str.casefold() == name.casefold()
    if not matches.any():
        raise HTTPException(
            status_code=404,
            detail="Game does not exist"
        )
    if status.upper() == "PLAYING" or status.upper() == "UNPLAYED" or status.upper() == "FINISHED":


        df.loc[matches, "status"] = status.capitalize()
        df.to_csv(path, index=False)

        return df
    else:
        raise HTTPException(
            status_code = 400,
            detail="Invalid game status"
        )

def main():
    path = "games.csv"
    df = pd.read_csv(path)

    name = input("Enter game name: ")
    df = update_status(path, name, df)

    print(df)


if __name__ == "__main__":
    main()

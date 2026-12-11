
import pandas as pd


def update_status(path: str, name: str, df: pd.DataFrame) -> pd.DataFrame:
    matches = df["name"].str.casefold() == name.casefold()

    if not matches.any():
        print("Game not found.")
        return df

    new_status = input("Enter new status: ")
    df.loc[matches, "status"] = new_status

    df.to_csv(path, index=False)
    return df


def main():
    path = "games.csv"
    df = pd.read_csv(path)

    name = input("Enter game name: ")
    df = update_status(path, name, df)

    print(df)


if __name__ == "__main__":
    main()

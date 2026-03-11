import pandas as pd

def main():
    df = pd.read_csv("data/sample.csv")

    print("Shape:")
    print(df.shape)

    print("\nHead:")
    print(df.head())

    print("\nDescribe:")
    print(df.describe())

if __name__ == "__main__":
    main()
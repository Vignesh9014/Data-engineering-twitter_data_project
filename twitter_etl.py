import pandas as pd
import kagglehub
import os

def run_twitter_etl():

    path = kagglehub.dataset_download("mmmarchetti/tweets-dataset")

    csv_file = os.path.join(path, "tweets.csv")

    df = pd.read_csv(csv_file)

    refined_df = df[[
        "author",
        "content",
        "number_of_likes",
        "number_of_shares",
        "date_time"
    ]]

    refined_df.columns = [
        "user",
        "text",
        "favorite_count",
        "retweet_count",
        "created_at"
    ]

    refined_df.to_csv("refined_tweets.csv", index=False)

    print("CSV file created successfully")
    print("Total Records:", len(refined_df))

if __name__ == "__main__":
    run_twitter_etl()
import pandas as pd

# Load dataset
csv_file = "SSGMC_Hackathon/static/college_new.csv"  # Replace with actual dataset file
df = pd.read_csv(csv_file)

# Function to get matching colleges based on max field of marks and score type
def get_matching_colleges(percentile, score_type):
    filtered_df = df[(df['score_type'] == score_type) & (df['max'] >= percentile)]
    return filtered_df[['college_name', 'branch']].drop_duplicates()

# Main execution
if __name__ == "__main__":
    percentile = float(input("Enter your percentile: "))
    score_type = input("Enter score type (MHT-CET or JEE(Mains)): ")

    matching_colleges = get_matching_colleges(percentile, score_type)
    print("\nMatching Colleges and Branches:")
    print(matching_colleges.to_string(index=False))
import pandas as pd

# Load dataset
csv_file = "SSGMC_Hackathon/static/comp_college.csv"  # Replace with actual dataset file
df = pd.read_csv(csv_file)

# Function to compare two selected colleges
def compare_colleges(college1, college2):
    comparison_data = df[df['College Name'].isin([college1, college2])]

    if comparison_data.empty:
        print("\nError: One or both selected colleges were not found in the dataset.")
        return None, None

    comparison_table = comparison_data[['College Name', 'Rating', 'Facilities', 'Average Fees', 'Campus Size', 'Total Faculty', 'College Type']]

    # Determine the better college (based on rating)
    better_college = comparison_table.sort_values(by='Rating', ascending=False).iloc[0]['College Name']

    return comparison_table, better_college

# Main execution
if __name__ == "__main__":
    college1 = input("Enter the name of the first college for comparison: ")
    college2 = input("Enter the name of the second college for comparison: ")

    comparison_table, better_college = compare_colleges(college1, college2)

    if comparison_table is not None:
        print("\nComparison Table:")
        print(comparison_table.to_string(index=False))
        print(f"\nRecommended College: {better_college}")

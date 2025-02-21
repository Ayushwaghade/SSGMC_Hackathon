import pandas as pd

# Load the dataset
def load_csv():
    df = pd.read_csv("jobs_new.csv")  # Ensure "dataset.csv" is in the working directory
    df = df[['city', 'category', 'job_title', 'job_description', 'company_name']].dropna()

    # Convert to lowercase and strip spaces
    df['city'] = df['city'].str.lower().str.strip()
    df['category'] = df['category'].str.lower().str.strip()

    return df

# Count job opportunities and get job details
def get_jobs(city, category1, category2, df):
    # Convert user input to lowercase and strip spaces
    city = city.lower().strip()
    category1 = category1.lower().strip()
    category2 = category2.lower().strip()

    # Partial string matching
    filtered_df = df[((df['city'].str.contains(city, case=False, na=False)) &
                      ((df['category'].str.contains(category1, case=False, na=False)) |
                       (df['category'].str.contains(category2, case=False, na=False))))]

    job_count = len(filtered_df)
    job_titles = filtered_df['job_title'].unique().tolist()[:10]  # Limit to first 10 job titles
    job_descriptions = filtered_df['job_description'].unique().tolist()[:5]  # Limit to first 5 job descriptions
    company_names = filtered_df['company_name'].unique().tolist()[:5]  # Limit to first 5 company names

    # Debugging: Print available city & category values
    if job_count == 0:
        print("\n No exact matches found!")
        print("\n Available cities in dataset:", df['city'].unique()[:10])  # Show first 10
        print("\n Available categories in dataset:", df['category'].unique()[:10])  # Show first 10

    return job_count, job_titles, job_descriptions, company_names

if __name__ == '__main__':
    df = load_csv()

    # Example usage
    city = input("Enter city: ")
    category1 = input("Enter first job category: ")
    category2 = input("Enter second job category: ")

    job_count, job_titles, job_descriptions, company_names = get_jobs(city, category1, category2, df)

    print(f"\n Total job opportunities: {job_count}")

    if job_count > 0:
        print("\n Job Titles:")
        for job in job_titles:
            print(f"   - {job}")

        print("\n Job Descriptions:")
        for desc in job_descriptions:
            print(f"   - {desc}")

        print("\n Company Names:")
        for company in company_names:
            print(f"   - {company}")

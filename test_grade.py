import pandas as pd

def categorize_and_count(df, column, bins, labels):
    """
    Categorizes a column into bins and counts the number of unique メーカーID in each bin.
    """
    df['Category'] = pd.cut(df[column], bins=bins, labels=labels, right=False)
    category_counts = df.groupby('Category')['メーカーID'].nunique()
    return category_counts

def main():
    # Define file path
    file_path = 'category_result/category_sales_summary_マンガ.csv'

    # Read CSV file
    df = pd.read_csv(file_path)

    # Define bins and labels for foreign_sales
    sales_bins = [0, 10000, 200000, 1000000, 3000000, 10000000, float('inf')]
    sales_labels = ['0-10K', '200K-500K', '500K-1M', '1M-3M', '3M-10M', '>10M']

    # Define bins and labels for foreign_uu
    uu_bins = [0, 50, 200, 600, 2000, 5000, float('inf')]
    uu_labels = ['0-50', '50-200', '200-600', '600-2000', '2000-5000', '5000+']

    # Define bins and labels for sale_percentage
    sale_percentage_bins = [0, 0.01, 0.05, 0.1, 0.25, 0.5, 1.0]
    sale_percentage_labels = ['0-0.01', '0.01-0.05', '0.05-0.1', '0.1-0.25', '0.25-0.5', '0.5-1']

    # Get category counts
    sales_category_counts = categorize_and_count(df, 'foreign_sales', sales_bins, sales_labels)
    uu_category_counts = categorize_and_count(df, 'foreign_uu', uu_bins, uu_labels)
    sale_percentage_category_counts = categorize_and_count(df, 'sale_percentage', sale_percentage_bins, sale_percentage_labels)

    # Print results
    print("メーカーID count by foreign_sales category:")
    print(sales_category_counts)
    print("\nメーカーID count by foreign_uu category:")
    print(uu_category_counts)
    print("\nメーカーID count by sale_percentage category:")
    print(sale_percentage_category_counts)

if __name__ == "__main__":
    main()
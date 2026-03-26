import csv
import matplotlib.pyplot as plt
import numpy as np
from collections import Counter

def plot_foreign_sales_histogram(input_file):
    """
    Reads the specified CSV file and creates histograms for foreign sales and foreign UU.
    The x-axis represents bins of values, and the y-axis represents the number of unique manufacturers in each bin.
    Also prints the top 100 manufacturers sorted by foreign sales and counts manufacturers per 100000 sales interval and per 100 UU interval.
    """
    foreign_sales_values = []
    foreign_uu_values = []
    manufacturers = []

    # Read CSV file
    with open(input_file, mode='r', encoding='utf-8') as infile:
        csvreader = csv.reader(infile)
        header = next(csvreader)  # Skip header row

        for row in csvreader:
            try:
                manufacturer_id = row[0]
                manufacturer_name = row[1]
                foreign_sales = float(row[5])  # Extract foreign_sales column
                foreign_uu = int(row[6])  # Extract foreign_uu column
                foreign_sales_values.append(foreign_sales)
                foreign_uu_values.append(foreign_uu)
                manufacturers.append((manufacturer_id, manufacturer_name, foreign_sales, foreign_uu))
            except ValueError:
                continue  # Skip rows with invalid data

    # Sort manufacturers by foreign sales in descending order
    top_100 = sorted(manufacturers, key=lambda x: x[2], reverse=True)[:100]

    # Print top 100 manufacturers
    print("Top 100 Manufacturers by Foreign Sales:")
    for rank, (manufacturer_id, manufacturer_name, foreign_sales, foreign_uu) in enumerate(top_100, start=1):
        print(f"{rank}. {manufacturer_name} (ID: {manufacturer_id}) - Foreign Sales: {foreign_sales}, Foreign UU: {foreign_uu}")

    # Count manufacturers per 100000 sales interval
    sales_intervals = [int(foreign_sales // 100000 * 100000) for foreign_sales in foreign_sales_values]
    sales_interval_counts = Counter(sales_intervals)

    print("\nManufacturers per 100000 sales interval:")
    for interval in sorted(sales_interval_counts.keys()):
        print(f"{interval} - {interval + 99999}: {sales_interval_counts[interval]}")

    # Count manufacturers per 100 UU interval
    uu_intervals = [int(foreign_uu // 100 * 100) for foreign_uu in foreign_uu_values]
    uu_interval_counts = Counter(uu_intervals)

    print("\nManufacturers per 100 UU interval:")
    for interval in sorted(uu_interval_counts.keys()):
        print(f"{interval} - {interval + 99}: {uu_interval_counts[interval]}")

    # Define refined bins for the sales histogram
    sales_bins = np.arange(0, max(foreign_sales_values, default=1) + 100000, 100000)
    uu_bins = np.arange(0, max(foreign_uu_values, default=1) + 100, 100)

    # Create sales histogram
    plt.figure(figsize=(10, 6))
    plt.hist(foreign_sales_values, bins=sales_bins, edgecolor='black', alpha=0.7)
    plt.xlabel('Foreign Sales Range')
    plt.ylabel('Number of Manufacturers')
    plt.title('Distribution of Manufacturers by Foreign Sales')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.show()

    # Create UU histogram
    plt.figure(figsize=(10, 6))
    plt.hist(foreign_uu_values, bins=uu_bins, edgecolor='black', alpha=0.7)
    plt.xlabel('Foreign UU Range')
    plt.ylabel('Number of Manufacturers')
    plt.title('Distribution of Manufacturers by Foreign UU')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.show()

# Execute the function
plot_foreign_sales_histogram('category_result/category_sales_summary_音声.csv')

def plot_sales_percentage_histogram(input_file):
    """
    Reads the specified CSV file and creates histograms for sale_percentage.
    The x-axis represents bins of values (0.01 intervals), and the y-axis represents the number of unique manufacturers in each bin.
    """
    sale_percentage_values = []
    manufacturers = []

    # Read CSV file
    with open(input_file, mode='r', encoding='utf-8') as infile:
        csvreader = csv.reader(infile)
        header = next(csvreader)  # Skip header row

        for row in csvreader:
            try:
                manufacturer_id = row[0]
                manufacturer_name = row[1]
                sale_percentage = float(row[7])  # Extract sale_percentage column
                sale_percentage_values.append(sale_percentage)
                manufacturers.append((manufacturer_id, manufacturer_name, sale_percentage))
            except ValueError:
                continue  # Skip rows with invalid data

    # Count manufacturers per 0.01 sale_percentage interval
    percentage_intervals = [round(sale_percentage // 0.01 * 0.01, 2) for sale_percentage in sale_percentage_values]
    percentage_interval_counts = Counter(percentage_intervals)

    print("Manufacturers per 0.01 sale_percentage interval:")
    for interval in sorted(percentage_interval_counts.keys()):
        print(f"{interval:.2f} - {interval + 0.0099:.2f}: {percentage_interval_counts[interval]}")

    # Define refined bins for the sale_percentage histogram
    percentage_bins = np.arange(0, max(sale_percentage_values, default=0.01) + 0.01, 0.01)

    # Create sale_percentage histogram
    plt.figure(figsize=(10, 6))
    plt.hist(sale_percentage_values, bins=percentage_bins, edgecolor='black', alpha=0.7)
    plt.xlabel('Sale Percentage Range')
    plt.ylabel('Number of Manufacturers')
    plt.title('Distribution of Manufacturers by Sale Percentage')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.show()

# Execute the function
plot_sales_percentage_histogram('category_result/category_sales_summary_音声.csv')
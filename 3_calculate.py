import csv
from collections import defaultdict
from tqdm import tqdm  # Progress bar


def aggregate_sales_data(input_file, output_file):
    # Dictionary to store aggregated data
    aggregated_data = {}
    work_languages = defaultdict(set)  # Dictionary to store all unique translation languages per work ID
    work_categories = defaultdict(set)  # Dictionary to store all unique work categories per work ID

    with open(input_file, mode='r', encoding='utf-8') as infile:
        csvreader = csv.reader(infile)
        header = next(csvreader)  # Read header row

        for row in tqdm(csvreader, desc="Processing sales data", unit="rows"):
            key = (row[0], row[1], row[2], row[4], row[5])  # (メーカーID, メーカー名, 作品ID, 決済時の言語, 作品形式・大カテゴリ)

            sales = float(row[6]) if row[6] else 0  # Convert sales to float
            uu_count = int(row[7]) if row[7] else 0  # Convert UU count to int
            translation_language = row[3].strip()

            if key not in aggregated_data:
                aggregated_data[key] = [0, 0]

            aggregated_data[key][0] += sales  # Sum sales
            aggregated_data[key][1] += uu_count  # Sum UU count
            if translation_language:
                work_languages[row[2]].update(
                    translation_language.split('#'))  # Collect all unique languages per work ID
            work_categories[row[2]].add(row[5].strip())  # Collect all unique work categories per work ID

    # Write aggregated results
    with open(output_file, mode='w', encoding='utf-8', newline='') as outfile:
        csvwriter = csv.writer(outfile)
        csvwriter.writerow(header)  # Write header row

        for (maker_id, maker_name, work_id, lang, category), (total_sales, total_uu) in aggregated_data.items():
            all_languages = "#".join(
                sorted(work_languages[work_id]))  # Ensure consistency across all rows of the same work ID
            all_categories = "#".join(
                sorted(work_categories[work_id]))  # Ensure consistency across all rows of the same work ID
            row = [maker_id, maker_name, work_id, all_languages, lang, all_categories, total_sales, total_uu]
            csvwriter.writerow(row)

    print(f"Aggregation completed. {len(aggregated_data)} unique rows written.")


# Execute aggregation
aggregate_sales_data('output_replaced_girlsbl_0611.csv', 'works_aggregated_girlsbl_0611.csv')
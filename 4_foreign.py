import csv
import os
from collections import defaultdict
from tqdm import tqdm  # Progress bar

def process_category_sales(input_file):
    # Categories to process
    categories = ["マンガ", "その他", "CG・イラスト", "ゲーム", "音声", "ノベル", "動画"]

    # Create output directory if it doesn't exist
    output_dir = "category_result/girlsbl_0611"
    os.makedirs(output_dir, exist_ok=True)

    # Dictionary to store aggregated sales per manufacturer per category
    manufacturer_data = {category: defaultdict(lambda: [set(), 0, 0, 0, 0]) for category in categories}
    manufacturer_translation = defaultdict(bool)  # Track if translation exists per manufacturer

    with open(input_file, mode='r', encoding='utf-8') as infile:
        csvreader = csv.reader(infile)
        header = next(csvreader)  # Read header row

        for row in tqdm(csvreader, desc="Processing category sales", unit="rows"):
            maker_id, maker_name, work_id, translation_lang, sales_lang, work_category_raw, sales, uu = row[:8]

            # Split categories if multiple categories are present
            work_categories = work_category_raw.split(',')  # Assuming categories are comma-separated
            valid_categories = set(work_categories) & set(categories)  # Keep only valid categories

            if not valid_categories:
                continue  # Skip if no valid category

            sales = float(sales) if sales else 0
            uu = int(uu) if uu else 0

            key = (maker_id, maker_name)

            for work_category in valid_categories:
                manufacturer_data[work_category][key][0].add(work_id)  # Store unique work IDs
                manufacturer_data[work_category][key][1] += sales  # Sum total sales
                manufacturer_data[work_category][key][2] += uu  # Sum total UU

                if sales_lang != "日本語":
                    manufacturer_data[work_category][key][3] += sales  # Sum foreign sales
                    manufacturer_data[work_category][key][4] += uu  # Sum foreign UU

            if translation_lang:
                manufacturer_translation[maker_id] = True

    # Write aggregated results per category
    for category in categories:
        output_file = os.path.join(output_dir, f"category_sales_summary_girlsbl_0611_{category}.csv")
        with open(output_file, mode='w', encoding='utf-8', newline='') as outfile:
            csvwriter = csv.writer(outfile)
            csvwriter.writerow(
                ["メーカーID", "メーカー名", "work_numbers", "total_sales", "total_uu", "foreign_sales", "foreign_uu",
                 "sale_percentage", "uu_percentage", "average_foreign_sale", "average_foreign_uu", "if_translation"])

            for (maker_id, maker_name), values in manufacturer_data[category].items():
                unique_work_ids, total_sales, total_uu, foreign_sales, foreign_uu = values
                work_numbers = len(unique_work_ids)  # Count unique works
                sale_percentage = (foreign_sales / total_sales) if total_sales > 0 else 0
                uu_percentage = (foreign_uu / total_uu) if total_uu > 0 else 0
                average_foreign_sale = (foreign_sales / work_numbers) if work_numbers > 0 else 0
                average_foreign_uu = (foreign_uu / work_numbers) if work_numbers > 0 else 0
                if_translation = "yes" if manufacturer_translation[maker_id] else "no"

                csvwriter.writerow(
                    [maker_id, maker_name, work_numbers, total_sales, total_uu, foreign_sales, foreign_uu,
                     sale_percentage, uu_percentage, average_foreign_sale, average_foreign_uu, if_translation])

        print(
            f"Processing completed for category {category}. {len(manufacturer_data[category])} unique manufacturer entries processed.")

# Execute processing
process_category_sales('works_aggregated_girlsbl_0611.csv')

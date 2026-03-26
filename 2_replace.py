import csv
from tqdm import tqdm  # Progress bar

def replace_rj_numbers(merged_file, circle_file, output_file):
    # 1. Read circle_works.csv
    with open(circle_file, mode='r', encoding='utf-8') as circle_infile:
        circle_csvreader = csv.reader(circle_infile)
        header = next(circle_csvreader)  # Read the header row
        circle_data = [row for row in circle_csvreader]  # Read all data rows

    # 2. Read merged_minhon.csv and create a mapping
    replacement_map = {}  # Stores mappings of RJ numbers to the first RJ number in the group
    first_rjs = set()  # Stores RJ numbers that are the first in their group (should not be modified)

    with open(merged_file, mode='r', encoding='utf-8') as infile:
        csvreader = csv.reader(infile)
        next(csvreader)  # Skip the header row

        for row in csvreader:
            merged_rjs = row[0].split('#')  # Split RJ numbers by "#"
            first_rj = merged_rjs[0]  # First RJ number in the group
            first_rjs.add(first_rj)  # Mark this RJ number as the first one

            # Store mappings for replacement
            for rj in merged_rjs[1:]:
                replacement_map[rj] = first_rj

    # 3. Iterate through circle_works.csv and modify matching rows
    modified_count = 0

    for row in tqdm(circle_data, desc="Processing circle_works.csv", unit="rows"):
        rj_id = row[2].strip()  # The third column contains the RJ number

        # Replace only if the RJ number exists in the replacement map (i.e., it is a second or later RJ in merged_minhon.csv)
        if rj_id in replacement_map:
            first_rj = replacement_map[rj_id]

            # Ensure the first RJ number exists in circle_works.csv before replacing
            for ref_row in circle_data:
                if ref_row[2].strip() == first_rj:  # Find the corresponding first RJ row
                    row[0] = ref_row[0]  # Replace sales_all メーカーID
                    row[1] = ref_row[1]  # Replace sales_all メーカー名
                    row[2] = ref_row[2]  # Replace sales_all 作品ID
                    modified_count += 1
                    break  # Stop searching after finding the first match

    # 4. Write the modified data back to circle_works.csv
    with open(output_file, mode='w', encoding='utf-8', newline='') as outfile:
        csvwriter = csv.writer(outfile)
        csvwriter.writerow(header)  # Write the header row
        csvwriter.writerows(circle_data)  # Write all modified data

    print(f"Replacement completed, {modified_count} rows modified.")

# Execute the replacement process
replace_rj_numbers('merged_minhon_0611.csv', 'circle_works_girlsbl_0611.csv', 'output_replaced_girlsbl_0611.csv')

## https://vivion.cloud.looker.com/explore/master/sales_all?toggle=fil&qid=hgKgttlyJ76W9sPdkrPNfJ
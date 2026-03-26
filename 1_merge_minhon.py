import csv


# Function to merge RJ numbers from CSV
def merge_rj_numbers(input_file, output_file):
    # Dictionary to store RJ numbers, where the key is the first column value and the value is a list of second column values
    rj_dict = {}

    # Open the CSV file and read its contents
    with open(input_file, mode='r', encoding='utf-8') as infile:
        csvreader = csv.reader(infile)
        next(csvreader)  # Skip the header row if present

        # Iterate through each row in the CSV
        for row in csvreader:
            rj1 = row[0].strip()  # First column (RJ number)
            rj2 = row[1].strip()  # Second column (RJ number)

            # Check if the first RJ number is already in the dictionary
            if rj1 in rj_dict:
                rj_dict[rj1].append(rj2)  # Add the second RJ number to the list of values
            else:
                rj_dict[rj1] = [rj2]  # Create a new list with the second RJ number

    # Write the merged RJ numbers to the output file
    with open(output_file, mode='w', encoding='utf-8', newline='') as outfile:
        csvwriter = csv.writer(outfile)

        # Write the header row
        csvwriter.writerow(['merged_works'])

        # Iterate over each key-value pair in the dictionary
        for rj1, rj_list in rj_dict.items():
            # Merge the RJ numbers with '#' separator
            merged_rj = '#'.join([rj1] + rj_list)
            # Write the merged result to the output file
            csvwriter.writerow([merged_rj])


# Call the function with the input and output filenames
merge_rj_numbers('minhon_moto_fix_0611.csv', 'merged_minhon_0611.csv')

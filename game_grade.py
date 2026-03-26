import pandas as pd


def categorize(df, column, bins, labels, new_column):
    """
    Categorizes a column into bins and assigns a grade to each row.
    """
    df[new_column] = pd.cut(df[column], bins=bins, labels=labels, right=False)
    return df


def main():
    # Define file path
    file_path = 'category_result/maniax_0611/category_sales_summary_maniax_0611_ゲーム.csv'

    # Read CSV file
    df = pd.read_csv(file_path)

    # Define bins and labels for foreign_sales
    sales_bins = [0, 100000, 500000, 1000000, 3000000, 10000000, float('inf')]
    sales_labels = ['grade0', 'grade1', 'grade2', 'grade3', 'grade4', 'grade5']

    # Define bins and labels for foreign_uu
    uu_bins = [0, 100, 300, 600, 2000, 5000, float('inf')]
    uu_labels = ['grade0', 'grade1', 'grade2', 'grade3', 'grade4', 'grade5']

    # Define bins and labels for sale_percentage
    sale_percentage_bins = [0, 0.05, 0.1, 0.15, 0.2, 0.5, 1.0]
    sale_percentage_labels = ['grade0', 'grade1', 'grade2', 'grade3', 'grade4', 'grade5']

    # Assign grades
    df = categorize(df, 'foreign_sales', sales_bins, sales_labels, '海外売上グレード')
    df = categorize(df, 'foreign_uu', uu_bins, uu_labels, '海外UUグレード')
    df = categorize(df, 'sale_percentage', sale_percentage_bins, sale_percentage_labels, '海外売上割合グレード')

    # Fill missing values in '海外売上割合グレード' with 'grade0'
    df['海外売上割合グレード'] = df['海外売上割合グレード'].fillna('grade0')

    # Keep only required columns
    df = df[['メーカーID', 'メーカー名', 'work_numbers', '海外売上グレード', '海外UUグレード', '海外売上割合グレード',
             'if_translation']]
    df.rename(columns={'work_numbers': '作品数', 'if_translation': '翻訳記録'}, inplace=True)

    # Compute grade counts
    grade_counts = pd.DataFrame({
        '海外売上グレード': df['海外売上グレード'].value_counts().reindex(sales_labels, fill_value=0),
        '海外UUグレード': df['海外UUグレード'].value_counts().reindex(uu_labels, fill_value=0),
        '海外売上割合グレード': df['海外売上割合グレード'].value_counts().reindex(sale_percentage_labels, fill_value=0)
    })

    # Save the modified dataframe as an Excel file with adjusted column widths
    output_file = 'category_result/maniax_0611/海外売上グレード集計_ゲーム.xlsx'
    with pd.ExcelWriter(output_file, engine='xlsxwriter') as writer:
        df.to_excel(writer, index=False, sheet_name='売上グレード詳細')
        worksheet = writer.sheets['売上グレード詳細']
        for i, col in enumerate(df.columns):
            max_len = max(df[col].astype(str).map(len).max(), len(col)) + 2
            worksheet.set_column(i, i, max_len)

        # Write grade count summary
        grade_counts.to_excel(writer, sheet_name='グレード集計')
        worksheet_summary = writer.sheets['グレード集計']
        for i, col in enumerate(grade_counts.columns):
            max_len = max(grade_counts[col].astype(str).map(len).max(), len(col)) + 2
            worksheet_summary.set_column(i, i, max_len)

    print(f"Processed file saved as: {output_file}")


if __name__ == "__main__":
    main()
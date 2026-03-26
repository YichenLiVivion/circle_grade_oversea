import pandas as pd

def main():
    # Define file paths
    grade_file = 'category_result/girlsbl_0611/category_sales_summary_girlsbl_0611_マンガ.csv'
    works_file = 'category_result/all_circle_works_0611.csv'
    output_file = 'category_result/girlsbl_0611/海外売上グレード集計_girlsblマンガ_更新版.xlsx'

    # Read grade details
    df_grade = pd.read_csv(grade_file)
    df_works = pd.read_csv(works_file)

    # Ensure date column is in datetime format
    df_works['* work_all 作品公開日 Date'] = pd.to_datetime(df_works['* work_all 作品公開日 Date'], errors='coerce')

    # Find the latest release date per メーカーID
    latest_release = df_works.groupby('メーカーID').agg({
        '* work_all 作品公開日 Date': 'max'  # Keep only the latest release date
    }).reset_index()

    # Merge latest release date into grade details
    df_merged = df_grade.merge(latest_release, on='メーカーID', how='left')
    df_merged.rename(columns={'* work_all 作品公開日 Date': '最近発売日'}, inplace=True)

    # Format date to show only the day
    df_merged['最近発売日'] = df_merged['最近発売日'].dt.strftime('%Y-%m-%d')

    # Save to Excel with adjusted column widths
    with pd.ExcelWriter(output_file, engine='xlsxwriter') as writer:
        df_merged.to_excel(writer, index=False, sheet_name='売上グレード詳細')
        worksheet = writer.sheets['売上グレード詳細']
        for i, col in enumerate(df_merged.columns):
            max_len = max(df_merged[col].astype(str).map(len).max(), len(col)) + 2
            worksheet.set_column(i, i, max_len)

    print(f"Updated file saved as: {output_file}")

if __name__ == "__main__":
    main()
import pandas as pd
import os

def generate_offline_report():
    print("Generating Offline Report for Outputs folder...")
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    data_path = os.path.join(project_root, 'data', 'expenses.csv')
    output_path = os.path.join(project_root, 'outputs', 'expense_summary_report.csv')
    
    # Load data
    df = pd.read_csv(data_path)
    
    # Simple data cleaning (Phase 3)
    df['Amount_USD'] = df.groupby('Category')['Amount_USD'].transform(lambda x: x.fillna(x.median()))
    
    # Create the Summary pivot table
    summary_df = df.groupby('Category').agg(
        Total_Spent=('Amount_USD', 'sum'),
        Average_Transaction=('Amount_USD', 'mean'),
        Transaction_Count=('Amount_USD', 'count')
    ).reset_index()
    
    # Round off
    summary_df['Total_Spent'] = summary_df['Total_Spent'].round(2)
    summary_df['Average_Transaction'] = summary_df['Average_Transaction'].round(2)
    
    # Sort
    summary_df = summary_df.sort_values(by='Total_Spent', ascending=False)
    
    # Save the output
    summary_df.to_csv(output_path, index=False)
    print(f"Report successfully saved to: {output_path}")

if __name__ == "__main__":
    generate_offline_report()

import os
import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt

# SSD Safety for your T7 drive
os.environ['MPLCONFIGDIR'] = '/tmp/matplotlib_config'

try:
    # 1. Connect using your successful credentials
    conn = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="20030423",  # Your verified password
        database="UK_Retail_Project"
    )

    # 2. Query for Top 10 Products by Revenue
    query = """
            SELECT Description,
                   ROUND(SUM(Quantity * UnitPrice), 2) AS Total_Revenue
            FROM Online_Retail_Final
            GROUP BY Description
            ORDER BY Total_Revenue DESC LIMIT 10; \
            """

    df = pd.read_sql(query, conn)

    # 3. Create a Professional Horizontal Bar Chart
    plt.figure(figsize=(12, 8))
    # We use barh (horizontal) so product names are easy to read
    plt.barh(df['Description'], df['Total_Revenue'], color='#2ca02c')

    plt.title('Top 10 Products by Revenue (UK Retail)', fontsize=16, fontweight='bold')
    plt.xlabel('Total Revenue (£)', fontsize=12)
    plt.ylabel('Product Description', fontsize=12)
    plt.gca().invert_yaxis()  # Put the #1 product at the top
    plt.grid(axis='x', linestyle='--', alpha=0.7)

    plt.tight_layout()
    print("📊 Opening your Product Analysis chart...")
    # 4. Save and Show
    plt.tight_layout()

    # This line saves the chart to your T7 SSD as a professional PNG image
    plt.savefig('/Volumes/T7/Codes/Data analysis/Top_10_Products_MVP.png', dpi=300)

    print("✅ Success! Your high-quality chart is saved on your T7 SSD.")
    plt.show()

finally:
    if 'conn' in locals() and conn.is_connected():
        conn.close()
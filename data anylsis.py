import os
import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt

# 1. SSD Safety: This prevents the '._' ghost file error on your Mac T7 drive
os.environ['MPLCONFIGDIR'] = '/tmp/matplotlib_config'

try:
    # 2. Setup the connection (Using your verified password)
    conn = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="20030423",
        database="UK_Retail_Project"
    )

    if conn.is_connected():
        print("✅ SUCCESS: Python is connected to your first project database!")

    # 3. Pull the Monthly Revenue data
    query = """
            SELECT DATE_FORMAT(InvoiceDate, '%Y-%m') AS Month, 
           ROUND(SUM(Quantity * UnitPrice), 2) AS Monthly_Revenue
            FROM Online_Retail_Final
            GROUP BY Month
            ORDER BY Month; \
            """

    df = pd.read_sql(query, conn)

    # 4. Create the Professional Line Chart
    plt.figure(figsize=(12, 6))
    plt.plot(df['Month'], df['Monthly_Revenue'], marker='o', color='#1f77b4', linewidth=2)

    plt.title('UK Retail Monthly Revenue Trend (£)', fontsize=16, fontweight='bold')
    plt.xlabel('Month (YYYY-MM)', fontsize=12)
    plt.ylabel('Total Sales Value (£)', fontsize=12)
    plt.xticks(rotation=45)
    plt.grid(True, linestyle='--', alpha=0.7)

    # 5. Final Styling and Auto-Save to your T7 SSD
    plt.tight_layout()

    # This line saves your first chart as a professional image file
    plt.savefig('/Volumes/T7/Codes/Data analysis/Monthly_Revenue_Trend.png', dpi=300)

    print("📈 Opening chart window...")
    print("✅ Success! Your 'Monthly_Revenue_Trend.png' is now saved on your T7 SSD.")
    plt.show()

finally:
    # Always close the connection when done
    if 'conn' in locals() and conn.is_connected():
        conn.close()
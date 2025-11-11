import pandas as pd
import sqlalchemy
import argparse
import logging
from datetime import datetime
import os

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def run_etl(output_dir: str = "etl/output", db_uri: str = "postgresql://postgres:bavan03@localhost:5432/postgres"):
    
   # ETL Pipeline to group users by bank, company, and pincode

    try:
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        
        # Connect to database
        logger.info("Connecting to database...")
        engine = sqlalchemy.create_engine(db_uri)
        
        # SQL query to join all tables
        query = """
        SELECT 
            u.id as user_id,
            u.pincode,
            e.company_name,
            b.bank_name
        FROM users u
        LEFT JOIN employment_info e ON u.id = e.user_id
        LEFT JOIN user_bank_info b ON u.id = b.user_id
        """
        
        # Read data into DataFrame
        logger.info("Reading data from database...")
        df = pd.read_sql(query, engine)
        
        # Generate timestamp for filenames
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Group by bank_name
        logger.info("Grouping by bank...")
        bank_groups = df.groupby('bank_name').agg({
            'user_id': ['count', lambda x: ','.join(map(str, x))]
        }).reset_index()
        
        bank_groups.columns = ['bank_name', 'user_count', 'user_ids']
        bank_filename = f"{output_dir}/group_by_bank_{timestamp}.csv"
        bank_groups.to_csv(bank_filename, index=False)
        logger.info(f"Bank groups saved to {bank_filename}")
        
        # Group by company_name
        logger.info("Grouping by company...")
        company_groups = df.groupby('company_name').agg({
            'user_id': ['count', lambda x: ','.join(map(str, x))]
        }).reset_index()
        
        company_groups.columns = ['company_name', 'user_count', 'user_ids']
        company_filename = f"{output_dir}/group_by_company_{timestamp}.csv"
        company_groups.to_csv(company_filename, index=False)
        logger.info(f"Company groups saved to {company_filename}")
        
        # Group by pincode
        logger.info("Grouping by pincode...")
        pincode_groups = df.groupby('pincode').agg({
            'user_id': ['count', lambda x: ','.join(map(str, x))]
        }).reset_index()
        
        pincode_groups.columns = ['pincode', 'user_count', 'user_ids']
        pincode_filename = f"{output_dir}/group_by_pincode_{timestamp}.csv"
        pincode_groups.to_csv(pincode_filename, index=False)
        logger.info(f"Pincode groups saved to {pincode_filename}")
        
        logger.info("ETL process completed successfully!")
        
    except Exception as e:
        logger.error(f"ETL process failed: {str(e)}")
        raise

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="ETL Pipeline for User Data")
    parser.add_argument("--output-dir", default="etl/output", help="Output directory for CSV files")
    parser.add_argument("--db-uri", default="postgresql://username:password@localhost:5432/userdb", 
                       help="Database connection URI")
    
    args = parser.parse_args()
    run_etl(args.output_dir, args.db_uri)
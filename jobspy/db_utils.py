from sqlalchemy import create_engine, text
from .config import DB_CONNECTION_URI


engine = create_engine(DB_CONNECTION_URI)
engine.connect()    # test connection


def create_required_tables():
    with engine.connect() as connection:
        connection.execute(text("""
        IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='scraped_jobs' AND xtype='U')
        CREATE TABLE scraped_jobs (
            id INT PRIMARY KEY IDENTITY(1,1),
            site NVARCHAR(50),
            job_url NVARCHAR(500),
            job_url_direct NVARCHAR(500),
            title NVARCHAR(300),
            company NVARCHAR(200),
            location NVARCHAR(200),
            date_posted DATETIME,
            job_type NVARCHAR(100),
            salary_source NVARCHAR(100),
            interval NVARCHAR(50),
            min_amount FLOAT,
            max_amount FLOAT,
            currency NVARCHAR(10),
            is_remote BIT,
            job_level NVARCHAR(100),
            job_function NVARCHAR(200),
            listing_type NVARCHAR(100),
            emails NVARCHAR(MAX),
            description NVARCHAR(MAX),
            company_industry NVARCHAR(200),
            company_url NVARCHAR(500),
            company_logo NVARCHAR(500),
            company_url_direct NVARCHAR(500),
            company_addresses NVARCHAR(MAX),
            company_num_employees NVARCHAR(100),
            company_revenue NVARCHAR(100),
            company_description NVARCHAR(MAX),
            skills NVARCHAR(MAX),
            experience_range NVARCHAR(100),
            company_rating FLOAT,
            company_reviews_count INT,
            vacancy_count INT,
            work_from_home_type NVARCHAR(100),
            timestamp DATETIME
        )
        """))

    connection.commit()

def insert_scraped_jobs(jobs_df):
    with engine.connect() as connection:
        jobs_df.to_sql('scraped_jobs', con=connection, if_exists='append', index=False)
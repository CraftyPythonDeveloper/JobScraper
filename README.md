## Setup Instructions

1. Install required Python packages:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure your database connection:
   - Open `config.py` in the `jobspy` folder.
   - Update the parameters with your MSSQL database credentials.

3. Prepare your database:
   - Ensure the `scraped_jobs` table does not already exist in your database.
   - If it exists, either drop the table or rename it to avoid conflicts.

## Running the Scraper

1. Launch Jupyter Notebook:
   ```bash
   jupyter notebook
   ```

2. In Jupyter, open `scrape_jobs.ipynb`.

3. Enter your desired search keyword in the notebook and run the cells to start scraping.


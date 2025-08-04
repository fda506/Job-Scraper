# Import Flask and your scraper function
from flask import Flask, request, render_template  # Flask for web routing and forms
from job_scraper import scrape_jobs                # Custom job scraping function

# Initialize Flask app
app = Flask(__name__)

# Route for the main page (job search)
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # Get the search keyword from the form (e.g. "python")
        keyword = request.form['keyword']

        # Call the scraper with the given keyword
        df = scrape_jobs(keyword)

        # Render the results page with job listings in a table
        return render_template('results.html',
                               tables=[df.to_html(classes='table table-bordered')],
                               keyword=keyword)

    # If just visiting the page (GET request), show the search form
    return render_template('index.html')

# Run the app locally
if __name__ == '__main__':
    app.run(debug=True)

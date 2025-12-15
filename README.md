# doctor-scraper

A configurable, production-minded web scraper for extracting public doctor/physician profile data from target websites. This project provides reusable scraping logic, polite request handling, data normalization, and common output formats (JSON/CSV/DB-ready). It is intended for research, listings, or analytics where collecting publicly available doctor information is permitted.

Important: Always respect the target website's terms of service, robots.txt, and applicable privacy laws. This tool must not be used to extract protected personal data or to violate any website's access rules.

## Features

- Fetch and parse doctor profile pages (name, specialty, clinic, contact info, address, hours, rating, etc.)
- Configurable scraping targets and selectors (support for CSS/XPath)
- Polite crawling: configurable delays, concurrency limits, and retry/backoff strategies
- Support for static HTML parsing (Requests + BeautifulSoup) and optional dynamic rendering (Selenium / Playwright)
- Output formats: JSON, CSV, and optional persistence to SQLite/Postgres
- Basic deduplication and normalization (phones, addresses, names)
- Logging, error handling, and retryable tasks
- Optional scheduling integration (cron, Celery beat) and Docker support

## Typical Use Cases

- Building local or regional doctor directories from publicly available listings
- Aggregating specialty and contact information for research and analytics
- Creating a searchable database of clinics and physicians (respecting legal/ethical constraints)

## Technology Stack

- Python 3.8+
- requests / httpx
- BeautifulSoup (bs4) or lxml for HTML parsing
- Optional: Selenium or Playwright for JavaScript-rendered pages
- SQLite/PostgreSQL for persistence
- Optional: Scrapy (if present) for large-scale crawling
- Docker for containerized runs

## Quickstart — exact steps (local development)

1. Clone the repository
```bash
git clone https://github.com/Pouyazadmehr83/doctor-scraper.git
cd doctor-scraper
```

2. Create and activate a virtual environment
```bash
# macOS / Linux
python -m venv .venv
source .venv/bin/activate

# Windows (PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies
```bash
pip install -r requirements.txt
```
If no requirements file exists, typical packages include:
```bash
pip install requests beautifulsoup4 lxml python-dotenv
# optional for dynamic pages
pip install selenium webdriver-manager
# optional for async scraping
pip install httpx
```

4. Configure environment variables
Create a `.env` file in the project root with values such as:
```
# .env example
TARGET_BASE_URL=https://example-directory.com
CONCURRENT_REQUESTS=2
REQUEST_DELAY=2          # seconds between requests
OUTPUT_FORMAT=json       # json | csv | sqlite
OUTPUT_PATH=./data/offers.json
DATABASE_URL=sqlite:///./data/doctors.db
USER_AGENT="doctor-scraper-bot/1.0 (+https://example.com/contact)"
```

5. Define targets / selectors
- Edit the provided configuration file (e.g., `config.yml`, `targets.json` or `spiders/`) to add:
  - Starting URL(s)
  - Pagination rules
  - CSS selectors or XPath expressions for fields:
    - name, specialty, clinic, address, phone, email, website, hours, rating, source_url

Example selector entry (pseudo):
```yaml
- name: example-directory
  start_urls:
    - https://example-directory.com/doctors
  list_selector: ".doctor-listing a.detail-link"
  fields:
    name: ".profile-header h1::text"
    specialty: ".profile-meta .specialty::text"
    phone: ".contact .phone::text"
    address: ".contact .address::text"
    rating: ".rating .value::text"
```

6. Run scraper (example)
```bash
python run_scraper.py --target example-directory --output ./data/doctors.json
```

If the repo uses a CLI:
```bash
python -m doctor_scraper.cli fetch --config targets.yml --output data/doctors.json
```

7. Inspect output
A typical JSON record schema:
```json
{
  "name": "Dr. Sara Ahmadi",
  "specialty": "Cardiology",
  "clinic": "Tehran Heart Clinic",
  "address": "123 Main St, Tehran",
  "phone": "+98-21-12345678",
  "email": null,
  "website": "https://clinic.example.com",
  "opening_hours": "Mon-Fri 09:00-17:00",
  "rating": 4.6,
  "source_url": "https://example-directory.com/doctor/sara-ahmadi",
  "scraped_at": "2025-12-15T12:34:56Z"
}
```

## Running with dynamic rendering (Selenium example)

1. Install Selenium and webdriver-manager:
```bash
pip install selenium webdriver-manager
```

2. Example usage (headless Chrome):
```bash
python run_scraper.py --target example-directory --renderer selenium --headless
```

Note: using headless browsers increases resource requirements—use sparingly and only when necessary.

## Docker (optional)

Dockerfile example flow:
```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY . /app
RUN pip install -r requirements.txt
CMD ["python", "run_scraper.py", "--config", "targets.yml", "--output", "/data/doctors.json"]
```

Build & run:
```bash
docker build -t doctor-scraper:latest .
docker run --env-file .env -v $(pwd)/data:/data doctor-scraper:latest
```

## Scheduling & Production

- Use cron, systemd timers, or Celery with periodic tasks to run scrapers on a schedule.
- Respect rate limits and spread requests over time.
- Monitor logs and implement alerts for parsing failures (site structure changes).
- Use a dedicated IP / proxy pool for large-scale scraping and obey terms of use.

## Storage & Post-processing

- Store normalized results in a database (SQLite for dev, Postgres for production).
- Deduplicate records by canonicalized phone numbers or a normalized name+clinic key.
- Sanitize or redact PII where required by law or policy.
- Provide an export pipeline to transform raw scraping output into cleaned datasets.

## Robustness & Maintenance Tips

- Prefer CSS selectors/XPath stored in config files rather than hard-coded in scraper logic.
- Add unit tests for parsers using saved HTML fixtures.
- Log both successful and failed extractions with context (URL, HTTP status).
- Implement a lightweight HTML schema validator or checksums to detect major layout changes.

## Legal, Ethical & Privacy Considerations

- Only scrape information that is publicly available and permitted by the site's terms of service.
- Honor robots.txt and any crawl-delay directives.
- Do not use scraped data for spam, unsolicited contact, or unlawful profiling.
- Consider legal restrictions on processing personal data (e.g., PII, sensitive categories). Remove or anonymize personal identifiers when required.
- When in doubt, contact the site owner and request permission or use an official API if available.

## Troubleshooting

- HTTP 403 / 429: reduce concurrency, add delays, rotate user-agents, or use respectful proxying.
- Missing fields: website layout likely changed — update selectors or add fallback parsing.
- Captchas: switch to manual review or use an approved third-party CAPTCHA resolution service (beware of legal/ethical implications).

## Contributing

- Fork the repo → create a feature branch → open a PR with tests and updated config.
- Add new target site configs under `targets/` or `spiders/`.
- Include HTML fixtures for parser unit tests in `tests/fixtures/`.

## Tests

- Add unit tests for parsing functions (use pytest).
- Run tests:
```bash
pytest
```

## License & Contact

- Add a LICENSE file to specify reuse terms (e.g., MIT).
- Contact / Author: Pouyazadmehr83

```

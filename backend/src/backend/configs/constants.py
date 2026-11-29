# -----------------------------
# Service
# -----------------------------
API_VERSION = "0.1.0"
SERVICE_NAME = "csen174-backend"

# -----------------------------
# Health
# -----------------------------
RESTART_THRESHOLD = 5  # background worker restarts before /healthz reports degraded
EXTERNAL_SERVICE_TIMEOUT = 3.0  # seconds a readiness check may wait on a dependency

# -----------------------------
# Retries
# -----------------------------
POOL_RETRIES = 3
DB_RETRIES = 3

# -----------------------------
# Profile intake
# -----------------------------
MAX_UPLOAD_BYTES = 15 * 1024 * 1024  # LinkedIn profile PDFs are well under this

# -----------------------------
# Job search
# -----------------------------
JOB_SOURCE_TIMEOUT = 30.0  # seconds per download
MAX_COMPANY_BOARDS = 120  # Greenhouse boards fetched for mid/senior roles
MAX_SEARCH_CANDIDATES = 1200  # jobs sent to the model after keyword filtering
CLASSIFY_BATCH_SIZE = 300  # jobs per model call; kept large so a search is only a few calls
CLASSIFY_CONCURRENCY = 4  # Gemini free tier allows ~10 requests per minute
MAX_JOBS_PER_ROLE = 100
ADZUNA_COUNTRY = "us"
ADZUNA_RESULTS_PER_PAGE = 50  # Adzuna's maximum
ADZUNA_PAGES_PER_ROLE = 2  # each page is one API call against the free quota
ADZUNA_DISTANCE_KM = 80  # search radius around the user's location (~50 miles)
ADZUNA_MAX_DAYS_OLD = 30
ADZUNA_KEEP_DAYS = 7  # stored Adzuna results older than this are deleted

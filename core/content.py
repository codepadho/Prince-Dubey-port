PROFILE = {
    "name": "Prince Kumar Dubey",
    "display_name": "Prince Dubey",
    "role": "Backend Developer",
    "stack_line": "Python / Django",
    "location": "New Delhi, India",
    "email": "dubeyprince531@gmail.com",
    "phone": "9717320562",
    "show_phone": True,
    "linkedin": "https://linkedin.com/in/prince-dubey-dev",
    "years": "4+",
    "headline": "I build secure, scalable Python and Django backends for government and enterprise teams.",
    "summary": (
        "Backend developer with 4+ years of experience building and maintaining web "
        "applications and REST APIs. I have shipped high-availability platforms for "
        "government and enterprise clients, and I own projects from design through "
        "deployment."
    ),
    "current": "Software Developer at Rapifuzz Pvt. Ltd.",
}

API_CARD = {
    "name": PROFILE["name"],
    "role": PROFILE["role"],
    "experience_years": "4+",
    "location": PROFILE["location"],
    "core_stack": ["Python", "Django", "DRF", "PostgreSQL"],
    "infra": ["Docker", "Kafka", "Celery", "Redis"],
    "currently": "Rapifuzz Pvt. Ltd.",
    "open_to_work": True,
}

HIGHLIGHTS = [
    {
        "title": "CERT-In public website",
        "tag": "Django, Django CMS, PostgreSQL",
        "text": (
            "Designed and built the public website of India's national Computer Emergency "
            "Response Team, to government compliance standards. Supports an estimated "
            "10,000+ monthly visitors."
        ),
    },
    {
        "title": "Faster APIs with Redis caching",
        "tag": "DRF, Redis, PostgreSQL",
        "text": (
            "Optimised database queries and added Redis caching to REST APIs, cutting "
            "average response time by an estimated 20-30%."
        ),
    },
    {
        "title": "Content editing without developers",
        "tag": "Django CMS",
        "text": (
            "Integrated Django CMS so non-technical stakeholders could publish updates "
            "themselves, bringing content turnaround down from days to hours."
        ),
    },
    {
        "title": "High-traffic database operations",
        "tag": "PostgreSQL, Docker",
        "text": (
            "Managed PostgreSQL for high-traffic government applications and containerised "
            "services with Docker, helping sustain uptime above 99%."
        ),
    },
]

EXPERIENCE = [
    {
        "role": "Python Developer",
        "company": "Rapifuzz Pvt. Ltd.",
        "period": "Jul 2024 - Present",
        "points": [
            "Designed and developed the CERT-In public website with Django on a secure, compliance-ready platform.",
            "Built and maintained REST APIs with Django REST Framework, with query tuning and Redis caching.",
            "Integrated Django CMS to speed up content updates for non-technical teams.",
            "Managed PostgreSQL databases for high-traffic government applications.",
            "Standardised deployment across environments with Docker.",
            "Owned the full lifecycle (development, debugging, deployment, performance tuning) across 5+ release cycles.",
        ],
    },
    {
        "role": "Junior Python Developer",
        "company": "Ramognee Technologies Pvt. Ltd.",
        "note": "Deployed on the CERT-In project",
        "period": "Nov 2023 - Jun 2024",
        "points": [
            "Resolved critical, high-priority bugs on live production servers under tight SLAs.",
            "Delivered APIs for third-party integrations, reducing integration-related support tickets.",
            "Acted as direct point of contact for client requirements and turned them into technical specs ahead of 10+ scheduled releases.",
        ],
    },
    {
        "role": "Backend Developer (Consultant)",
        "company": "Ramognee Technologies Pvt. Ltd.",
        "period": "Aug 2022 - Nov 2023",
        "points": [
            "Designed and delivered custom APIs for multiple client projects, integrating with existing systems.",
            "Gathered requirements directly from stakeholders and delivered within tight deadlines across 5+ client engagements.",
        ],
    },
]

SKILLS = [
    ("Languages", ["Python", "SQL"]),
    ("Frameworks", ["Django", "Django REST Framework", "FastAPI", "Flask", "Jinja"]),
    ("Databases", ["PostgreSQL", "MySQL"]),
    ("Backend", ["REST APIs", "Django ORM", "JWT auth", "RBAC", "Query optimisation", "Caching", "Pagination", "File uploads", "Logging"]),
    ("Infrastructure", ["Docker", "Apache Kafka", "Celery", "Redis", "Nginx", "Gunicorn", "Linux", "Git/GitHub"]),
    ("Testing and tools", ["Pytest", "Locust load testing", "Postman", "JIRA", "Django CMS"]),
]

EDUCATION = [
    {"degree": "Master of Computer Applications (MCA)", "school": "Mangalayatan University", "period": "In progress, expected 2027"},
    {"degree": "Bachelor of Computer Applications (BCA)", "school": "IGNOU", "period": ""},
]

FLOW = [
    {"name": "Nginx", "role": "Reverse proxy in front of the app"},
    {"name": "Gunicorn", "role": "Application server running Django workers"},
    {"name": "Django + DRF", "role": "REST APIs, JWT auth, RBAC, validation"},
    {"name": "Redis", "role": "Caching for hot reads"},
    {"name": "PostgreSQL", "role": "Source of truth with tuned queries"},
]
FLOW_ASYNC = "Background work and event streams go through Celery workers and Apache Kafka."

ROLES = ["Python Developer", "Django & DRF Engineer", "REST API Builder", "Query Optimiser"]

ABOUT_FULL = (
    "Backend developer with 4+ years of experience building and maintaining web applications "
    "and REST APIs. I have shipped high-availability platforms for government and enterprise "
    "clients, and I own projects from design through deployment. Day to day I work with Django "
    "and Django REST Framework, tune PostgreSQL queries, add Redis caching and containerise "
    "services with Docker. I also work with Celery and Apache Kafka, and I am comfortable "
    "gathering requirements directly from stakeholders and turning them into releases."
)

STATS = [
    {"num": "4+", "label": "Years of backend experience", "side": "l"},
    {"num": "99%+", "label": "Uptime on high-traffic government apps", "side": "r"},
]

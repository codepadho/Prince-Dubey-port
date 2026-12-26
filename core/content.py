
PROFILE = {
    "name": "Prince Kumar Dubey",
    "display_name": "Prince Dubey",
    "role": "Python Backend Engineer",
    "stack_line": "Python / Django / REST APIs / System Design",
    "location": "New Delhi, India",
    "email": "Dubeyprince531@gmail.com",
    "phone": "+91-9717320562",
    "show_phone": False,
    "linkedin": "https://linkedin.com/in/prince-dubey-dev",
    "years": "4+",
    "headline": (
        "Building secure, scalable backend systems and high-performance "
        "REST APIs with Python and Django."
    ),
    "summary": (
        "Python Backend Engineer with 4+ years of experience developing "
        "secure and scalable web applications, REST APIs and data-driven "
        "backend systems. Experienced in Django, Django REST Framework, "
        "database architecture, query optimisation, Redis caching, "
        "background processing and API security. Worked on government "
        "cybersecurity platforms, incident management systems and "
        "high-performance dashboard and reporting solutions. "
        "Focused on building reliable backend systems from development "
        "and integration to deployment and production optimisation."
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
        "title": "CERT-In Cybersecurity Platform",
        "tag": "Python, Django, DRF, MySQL",
        "text": (
            "Developed backend services for a government cybersecurity platform, "
            "including Incident Management, User Management, Role & Permission "
            "Management and External Incident Reporting APIs."
        ),
    },
    {
        "title": "OLTP & OLAP Database Architecture",
        "tag": "MySQL, Redis, Celery",
        "text": (
            "Worked on separating transactional workloads from analytical read "
            "operations using a primary MySQL database and a denormalized read "
            "database, with background data synchronisation for dashboards and reports."
        ),
    },
    {
        "title": "Secure API Development",
        "tag": "DRF, JWT, RBAC, AES-GCM",
        "text": (
            "Implemented secure authentication, role-based access control, "
            "encrypted reset-token workflows, request validation and audit logging "
            "for security-focused backend applications."
        ),
    },
    {
        "title": "Database & API Performance Optimisation",
        "tag": "Django ORM, MySQL, Redis, Celery",
        "text": (
            "Optimised complex ORM queries, database indexing, caching and "
            "background processing to improve API performance and support "
            "data-intensive dashboard and reporting operations."
        ),
    },
]



EXPERIENCE = [
    {
        "role": "Software Developer",
        "company": "Rapifuzz Pvt. Ltd.",
        "period": "Jul 2024 - Present",
        "points": [
            "Developed and maintained backend services for CERT-In cybersecurity platforms using Python, Django and Django REST Framework.",
            "Designed and maintained REST APIs for Incident Management, User Management, Role & Permission Management and External Incident Reporting.",
            "Implemented secure authentication and authorization using JWT, RBAC, AES-GCM encryption and audit logging.",
            "Optimised complex database queries, ORM operations and indexing to improve API response times and reporting performance.",
            "Implemented Redis caching and Celery background processing for asynchronous tasks and data synchronisation.",
            "Worked with MySQL transactional databases and denormalized read databases to support dashboard analytics and reporting.",
            "Integrated external cybersecurity services including VirusTotal, Shodan, SecurityTrails, URLScan, WHOIS and AbuseIPDB.",
            "Handled production debugging, performance optimisation, API improvements and deployment activities.",
        ],
    },
    {
        "role": "Junior Python Developer",
        "company": "Ramognee Technologies Pvt. Ltd.",
        "note": "Deployed on the CERT-In project",
        "period": "Nov 2023 - Jun 2024",
        "points": [
            "Developed and maintained Django-based backend features and REST APIs for the CERT-In public website.",
            "Integrated Django CMS and Jinja templates to support dynamic content management.",
            "Resolved critical production issues, debugged backend functionality and supported live server releases.",
            "Developed APIs for third-party integrations and handled data validation and database operations.",
            "Coordinated with clients and team members to understand requirements and deliver backend changes.",
        ],
    },
    {
        "role": "Python Developer",
        "company": "Ramognee Technologies Pvt. Ltd.",
        "period": "Aug 2022 - Nov 2023",
        "points": [
            "Developed custom backend APIs using Python and Django for multiple client projects.",
            "Implemented CRUD operations, database models, validations and API integrations.",
            "Worked directly with stakeholders to understand requirements and translate them into backend functionality.",
            "Supported debugging, API testing and maintenance of existing applications.",
        ],
    },
]



SKILLS = [
    ("Programming Languages", [
        "Python",
        "SQL",
    ]),

    ("Frameworks & Libraries", [
        "Django",
        "Django REST Framework",
        "FastAPI",
        "Flask",
        "Jinja",
        "NumPy",
    ]),

    ("Databases & Analytics", [
        "PostgreSQL",
        "MySQL",
        "Apache Doris",
        "ClickHouse",
    ]),

    ("Backend Engineering", [
        "REST API Development",
        "Django ORM",
        "JWT Authentication",
        "Role-Based Access Control (RBAC)",
        "AES-GCM Encryption",
        "Query Optimisation",
        "Database Indexing",
        "Caching Strategies",
        "Pagination & Filtering",
        "Bulk Data Processing",
        "API Integrations",
        "Audit Logging",
    ]),

    ("Distributed Systems & Messaging", [
        "Celery",
        "Redis",
        "Apache Kafka",
        "Apache Flink CDC",
        "Background Task Processing",
        "Event-Driven Architecture",
    ]),

    ("DevOps & Infrastructure", [
        "Docker",
        "Nginx",
        "Gunicorn",
        "Linux",
        "Git",
        "GitHub",
        "SSL Configuration",
    ]),

    ("Testing & Development Tools", [
        "Pytest",
        "Locust",
        "Postman",
        "JIRA",
        "Django CMS",
        "API Documentation",
        "Debugging & Performance Profiling",
    ]),

    ("Third-Party Integrations", [
        "VirusTotal",
        "Shodan",
        "SecurityTrails",
        "URLScan",
        "WHOIS",
        "AbuseIPDB",
    ]),
]


EDUCATION = [
    {"degree": "Master of Computer Applications (MCA)", "school": "Mangalayatan University", "period": "In progress, expected 2027"},
    {"degree": "Bachelor of Computer Applications (BCA)", "school": "IGNOU", "period": ""},
]

# FLOW = [
#     {"name": "Nginx", "role": "Reverse proxy in front of the app"},
#     {"name": "Gunicorn", "role": "Application server running Django workers"},
#     {"name": "Django + DRF", "role": "REST APIs, JWT auth, RBAC, validation"},
#     {"name": "Redis", "role": "Caching for hot reads"},
#     {"name": "PostgreSQL", "role": "Source of truth with tuned queries"},
# ]
# FLOW_ASYNC = "Background work and event streams go through Celery workers and Apache Kafka."

FLOW = [
    {
        "name": "Nginx + Gunicorn",
        "role": "Reverse proxy, SSL termination and Django application server",
    },
    {
        "name": "Django + DRF",
        "role": "REST APIs, business logic, JWT authentication and RBAC",
    },
    {
        "name": "MySQL (OLTP)",
        "role": "Primary transactional database for incident and user management",
    },
    {
        "name": "Redis + Celery",
        "role": "Caching, background processing and OLTP-to-OLAP data synchronisation",
    },
    {
        "name": "Denormalized MySQL (OLAP)",
        "role": "Optimised read models for dashboards, analytics and reporting",
    },
]

FLOW_ASYNC = (
    "Celery workers handle background processing and synchronise "
    "data from the primary OLTP database to the denormalized OLAP "
    "database for faster analytical queries and reporting."
)


ROLES = ["Python Backend Engineer", "Django Specialist", "API & System Design Engineer", "Performance Optimisation"]

ABOUT_FULL = (
    "Backend developer with 4+ years of experience building and maintaining web applications "
    "and REST APIs. I have shipped high-availability platforms for government and enterprise "
    "clients, and I own projects from design through deployment. Day to day I work with Django "
    "and Django REST Framework, tune PostgreSQL queries, add Redis caching and containerise "
    "services with Docker. I also work with Celery and Apache Kafka, and I am comfortable "
    "gathering requirements directly from stakeholders and turning them into releases."
)

# STATS = [
#     {"num": "4+", "label": "Years of backend experience", "side": "l"},
#     {"num": "99%+", "label": "Uptime on high-traffic government apps", "side": "r"},
# ]
STATS = [
    {"num": "4+", "label": "Years of Backend Experience", "side": "l"},
    {"num": "2", "label": "Database Workload Layers (OLTP & OLAP)", "side": "r"},
]
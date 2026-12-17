
# 👻 Postmortem Ghost

### Engineering Incident Intelligence Platform

**Remember failures. Investigate incidents. Prevent recurrence.**

## Overview

Postmortem Ghost is an AI-powered engineering incident intelligence
platform that helps software teams preserve historical incident
knowledge, investigate recurring failures, and assess potential
deployment risks.

Unlike traditional incident documentation systems, Postmortem Ghost
uses persistent AI memory to retrieve relevant historical incidents,
identify possible root causes, and recommend previously successful
solutions.

## Problem Statement

Software engineering teams frequently encounter recurring production
failures because valuable troubleshooting knowledge is scattered
across documents, logs, and communication platforms.

Postmortem Ghost addresses this problem by transforming historical
incident records into reusable engineering intelligence.

## Key Features

### Incident Intelligence Dashboard
- Dynamic incident statistics
- Severity distribution visualization
- Service-wise incident analytics
- Severity-based filtering
- CSV report export
- Engineer feedback analytics

### Persistent Incident Memory
- Store historical engineering incidents
- Preserve root causes and resolutions
- Record previously unsuccessful fixes
- Retrieve relevant historical knowledge

### AI Incident Investigator
- Identify similar historical incidents
- Suggest possible root causes
- Identify previously failed troubleshooting attempts
- Recommend historically successful resolutions

### Deployment Risk Analysis
- Analyze proposed code and configuration changes
- Identify potential deployment risks
- Correlate proposed changes with historical failures
- Generate AI-assisted risk assessment reports

### Feedback and Learning
- Collect engineer evaluations
- Record successful and unsuccessful outcomes
- Preserve feedback for future AI investigations
- Monitor recommendation usefulness

### Access Control
- Password-protected admin access
- Read-only guest mode
- Restricted incident and feedback submission
- Session-based authentication
- Secure environment-based password configuration
- Admin logout functionality

## System Architecture

```mermaid
flowchart TD
    A[Software Engineer] --> B[Streamlit Interface]
    B --> C[Application Logic]
    C --> D[Hindsight Memory Engine]
    C --> E[Supabase PostgreSQL Database]
    D --> F[Historical Memory Retrieval]
    D --> G[AI Reasoning]
    F --> H[Incident Analysis]
    G --> H
    G --> I[Risk Assessment]
    E --> J[Pandas Analytics]
    J --> K[Plotly Dashboard]
    H --> B
    I --> B
    K --> B
    B --> L[Engineer Feedback]
    L --> C
```

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Application development |
| Streamlit | User interface |
| Hindsight | Persistent AI memory and reasoning |
| Supabase PostgreSQL | Persistent cloud-based structured data storage |
| Pandas | Data processing and analytics |
| Plotly | Interactive data visualization |
| python-dotenv | Environment configuration |
| CSS | Custom interface styling |

## Project Structure

```text
Postmortem-Ghost/
├── .streamlit/
│   └── config.toml
├── app.py
├── database.py
├── hindsight_service.py
├── test_hindsight.py
├── test_supabase.py
├── requirements.txt
├── .gitignore
└── README.md
```

Structured incident and feedback records are stored in Supabase
PostgreSQL. Environment credentials and local backup database
files are excluded from version control.

## Installation and Setup

### 1. Create a virtual environment

```bash
python -m venv venv
```

### 2. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

Configure Hindsight and Supabase credentials in the `.env` file.

```env
HINDSIGHT_BASE_URL=your_hindsight_url
HINDSIGHT_API_KEY=your_hindsight_api_key
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key
ADMIN_PASSWORD=your_admin_password
```

Never commit API keys or other credentials to GitHub.


### 5. Verify cloud database connectivity

```bash
python database.py
```

### 6. Run the application

```bash
python -m streamlit run app.py
```

Open the application at:

http://localhost:8501

## Application Workflow

1. Engineers submit historical incident details.
2. Incident knowledge is stored in Hindsight.
3. Structured records are stored in Supabase PostgreSQL.
4. Engineers describe a new technical issue.
5. Relevant historical memories are retrieved.
6. AI generates an incident investigation report.
7. Proposed deployment changes are assessed for risk.
8. Engineer feedback is stored for future retrieval.
9. The dashboard visualizes engineering outcomes.

## Use Cases

- Production incident investigation
- Recurring software failure prevention
- Engineering knowledge management
- Deployment risk assessment
- DevOps and SRE assistance
- Developer onboarding
- Postmortem documentation

## Advantages

- Reduces repeated troubleshooting efforts
- Preserves organizational engineering knowledge
- Supports evidence-informed deployment decisions
- Provides centralized incident analytics
- Incorporates historical engineer feedback

## Current Limitations

- AI-generated recommendations require human verification.
- Cloud database and AI memory operations require internet connectivity.
- Basic password-based admin authentication is implemented.
- Individual user accounts and advanced role-based access
  control are not yet supported.
- Hindsight and Supabase PostgreSQL writes are not transactionally synchronized.
- Real-world prediction accuracy has not been established.
- Current demonstration incidents are simulated.

## Future Scope

- GitHub pull request integration
- Automated incident ingestion
- Real-time application log analysis
- Slack and Microsoft Teams integration
- Role-based access control
- Multi-organization support
- Automated incident similarity scoring
- Automated database backup and recovery
- CI/CD pipeline risk assessment
- Automated postmortem report generation

## Project Status

Functional engineering intelligence prototype.

Core incident storage, historical memory retrieval, AI investigation,
risk assessment, feedback collection, and dashboard analytics
have been implemented.

## Live Demo

[Launch Postmortem Ghost](https://postmortem-ghost-nr7xvntcgwz6ylnwtyhtjj.streamlit.app/)

Guest users can explore the dashboard in read-only mode.
Administrative operations require authentication.

## Acknowledgements

- Hindsight
- Streamlit
- Plotly
- Pandas
- Python
- Supabase

---

**Postmortem Ghost — Turning past failures into future intelligence.**

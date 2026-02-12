# Drone Operations Coordinator AI Agent

## Overview

The Drone Operations Coordinator AI Agent is a cloud-hosted conversational system designed to automate pilot scheduling, drone fleet management, mission assignments, and operational conflict detection.

Built to reduce manual coordination overhead, the agent intelligently matches pilots and drones to mission requirements while enforcing safety constraints such as certification checks, maintenance status, location compatibility, and scheduling conflicts.

The system integrates with Google Sheets for real-time operational data and is deployed as a live Streamlit application.

---

## Live Application

**Hosted Prototype:** *(https://huggingface.co/spaces/Harsha-1/drone-operations-ai)*

Example queries:

* `show available pilots`
* `find available drones in Bangalore`
* `recommend assignment for PRJ002`
* `check conflicts`

---

## Application Preview

### Conversational Drone Operations Agent
![App UI](screenshots/app-ui.png)

### Pilot Availability Query
![Pilot Query](screenshots/pilot-query.png)

### Intelligent Assignment Recommendation
![Assignment Engine](screenshots/assignment-engine.png)


---

## Key Capabilities

### Pilot Roster Management

* Query pilots by skill, certification, and location
* View availability and current assignments
* Update pilot status with real-time Google Sheets synchronization

---

### Intelligent Assignment Engine

* Matches pilots and drones based on mission requirements
* Prevents unsafe assignments through validation checks
* Writes assignments back to the operational datastore
* Supports rapid reassignment workflows

---

### Drone Fleet Management

* Filter drones by capability and location
* Track deployment status
* Automatically block drones due for maintenance

---

### Conflict Detection & Prevention

The system proactively validates assignments to prevent:

* Pilot double-booking
* Certification mismatches
* Location incompatibilities
* Drone maintenance conflicts

This prioritizes operational reliability over reactive error handling.

---

### Conversational Interface

Users interact with the system through natural-language queries via Streamlit, enabling fast operational decision-making without navigating spreadsheets manually.

---

## Architecture Overview

```
app.py            → Streamlit conversational UI  
agent.py          → Intent routing and orchestration  

tools/
 ├── sheets.py     → Secure Google Sheets integration  
 ├── roster.py     → Pilot management  
 ├── drones.py     → Fleet queries & maintenance checks  
 ├── assignment.py → Intelligent mission matching  
 └── conflicts.py  → Scheduling conflict detection  
```

---

## Engineering Highlights

### Secure Credential Handling

The application supports environment-based authentication:

* **Cloud:** Uses encrypted secrets for Google credentials
* **Local:** Falls back to `credentials.json` for development

This mirrors production deployment patterns.

---

### Modular Backend Design

Each operational domain is isolated into dedicated modules, improving:

* Maintainability
* Testability
* Debugging speed
* Scalability

---

### Stateful Operations

Assignments are persisted to Google Sheets, transforming the agent from a recommendation tool into an execution-ready coordination platform.

---

## Tech Stack

**Frontend**

* Streamlit

**Backend**

* Python
* Pandas

**Cloud & Integrations**

* Google Sheets API
* OAuth2 Service Accounts
* HuggingFace Spaces (Docker deployment)

---

## Running Locally

### 1. Install Dependencies

```
pip install -r requirements.txt
```

### 2. Add Credentials

Place `credentials.json` in the project root.

### 3. Start the Application

```
streamlit run app.py
```

---

## Deployment

The application is containerized and deployed on HuggingFace Spaces, ensuring it is publicly accessible without local setup.

---

## Future Enhancements

* LLM-powered conversational understanding
* Automated alerts for conflicts and maintenance risks
* Priority-aware scheduling
* Optimization algorithms for fleet utilization
* Role-based access control

---

## Author

**Harsha**

---

## Final Note

This project emphasizes reliability, clarity, and real-world applicability while balancing engineering discipline with pragmatic decision-making under tight time constraints.

# FastAPI Demo - For learning FastAPI
## Overview
This is a simple FastAPI backend built to learn FastAPI. The goal is to learn and understand how a Python API backend is structured and how the requests and responses. 
## Setup Instructions
1. Clone the repository
```bash
git clone <repo-url>
cd fastapi-demo
```
2. Create virtual environment
```bash
python3 -m venv venv
```
3. Activate virtual environment - Mac/Linux
```bash
source venv/bin/activate
```
4. Install dependencies
```bash
pip install fastapi uvicorn
```

## Running the Application
While the virtual environment is activated and we are in the project root we will the command below.
```bash
uvicorn main:app --reload
```

## Endpoints Available
Root Endpoint  
GET /
```json
{
    "message": "Hello, World!"
}
```
Task Endpoint  
GET /task/{task_id}
```json
"task_id": 1,
"task": "Task number 1"
```

FastAPI will also automatically generate documentation that can be found at:  
/docs  
/redoc  
Example: http:/yourip:8000/doc  

## Commands
To start virtual environment, in bash(Mac/Linux):
```bash
source venv/bin/activate
```
To start FastAPI Server
```bash
uvicorn main:app --reload
```
To stop the server:
```
CTRL + C
```
**THIS ONLY STOPS SERVER, VIRTUAL ENVIRONMENT STILL ACTIVE**

To exit virtual environment, in terminal:
```
deactivate
```
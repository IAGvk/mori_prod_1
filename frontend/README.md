# Project Title
ai-first strategies

## Table of Contents

## Technologies

- **Frontend**: React
  - Node.js version: 18.18
- **Backend**: Python
  - Python version: 3.9.20

  ## Installation

### Backend Setup

    Clone the repository:
    cd backend
    python -m venv venv
    pip install -r requirements.txt
    uvicorn main:app --reload

### Frontend Setup

    Clone the repository:
    cd frontend
    npm install
    npm start

## Docker Setup

### Build and Run with Docker Compose

To build and run both the frontend and backend services using Docker Compose, follow these steps:

1. **Ensure Docker and Docker Compose are installed** on your machine.

2. **From the project root directory**, run the following command to build the images and start the containers:

  1. **Navigate to the backend directory**:
      
      ```bash
      cd backend
      docker build -t backend:latest .
      docker run -idt -p 8000:8000 backend:latest

  2. **Navigate to the frontend directory**:

      ```bash
      cd frontend
      docker build -t frontend:latest .
      docker run -idt -p 3000:3000 frontend:latest

**OR**

  1. **Navigate to the root directory**:

      ```bash
      cd mori_v1
      docker-compose up --build

### Local Azure OpenAI authentication with personal credentials in docker

Make sure you have access to Azure console and the openai endpoint. Run this in your local. 
```shell
az login
```

Docker compose would map the credentials in your local to the container. 


### Folder structure

```shell
/project-root
    |-- Readme.md
    |-- docker-compose.yml
    |-- /backend
    |   |-- venv/
    |   |-- main.py 
    |   |-- Dockerfile  
    |   |-- requirements.txt
    |
    |-- /frontend
    |   |-- node_modules/
    |   |-- src/
    |   |-- public/
    |   |-- Dockerfile
    |   |-- package.json
```




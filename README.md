# 🎬 Movie Management Application

A Movie Management Application developed as a hands-on project to practise application setup, containerization, and DevOps fundamentals.

## 📌 Project Overview

This project provides a simple movie management interface where users can view movie information and interact with movie-related features.

The project is part of my continuous learning journey towards becoming a DevOps Engineer, focusing on application environments, Docker, Linux, and deployment practices.

## 🚀 Features

- Display movie information.
- View movie details such as title, release date, director, cast, budget, duration, and rating.
- Movie-related booking and save functionality.
- Frontend-based movie data management.
- PostgreSQL development database environment.

**Note:** Movie records are currently managed by the frontend. PostgreSQL is available in the development environment, but the movie records are not currently persisted through a verified database integration.

## 🛠️ Technologies Used

| Technology         | Purpose                                    |
| ------------------ | ------------------------------------------ |
| Frontend framework | User interface                             |
| Docker             | Application containerization               |
| Docker Compose     | Container environment management (if used) |
| PostgreSQL         | Database development environment           |
| Git                | Version control                            |
| GitHub             | Source code management                     |

*Update the frontend framework and Docker Compose entries to match your actual implementation.*

## 🏗️ Project Architecture

```text
          User
           |
           v
    Movie Application
           |
           v
    Frontend Interface
           |
           v
   Movie Data Management

   PostgreSQL Environment
   (Development database)
```

## 📂 Project Structure

```text
movie-management/
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── database/
│
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .env.example
└── README.md
```

*Adjust this structure to match the actual files in your repository.*

## 🐳 Docker Implementation

Docker was used as part of the application containerization practice.

Key areas of practice:

- Building Docker images.
- Understanding Docker image layers.
- Running application containers.
- Managing container lifecycle.
- Working with environment variables.
- Running PostgreSQL in a container.
- Exploring Docker Compose for managing services.

## ⚙️ Running the Project

Clone the repository:

```bash
git clone https://github.com/Ninja-server/DBMS-movie-app.git
cd DBMS
```

If your project uses Docker Compose:

```bash
docker compose up -d --build
```

Verify running containers:

```bash
docker compose ps
```

View application logs:

```bash
docker compose logs -f
```

Stop the containers:

```bash
docker compose down
```

Access the application using the configured frontend port.

## 📸 Application Screenshots

<img width="1771" height="964" alt="image" src="https://github.com/user-attachments/assets/a27d039e-6c20-4703-8fe0-0ea866f4a8b1" />

<img width="962" height="250" alt="image" src="https://github.com/user-attachments/assets/298497ac-61c4-4140-a1aa-2b46959e2bb9" />

<img width="962" height="233" alt="image" src="https://github.com/user-attachments/assets/565d8c76-cd7e-4d42-98a1-f45f42caf31c" />


Screenshots of the application and container environment will be added here.

## 🎯 Key Learning Outcomes

Through this project, I practised:

- Understanding application structure.
- Working with frontend application components.
- Understanding database environments.
- Building and running Docker containers.
- Managing application environments.
- Troubleshooting application and container issues.
- Using GitHub to maintain project source code
- Store movie and booking records persistently.
- Implement PostgreSQL database connectivity.
- Implement multi-stage Docker builds.
- Deploy the application on AWS.
  
## 🔮 Future Improvements

- Integrate frontend with a Node.js REST API.
- Improve deployment automation.
- Implement CI/CD using Jenkins.


## 👨‍💻 About Me

I am a Linux System Administrator transitioning towards DevOps Engineering.

I am continuously developing practical skills in:

- Linux Administration
- Docker & Docker Compose
- Ansible
- AWS Cloud
- Terraform
- Jenkins & CI/CD
- Prometheus & Grafana

I believe in learning through hands-on implementation, troubleshooting, and continuous improvement.

**I am actively looking for DevOps Engineer.**

Feel free to explore this project and share your feedback!

⭐ If you find this project useful, consider giving it a star.

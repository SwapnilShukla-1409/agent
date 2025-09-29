# 📊 AI Data Agent

AI Data Agent is a conversational platform that allows users to upload Excel files and ask complex business questions in natural language. The application analyzes the data and responds with insights, tables, and relevant charts.

![AI Data Agent Interface](https://i.imgur.com/your-screenshot-url.png)

This project was built as a full-stack solution demonstrating advanced data cleaning, AI-powered query generation, and dynamic data visualization.

---
## ✨ Features

- **File Upload**: Accepts any Excel file (`.xls`, `.xlsx`).
- **Automated Data Cleaning**: Automatically handles inconsistent formatting, missing values, and unnamed columns upon upload.
- **Conversational AI**: Users can ask questions in plain English.
- **Insight Generation**: The AI agent generates not just data, but also:
    - Executable SQL queries.
    - Narrative summaries of the findings.
    - Suggestions for appropriate chart types.
- **Dynamic Visualizations**: Renders results as clean tables or interactive charts (bar, line, pie).
- **Dockerized**: Fully containerized for easy setup and deployment.

---
## 🛠️ Tech Stack

- **Frontend**: React.js, Chart.js, Axios
- **Backend**: Python, Flask, Pandas, SQLAlchemy
- **AI**: Google Gemini API
- **Database**: PostgreSQL (for deployment), SQLite (for local development)
- **Deployment**: Docker, Render (Backend & DB), Vercel/Netlify (Frontend)

---
## 🚀 Getting Started

These instructions will get you a copy of the project up and running on your local machine for development and testing purposes.

### Prerequisites

- [Docker](https://www.docker.com/products/docker-desktop/) and Docker Compose
- A [Google Gemini API Key](https://aistudio.google.com/)

### Local Installation & Setup

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/ai-data-agent-project.git](https://github.com/your-username/ai-data-agent-project.git)
    cd ai-data-agent-project
    ```

2.  **Configure Environment Variables:**
    - Navigate to the `backend` folder.
    - Create a file named `.env`.
    - Add your Gemini API key to the file:
        ```
        GEMINI_API_KEY="YOUR_API_KEY_HERE"
        ```

3.  **Build and Run with Docker Compose:**
    - From the project's **root directory**, run the following command:
        ```bash
        docker-compose up --build
        ```
    - This will build the Docker images for both the frontend and backend and start the services.

4.  **Access the Application:**
    - Open your web browser and navigate to `http://localhost:3000`.

---
## ☁️ Deployment

This application is configured for deployment on Render and Vercel/Netlify.

1.  **Prepare the Code**:
    - Modify `backend/app.py` to use a PostgreSQL `DATABASE_URI` from an environment variable.
    - Modify `frontend/src/App.js` to use a `REACT_APP_API_URL` from an environment variable.

2.  **Push to GitHub**: Push your finalized code to a GitHub repository.

3.  **Deploy Backend & Database on Render**:
    - Create a PostgreSQL database on Render.
    - Create a Web Service on Render, pointing to your GitHub repo.
    - Set the **Root Directory** to `backend` and the **Environment** to `Docker`.
    - Add your `GEMINI_API_KEY` and the `DATABASE_URI` (from your Render DB) as environment variables.

4.  **Deploy Frontend on Vercel/Netlify**:
    - Create a new project from your GitHub repository.
    - Add a `REACT_APP_API_URL` environment variable and set its value to your live Render backend URL.
    - Deploy.

---
## 📖 How to Use

1.  **Upload Data**: Click "Choose Excel File" to select an `.xlsx` or `.xls` file from your computer, then click "Upload & Clean Data".
2.  **Ask a Question**: Type a question about your data into the text box (e.g., "What is the total sales per country?").
3.  **Get Analysis**: Click "Get Analysis" to receive a response, which will include a summary, a data table or chart, and the underlying SQL query.
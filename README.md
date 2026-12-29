# StudyMate AI — RAG Academic Assistant

StudyMate AI is a web-based academic assistant designed to help students find academic information through natural language queries.

The application uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from academic documents before generating responses, rather than relying solely on the language model's existing knowledge.

This project was developed to explore AI integration, workflow development, REST API communication, and vector databases.

## Application Preview

![StudyMate AI](screenshots/web-preview.png)

## Features

- Natural language academic question answering
- Document-based information retrieval
- AI workflow integration using Langflow
- Semantic search through a vector database
- REST API integration with a Python Flask backend
- Interactive web-based chat interface
- Environment variable configuration for API credentials

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework and API endpoint |
| HTML | Web page structure |
| CSS | User interface styling |
| JavaScript | Frontend interaction and API requests |
| Langflow | AI workflow development |
| Google Gemini | Large Language Model (LLM) |
| Astra DB | Vector database |
| NVIDIA NV-EmbedQA E5 v5 | Text embedding model |
| REST API | Communication between the backend and Langflow |
| python-dotenv | Environment variable management |

## System Architecture

The application consists of three main layers: the frontend, the Flask backend, and the RAG workflow.

```mermaid
flowchart TD
    A[User] --> B[Web Interface]
    B -->|HTTP POST Request| C[Flask Backend]
    C -->|REST API| D[Langflow Workflow]
    D --> E[Astra DB Vector Search]
    E -->|Retrieved Context| F[Prompt Template]
    D -->|User Question| F
    F --> G[Google Gemini]
    G --> H[Chat Output]
    H --> C
    C -->|JSON Response| B
```

## How RAG Works

The system consists of two main processes: document indexing and information retrieval.

### 1. Document Indexing

Academic documents are processed and stored in the vector database.

1. Academic documents are loaded into Langflow.
2. Text is divided into smaller chunks.
3. Text chunks are converted into vector embeddings.
4. The embeddings and associated text are stored in Astra DB.

### 2. Information Retrieval and Response Generation

When a user submits a question:

1. The frontend sends the question to the Flask backend.
2. Flask forwards the question to the Langflow API.
3. Astra DB retrieves relevant information using semantic similarity.
4. The retrieved information and user question are passed to the prompt.
5. Gemini generates a response based on the provided context.
6. The response is returned to the web interface.

## Langflow Workflow

Langflow is used to manage document processing, information retrieval, prompt configuration, and language model integration.

![Langflow RAG Workflow](screenshots/rag-workflow.png)

## Vector Database

Astra DB is used to store academic document embeddings and retrieve relevant information through semantic search.

### Database Configuration

| Parameter | Configuration |
|---|---|
| Collection | academic_docs |
| Embedding Model | NVIDIA NV-EmbedQA E5 v5 |
| Vector Dimensions | 1024 |
| Similarity Metric | Cosine Similarity |
| Reranking Model | NVIDIA Llama 3.2 NV-RerankQA 1B v2 |

![Astra DB Vector Database](screenshots/vector-database.png)

## REST API Integration

The Python Flask backend acts as an intermediary between the web interface and the Langflow workflow.

The frontend sends a POST request to the following endpoint:

```http
POST /api/chat
```

Example request:

```json
{
    "message": "Kapan jadwal UAS?"
}
```

The backend forwards the question to Langflow and returns the generated answer to the frontend.

Example response:

```json
{
    "answer": "Ujian Akhir Semester dilaksanakan pada 9–20 Februari 2027."
}
```

API credentials are managed through environment variables instead of being exposed in the frontend.

## API Testing

The Langflow API was tested using a separate Python script before being integrated with the web application.

The successful test returned an HTTP 200 status and an academic answer from the workflow.

![API Testing](screenshots/api-testing.png)

## Project Structure

```text
StudyMate-AI/
├── screenshots/
│   ├── api-testing.png
│   ├── rag-workflow.png
│   ├── vector-database.png
│   └── web-preview.png
├── static/
│   ├── script.js
│   └── style.css
├── templates/
│   └── index.html
├── .gitignore
├── app.py
├── requirements.txt
├── test_api.py
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/andiniiadeliaa/StudyMate-AI.git
cd StudyMate-AI
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file in the root directory.

```env
LANGFLOW_URL=http://127.0.0.1:7860/api/v2/workflows
LANGFLOW_API_KEY=your_api_key
LANGFLOW_FLOW_ID=your_flow_id
```

A configured Langflow workflow, Astra DB collection, and Gemini API credentials are required to run the application.

### 4. Test the API connection

```bash
python test_api.py
```

### 5. Run the application

Make sure Langflow is running before starting the Flask backend.

```bash
python app.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

## Current Limitations

- Responses depend on the available academic documents.
- API usage is subject to Gemini rate limits and quotas.
- Retrieval accuracy may vary depending on the user's question.
- The application currently runs in a local development environment.
- AI-generated responses may require verification against official academic information.

## Future Improvements

- Cloud deployment
- Improved API error handling
- Source references in AI responses
- Conversation history
- Expanded academic knowledge base
- Improved retrieval accuracy

## Learning Outcomes

Through this project, I gained practical experience in:

- Retrieval-Augmented Generation (RAG)
- AI workflow development
- Vector embeddings and semantic search
- REST API integration
- Frontend and backend communication
- Environment variable management
- API testing and debugging

## Author

Andini Adelia Putri

Information Systems Student — Universitas Gunadarma

- [GitHub](https://github.com/andiniiadeliaa)
- [LinkedIn](https://linkedin.com/in/andiniiadeliaaa)

---

This is an independent learning project and is not an official academic information system of Universitas Gunadarma.

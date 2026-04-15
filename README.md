# LangChain Reactive Agent with Groq & Vector DB

A production-ready reactive agent that reasons about which tool to use based on user queries. Uses Groq for fast LLM inference and Chroma for vector DB storage.

## Architecture

```
User Query
    ↓
[Router] → Analyzes query using LLM
    ↓
[Tool Selection] → Decides which tool to use
    ↓
[Tool Execution] → Runs selected tool
    ↓
[Vector DB] → Stores query & response
    ↓
Response to User
```

## Tools Available

### 1. Notes Generator
- **Purpose**: Generate structured, comprehensive notes from topics
- **Use Cases**: Summarizing content, creating study notes, condensing information
- **Output**: Well-organized notes with overview, key points, and summary

### 2. Question Generator
- **Purpose**: Generate relevant questions based on content
- **Use Cases**: Creating quizzes, testing knowledge, generating practice questions
- **Output**: Numbered, progressive difficulty questions

## Project Structure

```
riya-react-agent/
├── main.py                 # Entry point (CLI & API)
├── routes.py              # Flask API routes
├── controller.py          # Main controller with business logic
├── router.py              # Tool routing/decision logic
├── config.py              # LLM configuration (Groq)
├── vector_db.py           # Vector database (Chroma)
├── tools/
│   ├── notes_generator.py  # Notes generation tool
│   └── question_generator.py  # Question generation tool
├── requirements.txt
├── .env.example
└── README.md
```

## Setup

1. **Install dependencies**:
```bash
pip install -r requirements.txt
```

2. **Configure environment**:
```bash
copy .env.example .env
# Edit .env and add your GROQ_API_KEY
```

Get a free Groq API key: https://console.groq.com

3. **Run the application**:

### CLI Mode (Interactive)
```bash
python main.py
```

### API Mode (REST endpoints)
```bash
python main.py api
```

## API Endpoints

### 1. Process Query
```bash
POST /api/query
Content-Type: application/json

{
    "query": "Generate notes about machine learning"
}
```

**Response**:
```json
{
    "success": true,
    "user_query": "Generate notes about machine learning",
    "tool_used": "notes_generator",
    "tool_reasoning": "User asked for notes...",
    "output": "...",
    "interaction_id": "uuid",
    "metadata": {...}
}
```

### 2. Get Available Tools
```bash
GET /api/tools
```

### 3. Get All Interactions
```bash
GET /api/history
```

### 4. Get Similar Interactions
```bash
POST /api/similar
Content-Type: application/json

{
    "query": "machine learning notes"
}
```

### 5. Get Agent Info
```bash
GET /api/info
```

### 6. Health Check
```bash
GET /health
```

## How It Works

### Reasoning Process
1. **Query Received**: User provides input
2. **Analysis**: Router uses Groq LLM to analyze the query
3. **Decision**: LLM decides which tool is appropriate
4. **Execution**: Selected tool processes the input
5. **Storage**: Result stored in vector DB (Chroma)
6. **Response**: Output returned with metadata

### Tools Configuration

Each tool:
- Has a distinct purpose
- Uses Groq LLM for generation
- Includes custom prompts
- Returns structured output

### Vector DB Storage

Stores:
- Original query
- Generated response
- Tool used
- Timestamp
- Metadata

Enables:
- Similarity search for past interactions
- Interaction history tracking
- Learning from patterns

## CLI Commands

```
exit        → Quit the application
history     → View all interactions
tools       → List available tools
your query  → Send a query to the agent
```

## Example Usage

### CLI
```bash
You: Generate notes about Python decorators

[Tool Used: notes_generator]
[Reasoning: User asked for notes on a specific topic]

1. Overview
   Python decorators are functions that modify or enhance functions or classes...

2. Key Points
   - Decorators use @ symbol
   - They wrap functions
   - Used for logging, authentication, etc.

...
```

### API
```bash
curl -X POST http://localhost:5000/api/query \
  -H "Content-Type: application/json" \
  -d '{"query": "Create questions about React"}'
```

## Configuration

### LLM Settings (config.py)
- **Provider**: Groq
- **Model**: mixtral-8x7b-32768
- **Temperature**: 0.7
- **Max Tokens**: 1024

### Vector DB Settings (vector_db.py)
- **Type**: Chroma (Ephemeral/In-memory)
- **Collection**: agent_interactions
- **Similarity**: Cosine distance

## Key Features

✅ **Intelligent Tool Selection** - LLM decides which tool to use
✅ **Two Specialized Tools** - Notes & Questions generation
✅ **Vector Database** - Stores and retrieves interactions
✅ **Groq Integration** - Fast LLM inference
✅ **REST API** - Easy integration
✅ **CLI Interface** - Interactive usage
✅ **History Tracking** - All interactions stored
✅ **Similarity Search** - Find related past queries

## Technologies Used

- **LLM**: Groq (mixtral-8x7b-32768)
- **Framework**: LangChain
- **Vector DB**: Chroma
- **API**: Flask
- **Language**: Python 3.8+

## Future Enhancements

- Add more tools (code generator, summarizer, etc.)
- Persistent vector DB (Pinecone, Weaviate)
- Authentication & rate limiting
- Caching layer
- Analytics dashboard
- Multi-language support


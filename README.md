# 🎓 Smart Code Mentor: Multi-Agent Code Review & Optimization

A sophisticated AI-powered code analysis system that uses a **multi-agent architecture** to provide comprehensive code reviews. Built with Claude 3.5 Sonnet and the Anthropic SDK, Smart Code Mentor deploys four specialized AI agents that work in concert to analyze, document, test, and optimize source code.

---

## 📋 Problem Statement

Developers face several challenges when writing code:

1. **Manual Code Review Bottleneck**: Code reviews are time-consuming and inconsistent
2. **Documentation Gaps**: Developers struggle to maintain adequate documentation
3. **Test Coverage Issues**: Identifying what to test and how is challenging
4. **Performance Blindspots**: Performance issues go unnoticed during development
5. **Knowledge Silos**: Junior developers lack mentorship for code quality best practices

**Solution**: Smart Code Mentor automates these processes using a team of specialized AI agents that provide actionable, prioritized feedback.

---

## ✨ Key Features

### 🤖 Multi-Agent Architecture
Four specialized agents work in parallel:

1. **Code Review Agent** 🔍
   - Identifies bugs, logic errors, and potential runtime issues
   - Detects security vulnerabilities (SQL injection, XSS, insecure deserialization, etc.)
   - Assesses code quality and maintainability
   - Prioritizes findings by severity (CRITICAL → LOW)

2. **Documentation Agent** 📚
   - Generates meaningful inline comments explaining the "why" not just the "what"
   - Creates comprehensive docstrings and function documentation
   - Suggests README sections and API documentation structure
   - Provides documentation examples

3. **Test Agent** ✅
   - Identifies critical areas that need testing
   - Generates specific unit test cases with sample data
   - Recommends test coverage improvements
   - Suggests edge cases and integration test scenarios

4. **Optimization Agent** ⚡
   - Identifies performance bottlenecks
   - Suggests algorithmic improvements and refactoring opportunities
   - Recommends design pattern implementations
   - Prioritizes improvements by impact vs. effort

### 🔐 Security Features
- **Rate Limiting**: Prevents abuse (10 requests per minute per client)
- **Input Validation**: Code size limits, type checking, sanitization
- **Security Headers**: CORS, X-Frame-Options, XSS Protection, HSTS
- **No Secrets in Code**: All API keys handled via environment variables
- **Logging & Monitoring**: Comprehensive request and error logging
- **Error Handling**: Graceful error messages without exposing internals

### 🚀 Deployment Ready
- FastAPI for REST API with auto-generated OpenAPI docs
- Rate limiting and middleware support
- Docker-ready configuration
- Environment variable management
- Production-grade error handling

### 🔌 MCP Server Integration
- Tool use capabilities for GitHub repository access
- Extensible architecture for adding more external tools
- Structured tool definitions and execution framework

---

## 🏗️ Architecture

### System Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    USER INPUT (Code)                         │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│            Orchestrator Agent (Coordinator)                  │
│  - Routes code to specialist agents                          │
│  - Manages multi-turn conversation context                   │
│  - Aggregates results from all agents                        │
└────┬─────────────┬──────────────┬─────────────┬────────────┘
     │             │              │             │
     ▼             ▼              ▼             ▼
┌─────────┐ ┌──────────┐  ┌────────┐  ┌──────────────┐
│ Review  │ │Document. │  │ Tests  │  │Optimization │
│ Agent   │ │ Agent    │  │ Agent  │  │   Agent     │
│ 🔍      │ │ 📚       │  │ ✅     │  │ ⚡          │
└────┬────┘ └────┬─────┘  └───┬────┘  └──────┬──────┘
     │           │            │             │
     └───────────┴────────────┴─────────────┘
              │
              ▼
    ┌──────────────────────┐
    │ Result Aggregation   │
    │ Summary Generation   │
    │ Formatting           │
    └──────────┬───────────┘
               │
               ▼
       ┌──────────────────┐
       │  User Output     │
       │  Report          │
       └──────────────────┘
```

### Key Concepts Demonstrated

1. **Multi-Agent System (ADK)** ✓
   - Four independent agents with specialized roles
   - Orchestrator coordinates and manages communication
   - Shared conversation history for context continuity

2. **MCP Server Integration** ✓
   - Defined tool schemas and execution framework
   - GitHub repository access capabilities
   - Extensible tool registry

3. **Security Features** ✓
   - Rate limiting, input validation
   - Security headers, no secrets in code
   - Error handling and monitoring

4. **Deployability** ✓
   - FastAPI REST API with auto-generated docs
   - Docker-ready configuration
   - Production-grade error handling and logging

5. **Agent Skills** ✓
   - Specialized agents with different system prompts and instructions
   - Tool use capabilities via MCP
   - Multi-turn conversation management

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Anthropic API Key (get it from [console.anthropic.com](https://console.anthropic.com))
- pip or poetry for package management

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/smart-code-mentor.git
   cd smart-code-mentor
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   # Create .env file in project root
   echo "ANTHROPIC_API_KEY=your-api-key-here" > .env
   ```

### Running the Application

#### Option 1: CLI Analysis (Simple)
```bash
python orchestrator.py
```

This runs the demo which analyzes sample Python code and displays comprehensive analysis from all four agents.

#### Option 2: Web API (Production)
```bash
# Install uvicorn if not already installed
pip install uvicorn

# Run the FastAPI server
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

Then visit:
- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health
- **API Root**: http://localhost:8000/

#### Option 3: Analyzing Your Own Code
Create a Python script:

```python
from orchestrator import CodeMentorOrchestrator

# Your code to analyze
my_code = '''
def process_data(data):
    for i in range(len(data)):
        data[i] = data[i] * 2
    return data
'''

# Run analysis
mentor = CodeMentorOrchestrator()
results = mentor.analyze_code(my_code, language="python")

# Print results
print(results["review"])
print(results["documentation"])
print(results["tests"])
print(results["optimization"])
```

---

## 📊 API Usage Examples

### Example 1: Analyze Code via REST API

```bash
curl -X POST "http://localhost:8000/analyze" \
  -H "Content-Type: application/json" \
  -d '{
    "code": "def hello():\n    print(\"hello world\")",
    "language": "python",
    "include_summary": true
  }'
```

### Example 2: Using Python Requests

```python
import requests

code = """
def calculate_average(numbers):
    total = sum(numbers)
    return total / len(numbers)
"""

response = requests.post(
    "http://localhost:8000/analyze",
    json={
        "code": code,
        "language": "python",
        "include_summary": True
    }
)

print(response.json())
```

### Example 3: Batch Analysis

```python
import requests

snippets = [
    {"code": "snippet1", "language": "python"},
    {"code": "snippet2", "language": "javascript"},
]

response = requests.post(
    "http://localhost:8000/analyze-batch",
    json=snippets
)

print(response.json())
```

---

## 🏭 Production Deployment

### Docker Deployment

1. **Create Dockerfile** (example provided in repo)
   ```dockerfile
   FROM python:3.11-slim
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install -r requirements.txt
   COPY . .
   CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
   ```

2. **Build and run**
   ```bash
   docker build -t smart-code-mentor .
   docker run -e ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY -p 8000:8000 smart-code-mentor
   ```

### Environment Variables

```bash
# Required
ANTHROPIC_API_KEY=your-anthropic-api-key

# Optional
LOG_LEVEL=INFO
MAX_CODE_LENGTH=50000
RATE_LIMIT_REQUESTS=10
RATE_LIMIT_WINDOW=60
```

---

## 📈 Performance Metrics

Typical analysis times on a single code snippet:
- **Code Review**: ~2-3 seconds
- **Documentation**: ~1-2 seconds
- **Test Generation**: ~2-3 seconds
- **Optimization**: ~2-3 seconds
- **Summary Generation**: ~1-2 seconds

**Total**: ~8-13 seconds for comprehensive analysis of a typical function

---

## 🔄 Conversation Management

The orchestrator maintains conversation history for context-aware analysis:

```python
# Messages are stored in conversation_history
# This allows agents to reference previous analysis
# and provide more coherent, context-aware feedback

orchestrator.conversation_history = [
    {"role": "user", "content": "initial analysis request"},
    {"role": "assistant", "content": "initial response"},
    {"role": "user", "content": "follow-up question"},
    {"role": "assistant", "content": "context-aware response"}
]
```

---

## 🧪 Testing

```bash
# Run basic tests
python -m pytest tests/ -v

# Run with coverage
python -m pytest tests/ --cov=.

# Test specific module
python -m pytest tests/test_orchestrator.py -v
```

---

## 📚 Key Technologies

- **Claude 3.5 Sonnet**: Anthropic's most capable model for agent reasoning
- **Anthropic SDK**: Official Python SDK for Claude API
- **FastAPI**: Modern, fast web framework for Python
- **Pydantic**: Data validation using Python type hints
- **CORS Middleware**: Cross-origin resource sharing support

---

## 🔒 Security Considerations

### What We Do
- ✅ Validate all input code
- ✅ Implement rate limiting
- ✅ Use environment variables for secrets
- ✅ Add security headers to HTTP responses
- ✅ Log all requests (without sensitive data)
- ✅ Handle errors gracefully

### What We Don't Do
- ❌ Never store API keys in code
- ❌ Never log sensitive information
- ❌ Never execute analyzed code
- ❌ Never expose internal error details to clients

---

## 📝 Code Quality Standards

The project demonstrates high code quality through:
- **Clear Comments**: Explain the "why" not just the "what"
- **Type Hints**: Full type annotations for better IDE support
- **Docstrings**: Comprehensive documentation for all functions
- **Error Handling**: Graceful error management throughout
- **Logging**: Production-grade logging with proper levels

---

## 🤝 Contributing

This is a Kaggle Capstone project. Contributions and improvements are welcome!

Areas for enhancement:
- Support for more programming languages
- Integration with more external APIs (CodeClimate, SonarQube, etc.)
- Advanced metrics and analytics dashboard
- Custom rule configuration
- Team collaboration features

---

## 📄 License

MIT License - See LICENSE file for details

---

## 🎯 Project Goals & Achievements

### Goals
✅ Create a practical multi-agent AI system  
✅ Demonstrate advanced agent orchestration  
✅ Build a deployable production-ready application  
✅ Showcase security best practices  
✅ Integrate multiple AI concepts into one cohesive solution  

### Achievements
✅ 4-Agent architecture with specialized roles  
✅ RESTful API with FastAPI  
✅ Rate limiting and security features  
✅ MCP server integration for tool use  
✅ Comprehensive documentation  
✅ Production-ready deployment options  

---

## 📞 Support & Questions

For questions about:
- **Agent Architecture**: See orchestrator.py comments
- **API Usage**: Check app.py and examples/ directory
- **Deployment**: See Docker configuration and environment setup
- **MCP Integration**: See mcp_integration.py documentation

---

## 🚀 Next Steps

1. **Run the Demo**: Execute `python orchestrator.py` to see it in action
2. **Start the API**: Run `uvicorn app:app --reload` and visit /docs
3. **Analyze Your Code**: Use the API to analyze real code snippets
4. **Customize**: Modify agent prompts and system instructions for your use case
5. **Deploy**: Use Docker or your preferred cloud platform

---

**Built with ❤️ for the Kaggle AI Agents: Intensive Vibe Coding Capstone**

*Smart Code Mentor - Your AI-Powered Code Review Team*

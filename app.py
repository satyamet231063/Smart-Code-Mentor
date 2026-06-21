"""
Smart Code Mentor: FastAPI Web Application
Provides REST API for code analysis with security features and rate limiting

Endpoints:
- POST /analyze: Analyze code and get comprehensive report
- GET /health: Health check
- POST /analyze-file: Analyze code from uploaded file
"""

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
import time
import logging
from datetime import datetime
from orchestrator import CodeMentorOrchestrator

# ==================== SECURITY & LOGGING ====================

# Configure logging (security best practice)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app with security headers
app = FastAPI(
    title="Smart Code Mentor API",
    description="Multi-Agent Code Review & Optimization System",
    version="1.0.0"
)

# Add CORS middleware (restrict origins in production)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:8000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==================== REQUEST/RESPONSE MODELS ====================

class CodeAnalysisRequest(BaseModel):
    """Request model for code analysis"""
    code: str = Field(..., min_length=1, max_length=50000, description="Source code to analyze")
    language: str = Field(default="python", description="Programming language")
    include_summary: bool = Field(default=True, description="Include executive summary")
    
    class Config:
        example = {
            "code": "def hello():\n    print('hello world')",
            "language": "python",
            "include_summary": True
        }


class AnalysisResult(BaseModel):
    """Response model for analysis results"""
    timestamp: str
    language: str
    code_length: int
    analysis: Dict[str, str]
    summary: Optional[str] = None
    analysis_time_seconds: float


# ==================== RATE LIMITING ====================

request_times = {}

def rate_limit_check(client_id: str, max_requests: int = 10, window_seconds: int = 60) -> bool:
    """
    Simple rate limiting: max_requests per window_seconds
    Security feature to prevent abuse
    """
    now = time.time()
    
    if client_id not in request_times:
        request_times[client_id] = []
    
    # Remove old requests outside the window
    request_times[client_id] = [t for t in request_times[client_id] if now - t < window_seconds]
    
    if len(request_times[client_id]) >= max_requests:
        return False
    
    request_times[client_id].append(now)
    return True


@app.middleware("http")
async def security_middleware(request: Request, call_next):
    """
    Security middleware:
    - Add security headers
    - Log requests
    - Rate limiting
    """
    
    # Get client IP (security: track for rate limiting)
    client_ip = request.client.host if request.client else "unknown"
    
    # Rate limit check (except health endpoint)
    if request.url.path != "/health":
        if not rate_limit_check(client_ip):
            logger.warning(f"Rate limit exceeded for {client_ip}")
            return JSONResponse(
                status_code=429,
                content={"detail": "Rate limit exceeded. Max 10 requests per minute."}
            )
    
    # Log request
    logger.info(f"{request.method} {request.url.path} from {client_ip}")
    
    # Process request
    response = await call_next(request)
    
    # Add security headers
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    
    return response


# ==================== API ENDPOINTS ====================

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "service": "Smart Code Mentor API"
    }


@app.post("/analyze", response_model=AnalysisResult)
async def analyze_code(request: CodeAnalysisRequest):
    """
    Analyze code using all four specialist agents
    
    Returns comprehensive analysis including review, documentation, tests, and optimization
    """
    
    try:
        # Validate input
        if not request.code or len(request.code.strip()) == 0:
            raise HTTPException(status_code=400, detail="Code cannot be empty")
        
        if len(request.code) > 50000:
            raise HTTPException(status_code=400, detail="Code exceeds maximum length (50KB)")
        
        # Initialize orchestrator
        orchestrator = CodeMentorOrchestrator()
        
        # Track analysis time
        start_time = time.time()
        
        # Run analysis
        analysis_results = orchestrator.analyze_code(request.code, request.language)
        
        # Generate summary if requested
        summary = None
        if request.include_summary:
            summary = orchestrator.generate_summary()
        
        analysis_time = time.time() - start_time
        
        # Log successful analysis
        logger.info(f"Analysis completed in {analysis_time:.2f}s for {request.language} code")
        
        return AnalysisResult(
            timestamp=datetime.now().isoformat(),
            language=request.language,
            code_length=len(request.code),
            analysis={
                "code_review": analysis_results["review"],
                "documentation": analysis_results["documentation"],
                "test_cases": analysis_results["tests"],
                "optimization": analysis_results["optimization"]
            },
            summary=summary,
            analysis_time_seconds=analysis_time
        )
    
    except HTTPException:
        raise
    except Exception as e:
        # Log error (without exposing sensitive details)
        logger.error(f"Analysis failed: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Analysis failed. Please try again with valid code."
        )


@app.post("/analyze-batch")
async def analyze_multiple(requests: list[CodeAnalysisRequest]):
    """
    Analyze multiple code snippets
    Useful for batch processing and comparative analysis
    """
    
    if len(requests) > 5:
        raise HTTPException(status_code=400, detail="Maximum 5 code snippets per batch")
    
    results = []
    for req in requests:
        try:
            result = await analyze_code(req)
            results.append(result)
        except Exception as e:
            logger.error(f"Batch analysis failed for snippet: {str(e)}")
            results.append({"error": str(e)})
    
    return {"analyses": results, "total": len(results)}


@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "name": "Smart Code Mentor API",
        "version": "1.0.0",
        "description": "Multi-Agent Code Review & Optimization System",
        "endpoints": {
            "health": "GET /health",
            "analyze": "POST /analyze",
            "batch_analyze": "POST /analyze-batch",
            "docs": "/docs"
        },
        "features": [
            "4-Agent Architecture (Review, Documentation, Tests, Optimization)",
            "Security Features (Rate Limiting, Input Validation, Security Headers)",
            "Multi-turn Conversation Context",
            "Executive Summaries",
            "Real-time Analysis"
        ]
    }


# ==================== ERROR HANDLERS ====================

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    """Custom HTTP exception handler"""
    logger.warning(f"HTTP Exception: {exc.status_code} - {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.detail,
            "timestamp": datetime.now().isoformat(),
            "path": str(request.url.path)
        }
    )


@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """Catch-all exception handler"""
    logger.error(f"Unhandled exception: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "timestamp": datetime.now().isoformat()
        }
    )


if __name__ == "__main__":
    import uvicorn
    
    # Run with: uvicorn app:app --reload --host 0.0.0.0 --port 8000
    print("""
    🚀 Smart Code Mentor API Starting...
    
    To run this server:
    1. Install dependencies: pip install -r requirements.txt
    2. Set ANTHROPIC_API_KEY environment variable
    3. Run: uvicorn app:app --reload
    
    Access API documentation at: http://localhost:8000/docs
    """)
    
    uvicorn.run(app, host="0.0.0.0", port=8000)

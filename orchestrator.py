"""
Smart Code Mentor: Multi-Agent Code Review & Optimization System
Orchestrator Agent - Coordinates all sub-agents for comprehensive code analysis

This is the main entry point that:
1. Routes code to appropriate specialist agents
2. Aggregates results from all agents
3. Provides prioritized recommendations to the user
"""

import os
from typing import Optional
from datetime import datetime
from anthropic import Anthropic

# Initialize Anthropic client with error handling
client = Anthropic()

class CodeMentorOrchestrator:
    """
    Main orchestrator that manages four specialist agents:
    - Code Review Agent: Quality, performance, security analysis
    - Documentation Agent: Generates comments and documentation
    - Test Agent: Suggests test cases and coverage improvements
    - Optimization Agent: Performance and refactoring suggestions
    """
    
    def __init__(self, api_key: Optional[str] = None):
        """Initialize the orchestrator with Anthropic client"""
        self.client = Anthropic() if not api_key else Anthropic(api_key=api_key)
        self.model = "claude-3-5-sonnet-20241022"
        self.conversation_history = []
        self.analysis_results = {
            "review": None,
            "documentation": None,
            "tests": None,
            "optimization": None
        }
    
    def add_to_history(self, role: str, content: str):
        """Add message to conversation history for multi-turn context"""
        self.conversation_history.append({
            "role": role,
            "content": content
        })
    
    def route_to_agent(self, agent_type: str, code: str, language: str) -> str:
        """
        Route code to specific agent for analysis
        
        Args:
            agent_type: 'review', 'documentation', 'tests', or 'optimization'
            code: Source code to analyze
            language: Programming language
            
        Returns:
            Agent's analysis and recommendations
        """
        
        prompts = {
            "review": self._get_review_prompt(code, language),
            "documentation": self._get_documentation_prompt(code, language),
            "tests": self._get_test_prompt(code, language),
            "optimization": self._get_optimization_prompt(code, language)
        }
        
        prompt = prompts[agent_type]
        self.add_to_history("user", prompt)
        
        response = self.client.messages.create(
            model=self.model,
            max_tokens=2000,
            system=self._get_agent_system_prompt(agent_type),
            messages=self.conversation_history
        )
        
        result = response.content[0].text
        self.add_to_history("assistant", result)
        return result
    
    def analyze_code(self, code: str, language: str = "python") -> dict:
        """
        Comprehensive code analysis using all four agents
        
        Args:
            code: Source code to analyze
            language: Programming language (default: python)
            
        Returns:
            Dictionary containing analysis from all agents
        """
        
        print(f"\n🚀 Smart Code Mentor Analysis Started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"📝 Language: {language.upper()}")
        print(f"📊 Code Length: {len(code)} characters\n")
        
        # Reset conversation for this analysis
        self.conversation_history = []
        self.analysis_results = {
            "review": None,
            "documentation": None,
            "tests": None,
            "optimization": None
        }
        
        # Agent 1: Code Review Agent
        print("🔍 Agent 1: Running Code Review Analysis...")
        self.analysis_results["review"] = self.route_to_agent("review", code, language)
        
        # Agent 2: Documentation Agent
        print("📚 Agent 2: Generating Documentation Suggestions...")
        self.analysis_results["documentation"] = self.route_to_agent("documentation", code, language)
        
        # Agent 3: Test Agent
        print("✅ Agent 3: Generating Test Cases...")
        self.analysis_results["tests"] = self.route_to_agent("tests", code, language)
        
        # Agent 4: Optimization Agent
        print("⚡ Agent 4: Analyzing Performance Optimization...")
        self.analysis_results["optimization"] = self.route_to_agent("optimization", code, language)
        
        print("\n✨ All agents completed analysis!")
        
        return self.analysis_results
    
    def generate_summary(self) -> str:
        """
        Generate executive summary of all agent analyses
        
        Returns:
            Formatted summary with key findings and recommendations
        """
        
        summary_prompt = f"""
        Based on the complete code analysis from all agents, provide a concise executive summary (max 500 words) that:
        
        1. Highlights the top 3 priority issues
        2. Lists quick wins (easy fixes with high impact)
        3. Provides an overall code health score (1-10)
        4. Gives a final recommendation on the code quality
        
        Format the response clearly with emojis and sections.
        """
        
        self.add_to_history("user", summary_prompt)
        
        response = self.client.messages.create(
            model=self.model,
            max_tokens=1500,
            system="You are an expert code reviewer summarizing analysis from multiple agents. Be concise, actionable, and constructive.",
            messages=self.conversation_history
        )
        
        summary = response.content[0].text
        self.add_to_history("assistant", summary)
        return summary
    
    # ==================== SYSTEM PROMPTS FOR EACH AGENT ====================
    
    def _get_agent_system_prompt(self, agent_type: str) -> str:
        """Get specialized system prompt for each agent type"""
        
        prompts = {
            "review": """You are an expert code reviewer with 15+ years of experience. Your role is to:
1. Identify bugs, logic errors, and potential runtime issues
2. Check for security vulnerabilities (SQL injection, XSS, insecure deserialization, etc.)
3. Assess code quality and maintainability
4. Check for performance bottlenecks
5. Verify proper error handling

Provide constructive, actionable feedback. Use severity levels: CRITICAL, HIGH, MEDIUM, LOW.
Always explain WHY something is an issue and HOW to fix it.""",

            "documentation": """You are a technical documentation specialist. Your role is to:
1. Generate meaningful inline code comments explaining the "why", not just the "what"
2. Create docstrings/documentation for functions and classes
3. Suggest README sections
4. Identify parts of code that need better documentation
5. Provide examples of how well-documented code should look

Focus on clarity and helpfulness for future developers (or the current developer 6 months from now).""",

            "tests": """You are a QA engineer specializing in test strategy. Your role is to:
1. Identify what should be tested
2. Suggest unit test cases with specific test data
3. Recommend test coverage improvements
4. Suggest edge cases that should be covered
5. Propose integration test scenarios

Provide concrete test examples that can be directly implemented.""",

            "optimization": """You are a performance engineer and refactoring expert. Your role is to:
1. Identify performance bottlenecks
2. Suggest algorithmic improvements
3. Recommend code refactoring for readability and maintainability
4. Propose design pattern improvements
5. Suggest resource optimization opportunities

Prioritize optimizations by impact vs. effort."""
        }
        
        return prompts.get(agent_type, "You are a helpful code analysis assistant.")
    
    def _get_review_prompt(self, code: str, language: str) -> str:
        return f"""Please perform a comprehensive code review of this {language} code:

```{language}
{code}
```

Analyze for:
1. Bugs and logic errors
2. Security vulnerabilities
3. Code quality issues
4. Performance problems
5. Error handling gaps

Format your response with clear sections and severity levels."""
    
    def _get_documentation_prompt(self, code: str, language: str) -> str:
        return f"""Generate documentation improvements for this {language} code:

```{language}
{code}
```

Provide:
1. Suggested inline comments (show the exact code with comments added)
2. Function/class docstrings
3. README sections
4. Any missing documentation

Show code examples with proper documentation style."""
    
    def _get_test_prompt(self, code: str, language: str) -> str:
        return f"""Suggest comprehensive test cases for this {language} code:

```{language}
{code}
```

Provide:
1. Unit test cases with specific test data
2. Edge cases to test
3. Integration test scenarios
4. Coverage recommendations

For each test, explain what it validates and why it's important."""
    
    def _get_optimization_prompt(self, code: str, language: str) -> str:
        return f"""Analyze this {language} code for optimization opportunities:

```{language}
{code}
```

Suggest:
1. Algorithmic improvements
2. Refactoring opportunities
3. Design pattern improvements
4. Resource optimization
5. Performance bottlenecks

Prioritize by impact vs. effort (High Impact/Low Effort first)."""


def print_formatted_result(title: str, content: str):
    """Pretty print analysis results with formatting"""
    print(f"\n{'='*80}")
    print(f"📋 {title}")
    print(f"{'='*80}")
    print(content)


def main():
    """
    Demo: Analyze sample Python code
    This shows how to use the Smart Code Mentor orchestrator
    """
    
    # Sample code for analysis
    sample_code = '''
def calculate_average(numbers):
    total = 0
    for i in range(len(numbers)):
        total = total + numbers[i]
    average = total / len(numbers)
    return average

def process_user_data(user_input):
    data = eval(user_input)
    query = "SELECT * FROM users WHERE id = " + str(data['id'])
    result = db.execute(query)
    return result

class DataProcessor:
    def __init__(self):
        self.data = []
    
    def add_item(self, item):
        self.data.append(item)
    
    def get_total(self):
        total = 0
        for item in self.data:
            total += item
        return total
    '''
    
    # Initialize orchestrator
    orchestrator = CodeMentorOrchestrator()
    
    # Run comprehensive analysis
    results = orchestrator.analyze_code(sample_code, language="python")
    
    # Display results from each agent
    print_formatted_result("CODE REVIEW ANALYSIS", results["review"])
    print_formatted_result("DOCUMENTATION SUGGESTIONS", results["documentation"])
    print_formatted_result("TEST CASES", results["tests"])
    print_formatted_result("OPTIMIZATION RECOMMENDATIONS", results["optimization"])
    
    # Generate and display summary
    summary = orchestrator.generate_summary()
    print_formatted_result("EXECUTIVE SUMMARY", summary)
    
    print(f"\n✅ Analysis Complete! Generated at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


if __name__ == "__main__":
    main()

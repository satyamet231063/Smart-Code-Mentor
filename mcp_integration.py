"""
Smart Code Mentor: MCP Server Integration
Provides tools for accessing external resources like GitHub repositories

This demonstrates integration with Model Context Protocol (MCP) servers
for enhanced agent capabilities with external tools.

MCP Tools Available:
- fetch_github_file: Get raw code from GitHub repositories
- fetch_repository_info: Get repository metadata and stats
- search_code: Search within repository code
"""

from typing import Optional, Dict, Any
import json
import logging

logger = logging.getLogger(__name__)

class MCPServerIntegration:
    """
    MCP Server integration for Smart Code Mentor
    Allows agents to access external resources and tools
    """
    
    def __init__(self):
        """Initialize MCP server tools registry"""
        self.tools_registry = {
            "fetch_github_file": self._fetch_github_file_tool,
            "fetch_repository_info": self._fetch_repository_info_tool,
            "search_code": self._search_code_tool,
            "get_file_metrics": self._get_file_metrics_tool
        }
        self.mcp_enabled = True
    
    def get_available_tools(self) -> list:
        """
        Get list of available MCP tools
        Used by agents to understand what external resources they can access
        
        Returns:
            List of tool definitions with parameters
        """
        return [
            {
                "name": "fetch_github_file",
                "description": "Fetch raw code from a GitHub repository file",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "owner": {
                            "type": "string",
                            "description": "GitHub repository owner"
                        },
                        "repo": {
                            "type": "string",
                            "description": "GitHub repository name"
                        },
                        "path": {
                            "type": "string",
                            "description": "File path within the repository"
                        },
                        "branch": {
                            "type": "string",
                            "description": "Branch name (default: main)"
                        }
                    },
                    "required": ["owner", "repo", "path"]
                }
            },
            {
                "name": "fetch_repository_info",
                "description": "Get repository metadata and statistics",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "owner": {"type": "string"},
                        "repo": {"type": "string"}
                    },
                    "required": ["owner", "repo"]
                }
            },
            {
                "name": "search_code",
                "description": "Search for code patterns within a repository",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "owner": {"type": "string"},
                        "repo": {"type": "string"},
                        "query": {"type": "string"},
                        "language": {"type": "string"}
                    },
                    "required": ["owner", "repo", "query"]
                }
            },
            {
                "name": "get_file_metrics",
                "description": "Get code metrics for a file (lines, complexity, etc.)",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "owner": {"type": "string"},
                        "repo": {"type": "string"},
                        "path": {"type": "string"}
                    },
                    "required": ["owner", "repo", "path"]
                }
            }
        ]
    
    def execute_tool(self, tool_name: str, tool_input: Dict[str, Any]) -> str:
        """
        Execute an MCP tool
        
        Args:
            tool_name: Name of the tool to execute
            tool_input: Input parameters for the tool
            
        Returns:
            Result of tool execution
        """
        
        if tool_name not in self.tools_registry:
            return json.dumps({
                "error": f"Tool '{tool_name}' not found",
                "available_tools": list(self.tools_registry.keys())
            })
        
        try:
            result = self.tools_registry[tool_name](tool_input)
            logger.info(f"MCP Tool executed: {tool_name}")
            return result
        except Exception as e:
            logger.error(f"MCP Tool execution failed for {tool_name}: {str(e)}")
            return json.dumps({"error": str(e)})
    
    # ==================== TOOL IMPLEMENTATIONS ====================
    
    def _fetch_github_file_tool(self, inputs: Dict[str, Any]) -> str:
        """
        Fetch a file from GitHub repository
        (In production, this would call GitHub API)
        
        For demo purposes, returns example response structure
        """
        
        owner = inputs.get("owner", "unknown")
        repo = inputs.get("repo", "unknown")
        path = inputs.get("path", "unknown")
        
        # In production, this would make actual GitHub API call:
        # response = requests.get(
        #     f"https://api.github.com/repos/{owner}/{repo}/contents/{path}",
        #     headers={"Authorization": f"token {GITHUB_TOKEN}"}
        # )
        
        logger.info(f"Fetching {owner}/{repo}/{path} from GitHub")
        
        return json.dumps({
            "success": True,
            "owner": owner,
            "repo": repo,
            "path": path,
            "content": "# File content would be fetched from GitHub API",
            "size_bytes": 0,
            "language": "python",
            "url": f"https://github.com/{owner}/{repo}/blob/main/{path}"
        })
    
    def _fetch_repository_info_tool(self, inputs: Dict[str, Any]) -> str:
        """Get repository metadata"""
        
        owner = inputs.get("owner", "unknown")
        repo = inputs.get("repo", "unknown")
        
        logger.info(f"Fetching metadata for {owner}/{repo}")
        
        return json.dumps({
            "success": True,
            "owner": owner,
            "repo": repo,
            "metadata": {
                "stars": 0,
                "forks": 0,
                "watchers": 0,
                "language": "Python",
                "description": "Repository information would come from GitHub API",
                "topics": ["code-review", "ai-agents"],
                "created_at": "2024-01-01",
                "updated_at": "2024-01-15",
                "license": "MIT"
            }
        })
    
    def _search_code_tool(self, inputs: Dict[str, Any]) -> str:
        """Search for code patterns in repository"""
        
        owner = inputs.get("owner", "unknown")
        repo = inputs.get("repo", "unknown")
        query = inputs.get("query", "")
        
        logger.info(f"Searching for '{query}' in {owner}/{repo}")
        
        return json.dumps({
            "success": True,
            "query": query,
            "results": [
                {
                    "file": "example.py",
                    "line": 42,
                    "match": "example code match",
                    "context": "surrounding code context"
                }
            ],
            "total_matches": 1
        })
    
    def _get_file_metrics_tool(self, inputs: Dict[str, Any]) -> str:
        """Calculate code metrics for a file"""
        
        owner = inputs.get("owner", "unknown")
        repo = inputs.get("repo", "unknown")
        path = inputs.get("path", "unknown")
        
        logger.info(f"Calculating metrics for {owner}/{repo}/{path}")
        
        return json.dumps({
            "success": True,
            "file": path,
            "metrics": {
                "lines_of_code": 0,
                "cyclomatic_complexity": 0,
                "maintainability_index": 0,
                "test_coverage": 0,
                "functions": 0,
                "classes": 0,
                "imports": 0
            }
        })


class AgentToolUseCapability:
    """
    Demonstrates how agents can use MCP tools
    Integrated into the main orchestrator for tool calling
    """
    
    def __init__(self):
        self.mcp = MCPServerIntegration()
    
    def format_tools_for_agent(self) -> str:
        """
        Format available tools for agents in their system prompt
        """
        tools = self.mcp.get_available_tools()
        
        prompt = "You have access to these external tools via MCP servers:\n\n"
        
        for tool in tools:
            prompt += f"Tool: {tool['name']}\n"
            prompt += f"Description: {tool['description']}\n"
            prompt += f"Parameters: {json.dumps(tool['input_schema']['properties'], indent=2)}\n\n"
        
        prompt += "When you need external information, specify tool calls clearly."
        
        return prompt
    
    def process_agent_tool_call(self, tool_name: str, tool_input: Dict) -> str:
        """
        Process tool calls made by agents
        
        When an agent wants to use a tool, this method executes it
        and returns the result back to the agent
        """
        return self.mcp.execute_tool(tool_name, tool_input)


# Example usage
if __name__ == "__main__":
    
    print("🔧 MCP Server Integration Demo\n")
    
    # Initialize
    tool_capability = AgentToolUseCapability()
    
    # Show available tools
    print("📦 Available MCP Tools:")
    print(tool_capability.format_tools_for_agent())
    
    print("\n" + "="*80)
    print("🧪 Testing Tool Execution\n")
    
    # Test tool execution
    result = tool_capability.process_agent_tool_call(
        "fetch_repository_info",
        {"owner": "anthropics", "repo": "anthropic-sdk-python"}
    )
    
    print(result)

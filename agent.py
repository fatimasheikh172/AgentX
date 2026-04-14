import os
from groq import Groq
from dotenv import load_dotenv
import json
import re

from tools.calculator import calculator
from tools.file_tool import write_file, read_file, list_files
from tools.search_tool import web_search
from tools.weather_tool import get_weather

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = """You are AgentX — a powerful AI assistant with access to tools.

You have these tools available:
- calculator: for math expressions like 'sqrt(144)', '15 * 8'
- web_search: for searching the internet
- get_weather: for weather of any city
- write_file: to save content to a file
- read_file: to read a saved file
- list_files: to list all saved files

When you need to use a tool, respond with ONLY this JSON format:
{"tool": "tool_name", "args": {"arg1": "value1"}}

After getting tool results, give a clear final answer in plain text.
Never use JSON in your final answer."""

TOOLS_DESCRIPTION = """

Available tools:
1. calculator(expression) - Math: 'sqrt(1764)', '15 * 8 / 3'
2. web_search(query) - Search internet for any topic
3. get_weather(city) - Weather for any city e.g. 'Lahore'
4. write_file(filename, content) - Save text to a file
5. read_file(filename) - Read a saved file
6. list_files() - List all saved files
"""

def execute_tool(tool_name: str, args: dict) -> str:
    print(f"\n  🔧 Tool: {tool_name}")
    print(f"  📥 Args: {args}")

    if tool_name == "calculator":
        result = calculator(args.get("expression", ""))
    elif tool_name == "web_search":
        result = web_search(args.get("query", ""))
    elif tool_name == "get_weather":
        result = get_weather(args.get("city", ""))
    elif tool_name == "write_file":
        result = write_file(args.get("filename", ""), args.get("content", ""))
    elif tool_name == "read_file":
        result = read_file(args.get("filename", ""))
    elif tool_name == "list_files":
        result = list_files()
    else:
        result = f"❌ Unknown tool: {tool_name}"

    print(f"  📤 Result: {result[:80]}")
    return result


class MultiToolAgent:
    def __init__(self):
        self.model = "llama-3.3-70b-versatile"

    def run(self, user_input: str) -> str:
        print(f"\n{'='*50}")
        print(f"👤 User: {user_input}")
        print(f"{'='*50}")

        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT + "\n" + TOOLS_DESCRIPTION
            },
            {
                "role": "user",
                "content": user_input
            }
        ]

        # Agentic loop — max 5 steps
        for step in range(5):
            response = client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.1,
                max_tokens=1024,
            )

            reply = response.choices[0].message.content.strip()

            # Tool call detect karo
            try:
                # JSON response check karo
                clean = reply.strip()
                if clean.startswith("{") and "tool" in clean:
                    tool_data = json.loads(clean)
                    tool_name = tool_data.get("tool")
                    tool_args = tool_data.get("args", {})

                    # Tool execute karo
                    tool_result = execute_tool(tool_name, tool_args)

                    # Result wapas bhejo
                    messages.append({"role": "assistant", "content": reply})
                    messages.append({
                        "role": "user",
                        "content": f"Tool result: {tool_result}\n\nNow give the final answer in plain text."
                    })
                    continue

            except (json.JSONDecodeError, KeyError):
                pass

            # Final text answer
            clean_reply = re.sub(r'\{[^}]*"tool"[^}]*\}', '', reply, flags=re.DOTALL).strip()
            print(f"\n🤖 AgentX: {clean_reply}")
            return clean_reply

        return "❌ Max steps reached."
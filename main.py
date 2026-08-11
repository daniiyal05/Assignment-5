"""
Simple Math AI Agent using CrewAI
================================
Computes the square root of 144 using a custom math tool.
"""

import sys
import os
import io
import math
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, LLM
from crewai.tools import tool

# UTF-8 encoding fix for Windows stdout/stderr
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

# Load environment variables
load_dotenv()

# Configure LLM
llm = LLM(
    model="openrouter/openai/gpt-4o-mini",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

# Define custom tool for computing square root
@tool("Calculate Square Root")
def calculate_square_root(number: float) -> float:
    """Calculates the square root of a given number."""
    return math.sqrt(float(number))

# Define Math Agent
math_agent = Agent(
    role="Math Assistant",
    goal="Accurately perform mathematical calculations using available tools.",
    backstory="You are an AI assistant specialized in solving math problems accurately.",
    tools=[calculate_square_root],
    llm=llm,
    verbose=True,
)

# Define Task to compute sqrt of 144
math_task = Task(
    description="Compute the square root of 144.",
    expected_output="The numerical result of calculating the square root of 144.",
    agent=math_agent,
)

# Assemble Crew
crew = Crew(
    agents=[math_agent],
    tasks=[math_task],
    verbose=True,
)


def main():
    result = crew.kickoff()
    print("\n" + "=" * 50)
    print("Result:", result)
    print("=" * 50)


if __name__ == "__main__":
    main()


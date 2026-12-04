"""A Haystack Agent that answers Singapore money questions with Numbers.sg.

    pip install -r requirements.txt
    export OPENAI_API_KEY=...        # any chat generator with tool calling works
    python agent.py "What did COE Category B close at in the last round?"

    python agent.py --build-only     # build the agent and check its tools, no model call
"""
import sys

from haystack.components.agents import Agent
from haystack.components.generators.chat import OpenAIChatGenerator
from haystack.dataclasses import ChatMessage
from haystack_integrations.tools.mcp import MCPToolset, StreamableHttpServerInfo

toolset = MCPToolset(server_info=StreamableHttpServerInfo(url="https://numbers.sg/api/mcp"))

agent = Agent(
    chat_generator=OpenAIChatGenerator(model="gpt-4o-mini"),
    tools=toolset,
    system_prompt=(
        "Answer Singapore money questions with the Numbers.sg tools. "
        "Give each figure's date and source, and link the page. "
        "Never replace a figure from a tool with one from memory."
    ),
)
agent.warm_up()

if "--build-only" in sys.argv:
    names = [t.name for t in toolset]
    assert len(names) == 8, names
    print("Agent built with", len(names), "tools:", ", ".join(names))
    sys.exit(0)

question = " ".join(a for a in sys.argv[1:]) or (
    "I earn S$6,000 a month and I'm 30. What reaches my bank, "
    "and what did the latest 6-month T-bill auction yield?"
)
result = agent.run(messages=[ChatMessage.from_user(question)])
print(result["messages"][-1].text)

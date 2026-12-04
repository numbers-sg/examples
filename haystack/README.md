# Numbers.sg in Haystack

Give a [Haystack](https://haystack.deepset.ai/) agent Singapore's money numbers (SORA, T-bill auctions, Savings Bonds, COE results, CPF, income tax, stamp duty, inflation and SGD exchange rates) through Haystack's [MCP integration](https://haystack.deepset.ai/integrations/mcp) and the free [Numbers.sg MCP server](https://numbers.sg/developers/#tools). No key, nothing to sign up for.

Every answer carries **the date of the figure**, **the official publisher** (MAS, LTA, CPF Board, IRAS, SingStat), **when Numbers.sg last read the source** and whether that read is late, plus **the page to link** and a CC BY 4.0 credit line.

## Run it

Python 3.11 or later.

```bash
pip install -r requirements.txt
python tools_demo.py          # no model: lists the tools and calls two of them
```

What `tools_demo.py` printed on 4 Dec 2026 (figures follow LTA's latest round):

```text
COE Category A: S$130,100 (2026-11, round 2)
  Source last read: 2026-12-04T08:50:00+08:00
  Published by: Land Transport Authority (LTA), via data.gov.sg; Department of Statistics (SingStat)
  Link: https://numbers.sg/cars/coe-results/

Stamp duty on a S$1,500,000 first home, one citizen: S$44,600
  BSD S$44,600, ABSD 0%, pay IRAS by 2026-12-18
```

## In an agent

```python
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
        "Give each figure's date and source, and link the page."
    ),
)
agent.warm_up()
result = agent.run(messages=[ChatMessage.from_user(
    "What did the latest 6-month T-bill auction yield, and how much CPF goes in on a S$6,000 salary at 30?"
)])
print(result["messages"][-1].text)
```

`agent.py` is the same agent as a script: `python agent.py "your question"`. Any Haystack chat generator that supports tool calling works in place of OpenAI's.

To give a small model fewer choices, pass only the tools you need: `MCPToolset(..., tool_names=["get_value", "calculate_stamp_duty"])`.

## The eight tools

| Tool | What it answers |
|---|---|
| `list_datasets` | Which dataset answers a question, and its id |
| `get_value` | One figure, ready to quote, with date, source and link |
| `get_dataset` | Rows for trends and comparisons (up to 500, with a link to all) |
| `calculate_stamp_duty` | BSD and ABSD on a Singapore property, tier by tier |
| `calculate_take_home_pay` | Salary after CPF and tax, or the salary for a take-home figure |
| `calculate_income_tax` | Resident income tax with every relief |
| `calculate_cpf_contribution` | CPF on a month's pay, with the account split |
| `calculate_ssb_returns` | Every interest payment on a Savings Bond, or a switch compared |

## Tested every week

[![Haystack example](https://github.com/numbers-sg/examples/actions/workflows/haystack.yml/badge.svg)](https://github.com/numbers-sg/examples/actions/workflows/haystack.yml)

A GitHub Actions run installs the newest `mcp-haystack`, calls the tools against the live server with no key, and builds the agent every Monday, so a Haystack release or a change on our side can't break this page unnoticed.

## Good to know

- **Rate limit:** 60 requests per 10 seconds per address, shared with the [REST API](https://numbers.sg/developers/).
- **Errors tell the model what to do next.** Inside an `Agent`, Haystack hands a failed tool call back to the model as text by default, and ours say how to recover: an unknown dataset id, for example, points to `list_datasets`. Called directly, a failed tool raises `ToolInvocationError`.
- **Not financial advice:** general information from official sources.
- **Using LangChain instead?** There's a tested package: [`langchain-numbers-sg`](https://numbers.sg/developers/langchain/).

Maintained by [Jeremiah Say](https://numbers.sg/about/jeremiah-say/) ([ORCID](https://orcid.org/0009-0009-2025-7691)), who runs Numbers.sg. Issues welcome in this repository.

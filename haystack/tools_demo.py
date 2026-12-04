"""Numbers.sg tools in Haystack, without a model.

Connects Haystack's MCP integration to the free Numbers.sg MCP server (no key),
lists the eight tools, then calls two of them directly.

    pip install -r requirements.txt
    python tools_demo.py
"""
import json

from haystack_integrations.tools.mcp import MCPToolset, StreamableHttpServerInfo

toolset = MCPToolset(server_info=StreamableHttpServerInfo(url="https://numbers.sg/api/mcp"))
toolset.warm_up()  # connect now; mcp-haystack 2.x connects lazily by default

print("Tools:")
for tool in toolset:
    print(f"  {tool.name}")


def call(name, **args):
    """Call one tool and return its answer as a dict."""
    tool = next(t for t in toolset if t.name == name)
    result = json.loads(tool.invoke(**args))
    return json.loads(result["content"][0]["text"])


# One figure, ready to quote: the latest COE Category A premium.
coe = call("get_value", id="coe-results", field="quota_premium_sgd", where={"category": "A"})
meta = coe["meta"]
print(f"\nCOE Category A: S${coe['value']:,} ({coe['as_of']}, round {coe['row']['round']})")
print(f"  Source last read: {meta['checked_at']}{'  LATE' if meta['stale'] else ''}")
print(f"  Published by: {'; '.join(s['publisher'] for s in meta['sources'])}")
print(f"  Link: {meta['page_url']}")

# A calculator: stamp duty on a S$1.5 million first home for one Singapore citizen.
# buyers is "residency:homes already owned", one entry per buyer.
duty = call("calculate_stamp_duty", price=1500000, buyers="sc:0")["data"]
print(f"\nStamp duty on a S$1,500,000 first home, one citizen: S${duty['total_payable_sgd']:,}")
print(f"  BSD S${duty['bsd_sgd']:,}, ABSD {duty['absd_rate_pct']}%, pay IRAS by {duty['pay_by']}")

import anthropic
import json

client = anthropic.Anthropic()

SYSTEM_PROMPT = """You are the assistant for Hainault Health Clinic.
Only state prices and durations that come from the get_treatments tool.
Never make up information."""

tools = [
    {
        "name": "get_treatments",
        "description": "Returns the clinic's treatments with duration in minutes and price in GBP. Use it whenever the client asks what treatments the clinic offers, how long they take, or what they cost.",
        "input_schema": {"type": "object", "properties": {}, "required": []},
    }
]

TREATMENTS = [
    {"name": "Cupping", "duration_minutes": 30, "price_gbp": 50},
    {"name": "Sports massage", "duration_minutes": 60, "price_gbp": 70},
]

def get_treatments():
    return TREATMENTS

messages = [{"role": "user", "content": "How much is cupping?"}]

# Step 1–2: Claude asks for the tool
first = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=1000,
    system=SYSTEM_PROMPT,
    tools=tools,
    messages=messages,
)
print("call 1 stop_reason:", first.stop_reason)

for block in first.content:
    if block.type == "tool_use":
        tool_block = block

# Step 3: OUR code runs the tool
result = get_treatments()

# Step 4: send Claude's request + our result back
messages.append({"role": "assistant", "content": first.content})
messages.append({
    "role": "user",
    "content": [{
        "type": "tool_result",
        "tool_use_id": tool_block.id,
        "content": json.dumps(result),
    }],
})

final = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=1000,
    system=SYSTEM_PROMPT,
    tools=tools,
    messages=messages,
)
print("call 2 stop_reason:", final.stop_reason)
for block in final.content:
    if block.type == "text":
        print(block.text)

total_in = first.usage.input_tokens + final.usage.input_tokens
total_out = first.usage.output_tokens + final.usage.output_tokens
print(f"total tokens in={total_in} out={total_out}") 
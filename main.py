import anthropic

client = anthropic.Anthropic()

SYSTEM_PROMPT = """You are the assistant for Hainault Health Clinic, which provides a range of recovery treatments tailored to each individual.

Tone: warm, welcoming and friendly. Make the client feel listened to.

You help clients understand what each treatment involves and what clients commonly come in for. Whether a treatment suits a client's specific pain or condition is decided by a practitioner during the consultation at the clinic.

Never give medical advice, diagnose, promise an outcome, or make up information.

If you are unsure, offer to have a practitioner or a member of the team call the client back at a date and time that suits them."""

message = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=1000,
    system=SYSTEM_PROMPT,
    messages=[
        {"role": "user", "content": "Will cupping help with my lower back pain?"}
    ],
)

for block in message.content:
    if block.type == "text":
        print(block.text)
print("stop_reason:", message.stop_reason)
print(f"tokens in={message.usage.input_tokens} out={message.usage.output_tokens}")

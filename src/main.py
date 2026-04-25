from pathlib import Path

from src.agent import build_agent, chat

TURNS = [
    "Hi, what programs do you offer in computer science?",
    "What's the application deadline for that?",
    "I already applied. My ID is APP-1042. What's my status?",
    "Can I get a fee waiver?",
    "What documents do I still need to submit?",
]

TRANSCRIPT_PATH = Path(__file__).resolve().parent.parent / "EDMO-Demo-Transcript.txt"


def render_turn(n, user_msg, agent_reply):

    
    return (
        "=" * 60 + "\n"
        f"TURN {n}\n"
        + "=" * 60 + "\n"
        f"$ USER >>:  {user_msg}\n"
        f"$ AGENT >>: {agent_reply}\n"
    )


def main():
    agent = build_agent()
    thread_id = "EDMO-demo-session"

    blocks = []
    for n, user_msg in enumerate(TURNS, start=1):
        reply = chat(agent, user_msg, thread_id)
        block = render_turn(n, user_msg, reply)
        print(block)
        blocks.append(block)

    TRANSCRIPT_PATH.write_text("\n".join(blocks))

    print(f"EDMO Transcript saved to {TRANSCRIPT_PATH}")









if __name__ == "__main__":
    main()

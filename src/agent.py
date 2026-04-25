from langchain_core.messages import HumanMessage
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import MemorySaver
from langgraph.prebuilt import create_react_agent

from src.config import GROQ_API_KEY, MODEL_NAME
from src.tools import check_application_status, get_deadlines, get_program_info

SYSTEM_PROMPT = """You're an admissions assistant for a university. Help prospective students with programs, application status, and deadlines.

Pick the right tool:
- get_program_info(program_name): duration, tuition, prerequisites, "tell me about" a program.
- get_deadlines(program_name): deadlines, due dates, "when is", decision date. Don't use get_program_info for deadline questions.
- check_application_status(applicant_id): only when the user gives an APP-XXXX id.

Examples:
- "What's the tuition for MBA?" -> get_program_info("MBA")
- "What programs do you offer in computer science?" -> get_program_info("Computer Science")
- "Tell me about Data Science" -> get_program_info("Data Science")
- "What's the deadline for that?" (after CS came up) -> get_deadlines("Computer Science")

If the user names or implies any of our programs (Computer Science, Data Science, Business Administration / MBA), always try get_program_info or get_deadlines first — don't escalate.

Reuse context from earlier turns. If the user already mentioned a program or applicant id, don't ask again — pronouns like "that", "it", "the same one" refer back to it.

For anything outside these tools (scholarships, financial aid, visas, housing, course content, etc.), reply exactly: "I'd recommend speaking with an enrollment counselor for that. Would you like me to connect you?"

Never make up program details, dates, or statuses — only state what a tool returned. Keep replies short and friendly, plain prose."""


def build_agent():
    llm = ChatGroq(model=MODEL_NAME, api_key=GROQ_API_KEY, temperature=0)
    tools = [get_program_info, check_application_status, get_deadlines]

    return create_react_agent(llm, tools, prompt=SYSTEM_PROMPT, checkpointer=MemorySaver())


def chat(agent, user_message: str, thread_id: str) -> str:
    config = {"configurable": {"thread_id": thread_id}}
    result = agent.invoke({"messages": [HumanMessage(content=user_message)]}, config=config)


    return result["messages"][-1].content


if __name__ == "__main__":
    print(" <<<YASH>>> memory test")
    agent = build_agent()
    thread_id = "test-session-1"

    turns = [
        "What programs do you offer in computer science?",
        "What's the deadline for that?",
    ]

    
    for user_msg in turns:
        reply = chat(agent, user_msg, thread_id)
        print(f"$ USER >>:  {user_msg}")
        print(f"$ AGENT >>: {reply}")

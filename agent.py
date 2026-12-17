import json, os
import chromadb
from openai import OpenAI
from rules import get_order, decide

llm = OpenAI(base_url=os.getenv("LLM_URL", "http://localhost:11434/v1"),
             api_key=os.getenv("LLM_KEY", "ollama"))
MODEL = os.getenv("LLM_MODEL", "llama3.2")

# RAG: store each policy paragraph as a vector
docs = [p.strip() for p in open("policies.txt").read().split("\n\n") if p.strip()]
store = chromadb.Client().get_or_create_collection("policies")
store.upsert(documents=docs, ids=[str(i) for i in range(len(docs))])

def ask(system, user, **kw):
    r = llm.chat.completions.create(model=MODEL, temperature=0,
        messages=[{"role":"system","content":system},{"role":"user","content":user}], **kw)
    return r.choices[0].message.content

def extract(message, items):
    system = ('Read the customer complaint. Reply only in JSON: '
              '{"issue":"missing|damaged|late|unclear","item":"<name from list or empty>"}. '
              f'Items in this order: {items}')
    try:
        out = json.loads(ask(system, message, response_format={"type":"json_object"}))
        return str(out.get("issue","unclear")).lower(), str(out.get("item","")).lower()
    except (json.JSONDecodeError, AttributeError):
        return "unclear", ""

def resolve(message, order_id, customer_id):
    order = get_order(order_id, customer_id)
    issue, item = extract(message, list(order["items"])) if order else ("unclear", "")
    action, amount, reason = decide(order, issue, item)
    policy = store.query(query_texts=[f"{issue} {reason}"], n_results=2)["documents"][0]
    reply = ask("You are a polite support agent. Write 2 short sentences. "
                "State the decision exactly as given. Do not promise anything else.",
                f"Decision: {action}. Amount: Rs {amount}. Reason: {reason}. Policy: {policy}")
    return {"issue":issue, "item":item, "action":action, "amount":amount,
            "reason":reason, "policy":policy, "reply":reply}

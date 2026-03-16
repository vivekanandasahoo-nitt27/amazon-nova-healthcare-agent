from nova_client import nova_reason

def disease_followup_chat(doctor_response, user_question, history):

    history_text = ""

    for h in history:
        history_text += f"Patient: {h['question']}\nDoctor: {h['answer']}\n"

    prompt = f"""
Initial diagnosis:
{doctor_response}

Conversation history:
{history_text}

Patient question:
{user_question}

Respond as a medical doctor continuing the consultation.
"""

    answer = nova_reason(prompt)

    return answer, history
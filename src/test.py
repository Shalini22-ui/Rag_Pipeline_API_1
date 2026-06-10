from retriever import retrieve
from generator import generate_answer

context = retrieve("refund policy")

answer = generate_answer(context)

print(answer)
import ollama
import json
import requests

if __name__ == "__main__":
  question_counter = 5
  question_number = 0
  question_history = []
  llmmodel = "llama3.1:latest"

  while question_number < question_counter:
    question = str(input("Question>"))
    question_history.append({"role": "user", "content": question})

    data = {
        "model": llmmodel,
        "messages": [{"role": "user", "content": question}],
        "stream": False
    }
    url = "http://localhost:11434/api/chat"
    response = requests.post(url, json=data)
    response_json = json.loads(response.text)

    ai_output = response_json['message']['content']
    print(f"AI Output: {ai_output}")

    question_history.append({"role": "assistant", "content": ai_output})
    question_number += 1

print(ai_output)

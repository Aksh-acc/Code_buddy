import requests
import json
import os
import streamlit as st
URL  = "http://localhost:11434/api/generate"

headers = {
    "Content-Type": "application/json",
}
history = []

def generate_code(prompt):
    history.append(prompt)
    final_prompt = "\n".join(history)
    data = {
        "model": "code_buddy",
        "prompt": final_prompt,
        "stream": False,
    }
    response = requests.post(URL, headers=headers, data=json.dumps(data))
    if response.status_code == 200:
        response= response.text
        data = json.loads(response)
        actual_response = data['response']
        return actual_response
    else:
        print(f"Error: {response.status_code} - {response.text}")
        return None

def main():
    st.title("Code Buddy")
    st.write("Ask me anything about coding!")
    user_input = st.text_input("Enter your question or code snippet:")
    if st.button("Generate Code"):
        if user_input:
            response = generate_code(user_input)
            if response:
                st.write("Response:")
                st.code(response, language='python')
            else:
                st.write("Failed to generate code.")
        else:
            st.write("Please enter a question or code snippet.")


if __name__ == "__main__":
    main()
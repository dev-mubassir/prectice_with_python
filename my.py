from helperai import get_llm_response

f = open("my.txt", "r")
content = f.read()
f.close()
prompt = f"""do things accourding to the {content} and give me the result"""
# Get response from Gemini
response = get_llm_response(prompt)

# Print response
print(response)
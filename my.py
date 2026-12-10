from helperai import get_llm_response
import runpy
import secrets
f = open("my.txt", "r")
content = f.read()
f.close()
prompt = f"""{content}"""
# Get response from Gemini
response = get_llm_response(prompt)

# Print response
filename = f"{secrets.token_hex(2)}.py"

with open(filename, "w") as file:
    file.write(response)

runpy.run_path(filename)
from helperai import get_llm_response
import runpy
f = open("my.txt", "r")
content = f.read()
f.close()
prompt = f"""{content}"""
# Get response from Gemini
response = get_llm_response(prompt)

# Print response
with open("new_script.py", "w") as file:
    file.write(response)
runpy.run_path("new_script.py")
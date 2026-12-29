from helperai import get_llm_response

from pathlib import Path
import http.server
import re
import socketserver
import subprocess
import threading
import webbrowser
import sys

prompt = """
Create a single-file web page (HTML, CSS and JavaScript together) with a calm, professional, editorial look.

CONTENT
- Heading: "One click, one compliment"
- Supporting line: "Press the button when you need a little encouragement."
- Button: "Show my message"
- On click, open a custom popup using the <dialog> element with the text "You are awesome, bro" and a "Close" button.

COLOUR PALETTE (use only these)
- Background: #F3F5F4
- Popup surface: #FFFFFF
- Main text: #14213D
- Secondary text: #5A6478
- Button and accent: #1F4FD8
- Button hover: #173DAA
- Borders: #D9DEE5

TYPOGRAPHY AND LAYOUT
- Use the Manrope font from Google Fonts with a sans-serif fallback.
- Large, bold heading with slightly tight letter spacing; comfortable body text.
- Left-aligned content in a narrow column, vertically centred, with generous white space.
- No card around the main content. Button corners: 8px.

MOTION
- Button: subtle colour change on hover, slight press-down on click, visible focus outline.
- Popup: short fade and scale-in of about 200ms.
- Animate only transform, opacity and colour, so it stays smooth on integrated graphics.
- Respect prefers-reduced-motion.

AVOID
Purple or neon gradients, gradient text, glassmorphism, glowing shadows, floating blobs, emojis and looping animations.

OUTPUT
Return only the raw HTML, starting with <!DOCTYPE html> and ending with </html>. No explanation and no Markdown code fences. Use normal line breaks and indentation. It must be responsive on mobile.
"""
PORT = 8000
FILE_NAME = "index.html"


def extract_html(response):
    response = response.strip()
    if response.startswith("```"):
        first_newline = response.find("\n")
        if first_newline != -1:
            response = response[first_newline + 1:]
        if response.rstrip().endswith("```"):
            response = response.rstrip()[:-3].rstrip()
    return response


def find_tunnel_url(output):
    match = re.search(r"https://[^\s]+(?:\.trycloudflare\.com)", output)
    return match.group(0) if match else None


def main():
    base_dir = Path(__file__).resolve().parent
    index_path = base_dir / FILE_NAME

    webpage_code = extract_html(get_llm_response(prompt))
    if not webpage_code.startswith("<!DOCTYPE html>"):
        raise RuntimeError("The model response did not contain a complete HTML document.")

    index_path.write_text(webpage_code, encoding="utf-8")

    handler = lambda *args, **kwargs: http.server.SimpleHTTPRequestHandler(
        *args, directory=str(base_dir), **kwargs
    )
    try:
        httpd = socketserver.TCPServer(("127.0.0.1", PORT), handler)
    except OSError as exc:
        raise RuntimeError(f"Could not start the server on port {PORT}: {exc}") from exc

    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    print(f"Local server started at http://127.0.0.1:{PORT}/{FILE_NAME}")
    webbrowser.open(index_path.resolve().as_uri())

    process = None
    try:
        process = subprocess.Popen(
            ["cloudflared", "tunnel", "--url", f"http://127.0.0.1:{PORT}"],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
        )

        if sys.stdin.isatty():
            input("Press Enter to stop the server and close the tunnel...\n")
        else:
            print("Tunnel process started; stdin is unavailable, so it will be stopped after startup.")
    except FileNotFoundError:
        print("cloudflared was not found. The local server is still available.")
        if sys.stdin.isatty():
            input("Press Enter to stop the server...\n")
        else:
            try:
                threading.Event().wait()
            except KeyboardInterrupt:
                pass
    except KeyboardInterrupt:
        pass
    finally:
        if process is not None:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
        httpd.shutdown()
        httpd.server_close()
        print("Server and tunnel stopped.")


if __name__ == "__main__":
    main()

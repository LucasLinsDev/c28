import functools, http.server, os, webbrowser

PORTA = 8000
pasta = os.path.dirname(os.path.abspath(__file__))
Handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=pasta)

with http.server.ThreadingHTTPServer(("127.0.0.1", PORTA), Handler) as s:
    url = f"http://localhost:{PORTA}"
    print("Rodando em", url, "(Ctrl+C para parar)")
    webbrowser.open(url)
    try:
        s.serve_forever()
    except KeyboardInterrupt:
        pass
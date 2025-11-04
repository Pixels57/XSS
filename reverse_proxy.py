
#!/usr/bin/env python3
from flask import Flask, request, Response, stream_with_context
import requests
app = Flask(__name__)
target = "http://juice-shop:3000"
def build_headers(query):
    headers = {}
    xframe = query.get('xframe')
    if xframe:
        headers['X-Frame-Options'] = xframe.upper()
    csp = query.get('csp')
    if csp:
        headers['Content-Security-Policy'] = csp
    return headers
@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def proxy(path):
    url = target + '/' + path
    if request.query_string:
        url += '?' + request.query_string.decode('utf-8')
    resp = requests.request(method=request.method, url=url, headers={k:v for k,v in request.headers if k.lower()!='host'}, data=request.get_data(), stream=True, allow_redirects=False)
    excluded = ['content-encoding', 'content-length', 'transfer-encoding', 'connection']
    headers = [(k,v) for (k,v) in resp.raw.headers.items() if k.lower() not in excluded]
    injected = build_headers(request.args)
    for k,v in injected.items():
        headers.append((k,v))
    return Response(stream_with_context(resp.iter_content(chunk_size=1024)), status=resp.status_code, headers=headers)
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3100)

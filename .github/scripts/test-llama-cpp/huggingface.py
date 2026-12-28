"""Stands in for Hugging Face: python3 huggingface.py <port> <folder> <log>.

Serves <folder>/<owner>/<name>/ as the repository <owner>/<name>, with the two
endpoints llama.cpp's application uses: the list of a repository's files, and a
file, from a byte offset when asked. A repository's name says what goes wrong
with it. Every request is written to the log, with its Range and whether it
carried the token, but never the token itself.
"""

import hashlib
import http.server
import json
import os
import sys

PORT, FOLDER, LOG = int(sys.argv[1]), sys.argv[2], sys.argv[3]
TOKEN = 'hf_TESTTOKEN0123456789012345678901234567'
seen = set()

# Every repository's files, read once, so that a request only ever names an
# entry here and never a path on the disk.
REPOSITORIES = {}
for owner in os.scandir(FOLDER):
    for repository in os.scandir(owner.path):
        contents = REPOSITORIES[f'{owner.name}/{repository.name}'] = {}
        for parent, _, names in os.walk(repository.path):
            for name in names:
                full = os.path.join(parent, name)
                with open(full, 'rb') as file:
                    contents[os.path.relpath(full, repository.path)] = file.read()

# Every address there is, by its lowercase form. A redirect names one of these
# and nothing out of the request.
ADDRESSES = {}
for repository, contents in REPOSITORIES.items():
    for address in [f'api/models/{repository}/tree/main', *(f'{repository}/resolve/main/{name}' for name in contents)]:
        ADDRESSES[address.lower()] = address


def first(key):
    if key in seen:
        return False
    seen.add(key)
    return True


class Handler(http.server.BaseHTTPRequestHandler):
    def answer(self, status, body=b'', headers=None):
        self.send_response(status)
        for name, value in (headers or {}).items():
            self.send_header(name, value)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        authorization = self.headers.get('Authorization')
        allowed = authorization == f'Bearer {TOKEN}'
        with open(LOG, 'a') as log:
            print(
                self.path,
                self.headers.get('Range', '-'),
                'token' if allowed else 'other-token' if authorization else 'anonymous',
                file=log,
            )

        path = self.path.split('?')[0].strip('/')
        # Hugging Face sends a repository named in another case to its own name.
        known = ADDRESSES.get(path.lower())
        if known and known != path:
            self.answer(307, headers={'Location': f'/{known}'})
            return
        if path.startswith('api/models/'):
            repository = path.removeprefix('api/models/').removesuffix('/tree/main')
            self.list_files(repository, allowed)
        else:
            repository, _, name = path.partition('/resolve/main/')
            self.send_file(repository, name, allowed)

    def list_files(self, repository, allowed):
        # Hugging Face answers 401, not 404, for a repository that is not there.
        if repository not in REPOSITORIES or (repository.endswith('-private') and not allowed):
            self.answer(401)
            return
        if repository.endswith('-busy') and first(self.path):
            self.answer(503)
            return
        files = []
        for name, data in sorted(REPOSITORIES[repository].items()):
            oid = hashlib.sha256(data).hexdigest()
            if repository.endswith('-corrupt'):
                oid = '0' * 64
            files.append({'type': 'file', 'path': name, 'size': len(data), 'lfs': {'oid': oid}})
        if repository.endswith('-huge'):
            files[0]['size'] = 10**15
        self.answer(200, json.dumps(files).encode())

    def send_file(self, repository, name, allowed):
        # A gated repository lists its files to anyone and sends them to no one
        # who has not accepted its terms.
        if repository.endswith(('-gated', '-private')) and not allowed:
            self.answer(401)
            return
        data = REPOSITORIES.get(repository, {}).get(name)
        if data is None:
            self.answer(404)
            return
        start = 0
        if repository.endswith('-norange') and self.headers.get('Range'):
            # The whole file, whatever part was asked for. curl hangs up on it.
            self.send_response(200)
            self.send_header('Content-Length', str(len(data)))
            self.end_headers()
            return
        if self.headers.get('Range'):
            start = int(self.headers['Range'].removeprefix('bytes=').rstrip('-'))
        if start >= len(data):
            self.answer(416)
            return
        rest = data[start:]
        self.send_response(206 if start else 200)
        if start:
            self.send_header('Content-Range', f'bytes {start}-{len(data) - 1}/{len(data)}')
        self.send_header('Content-Length', str(len(rest)))
        self.end_headers()
        if repository.endswith('-dropped') and first(self.path):
            rest = rest[: len(rest) // 2]
        if repository.endswith('-norange') and (first(self.path) or first(f'{self.path} again')):
            rest = rest[: len(rest) // 2]
        if repository.endswith('-dead'):
            return
        if repository.endswith('-stuck') and first(self.path):
            self.wfile.write(rest[: len(rest) // 2])
            self.wfile.flush()
            self.rfile.read(1)
            return
        self.wfile.write(rest)

    def log_message(self, *args):
        pass


http.server.ThreadingHTTPServer(('0.0.0.0', PORT), Handler).serve_forever()

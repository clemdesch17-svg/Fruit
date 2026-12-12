#!/usr/bin/env python3
"""Faux serveur ElevenLabs pour tester voix_elevenlabs.py sans clé ni crédit.

    python3 montage/tests/faux_elevenlabs.py <audio_a_renvoyer> [port]

Répond à POST /v1/text-to-speech/<voice_id>/with-timestamps avec l'audio donné et un
alignement par caractère (réparti sur la durée), comme l'API réelle. Refuse (401) une
requête sans en-tête xi-api-key ou avec un autre modèle que eleven_v3.
"""
import base64
import json
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

AUDIO = open(sys.argv[1], "rb").read()
DUREE = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                              sys.argv[1]], capture_output=True, text=True).stdout)


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        sys.stderr.write("FAUX-ELEVENLABS " + (a[0] % a[1:]) + "\n")

    def repondre(self, code, obj):
        b = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        if self.path.startswith("/v1/voices"):
            return self.repondre(200, {"voices": [{"voice_id": "voix_test_pato", "name": "Test Pato", "labels": {}}]})
        self.repondre(404, {"detail": "inconnu"})

    def do_POST(self):
        corps = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if not self.headers.get("xi-api-key") or corps.get("model_id") != "eleven_v3":
            return self.repondre(401, {"detail": "clé ou modèle invalide"})
        if "/with-timestamps" not in self.path:
            return self.repondre(404, {"detail": "inconnu"})
        texte = corps["text"]
        n = len(texte)
        pas = DUREE / max(1, n)
        al = {"characters": list(texte),
              "character_start_times_seconds": [round(k * pas, 3) for k in range(n)],
              "character_end_times_seconds": [round((k + 1) * pas, 3) for k in range(n)]}
        self.repondre(200, {"audio_base64": base64.b64encode(AUDIO).decode(), "alignment": al,
                            "normalized_alignment": al})


HTTPServer(("127.0.0.1", int(sys.argv[2]) if len(sys.argv) > 2 else 8765), H).serve_forever()

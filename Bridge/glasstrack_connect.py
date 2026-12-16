#!/usr/bin/env python3
# Glasstrack Connect local bridge - standard library only.
# Compatible with Python 3.8+; Python 3.8 is the final Python line supporting Windows 7.
from __future__ import print_function
import base64
import hashlib
import hmac
import json
import os
import re
import socket
import struct
import sys
import threading
import time
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

APP_NAME = "Glasstrack Connect"
VERSION = "1.0.0"
HOST = "127.0.0.1"
PORT = 47831
TOKEN = "gtc_BpiOUBb6_aMaiL61WXb2jx2nv1c4eQeHjt-ZcwbHqDA"
MAX_MESSAGE = 2 * 1024 * 1024
WS_GUID = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"
BASE_DIR = Path(__file__).resolve().parent

ALLOWED_COMMANDS = {"play", "pause", "toggle", "next", "previous", "prev", "seek", "setVolume", "set_volume", "mute", "shuffle"}


def json_bytes(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


def read_exact(stream, length):
    chunks = []
    remaining = length
    while remaining > 0:
        chunk = stream.read(remaining)
        if not chunk:
            return None
        chunks.append(chunk)
        remaining -= len(chunk)
    return b"".join(chunks)


def send_frame(sock, payload, opcode=1, lock=None):
    if isinstance(payload, str):
        payload = payload.encode("utf-8")
    length = len(payload)
    if length > MAX_MESSAGE:
        return False
    if length < 126:
        header = struct.pack("!BB", 0x80 | opcode, length)
    elif length <= 65535:
        header = struct.pack("!BBH", 0x80 | opcode, 126, length)
    else:
        header = struct.pack("!BBQ", 0x80 | opcode, 127, length)
    try:
        if lock:
            with lock:
                sock.sendall(header + payload)
        else:
            sock.sendall(header + payload)
        return True
    except (OSError, socket.error):
        return False


def read_frame(handler):
    first = read_exact(handler.rfile, 2)
    if not first:
        return None, None
    b1, b2 = first[0], first[1]
    opcode = b1 & 0x0F
    masked = bool(b2 & 0x80)
    length = b2 & 0x7F
    if length == 126:
        raw = read_exact(handler.rfile, 2)
        if not raw:
            return None, None
        length = struct.unpack("!H", raw)[0]
    elif length == 127:
        raw = read_exact(handler.rfile, 8)
        if not raw:
            return None, None
        length = struct.unpack("!Q", raw)[0]
    if length > MAX_MESSAGE:
        return 8, None
    mask = read_exact(handler.rfile, 4) if masked else None
    payload = read_exact(handler.rfile, length)
    if payload is None:
        return None, None
    if masked and mask:
        payload = bytes(byte ^ mask[index % 4] for index, byte in enumerate(payload))
    return opcode, payload


class BridgeServer(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True

    def __init__(self, address, handler):
        super(BridgeServer, self).__init__(address, handler)
        self.state_lock = threading.RLock()
        self.state = {"schema": "glasstrack-connect-state/1", "app": "Glasstrack Pro", "track": None, "playback": {"state": "stopped"}, "lyrics": {"available": False, "lines": []}, "timestamp": int(time.time() * 1000)}
        self.clients = []
        self.client_lock = threading.RLock()
        self.sequence = 0

    def add_client(self, sock, role):
        client = {"socket": sock, "role": role, "lock": threading.Lock(), "connected_at": time.time()}
        with self.client_lock:
            self.clients.append(client)
        return client

    def remove_client(self, client):
        with self.client_lock:
            if client in self.clients:
                self.clients.remove(client)

    def count_clients(self, role=None):
        with self.client_lock:
            return sum(1 for c in self.clients if role is None or c["role"] == role)

    def send_to(self, client, message):
        return send_frame(client["socket"], json_bytes(message), 1, client["lock"])

    def broadcast(self, message, roles=None, exclude=None):
        dead = []
        with self.client_lock:
            clients = list(self.clients)
        for client in clients:
            if client is exclude:
                continue
            if roles and client["role"] not in roles:
                continue
            if not self.send_to(client, message):
                dead.append(client)
        for client in dead:
            self.remove_client(client)

    def update_state(self, state):
        if not isinstance(state, dict):
            return
        with self.state_lock:
            self.sequence += 1
            state = dict(state)
            state["sequence"] = self.sequence
            state["bridgeReceivedAt"] = int(time.time() * 1000)
            self.state = state
            seq = self.sequence
        self.broadcast({"type": "state", "sequence": seq, "data": state}, roles={"client"})
        self.broadcast({"type": "state_ack", "sequence": seq, "clientCount": self.count_clients("client")}, roles={"player"})

    def get_state(self):
        with self.state_lock:
            return dict(self.state)

    def send_command(self, command, value=None, request_id=None):
        action = str(command or "")
        if action not in ALLOWED_COMMANDS:
            return False, "unknown_command"
        payload = {"type": "command", "action": action, "requestId": request_id or ("cmd-%d" % int(time.time() * 1000))}
        if value is not None:
            payload["value"] = value
        players = self.count_clients("player")
        self.broadcast(payload, roles={"player"})
        return players > 0, ("sent" if players else "player_not_connected")


class Handler(BaseHTTPRequestHandler):
    server_version = "GlasstrackConnect/1.0"
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt, *args):
        # Logs are compact and never expose the local WebSocket token.
        message = re.sub(r"(?i)(token=)[^&\s]+", r"\1[redacted]", fmt % args)
        sys.stdout.write("[HTTP] %s - %s\n" % (self.address_string(), message))

    def _send_json(self, status, body):
        raw = json_bytes(body)
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization, X-Glasstrack-Token")
        self.send_header("Access-Control-Allow-Private-Network", "true")
        self.end_headers()
        self.wfile.write(raw)

    def _authorized(self, query=None, body=None):
        supplied = self.headers.get("X-Glasstrack-Token", "")
        auth = self.headers.get("Authorization", "")
        if auth.lower().startswith("bearer "):
            supplied = auth[7:].strip()
        if query and query.get("token"):
            supplied = query.get("token", [""])[0]
        if isinstance(body, dict) and body.get("token"):
            supplied = body.get("token")
        return hmac.compare_digest(str(supplied), TOKEN)

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization, X-Glasstrack-Token")
        self.send_header("Access-Control-Allow-Private-Network", "true")
        self.send_header("Content-Length", "0")
        self.end_headers()

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        query = urllib.parse.parse_qs(parsed.query)
        if path == "/ws":
            self._handle_websocket(query)
            return
        if path == "/api/health":
            self._send_json(200, {"ok": True, "name": APP_NAME, "version": VERSION, "host": HOST, "port": PORT, "players": self.server.count_clients("player"), "clients": self.server.count_clients("client"), "websocket": "/ws"})
            return
        if path == "/api/state":
            if not self._authorized(query=query):
                self._send_json(401, {"ok": False, "error": "unauthorized"})
                return
            self._send_json(200, {"ok": True, "data": self.server.get_state()})
            return
        if path == "/api/protocol":
            self._send_json(200, {"name": "Glasstrack Connect Protocol", "version": "1", "websocket": "ws://127.0.0.1:47831/ws", "roles": ["player", "client"], "commands": sorted(ALLOWED_COMMANDS), "note": "Local loopback only. Auth token required."})
            return
        if path in ("/", "/widget", "/widget.html"):
            return self._serve_file("widget.html", "text/html; charset=utf-8")
        if path == "/widget.js":
            return self._serve_file("widget.js", "application/javascript; charset=utf-8")
        if path == "/widget.css":
            return self._serve_file("widget.css", "text/css; charset=utf-8")
        self._send_json(404, {"ok": False, "error": "not_found"})

    def _serve_file(self, filename, content_type):
        file_path = BASE_DIR / filename
        if not file_path.exists():
            self._send_json(404, {"ok": False, "error": "file_missing"})
            return
        raw = file_path.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(raw)

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path != "/api/command":
            self._send_json(404, {"ok": False, "error": "not_found"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length < 1 or length > 65536:
                self._send_json(413, {"ok": False, "error": "invalid_length"})
                return
            body = json.loads(self.rfile.read(length).decode("utf-8"))
        except Exception:
            self._send_json(400, {"ok": False, "error": "invalid_json"})
            return
        if not self._authorized(body=body):
            self._send_json(401, {"ok": False, "error": "unauthorized"})
            return
        accepted, result = self.server.send_command(body.get("action"), body.get("value"), body.get("requestId"))
        self._send_json(202 if accepted else 409, {"ok": accepted, "result": result, "playerConnected": self.server.count_clients("player")})

    def _handle_websocket(self, query):
        if not self._authorized(query=query):
            self.send_error(401, "Unauthorized")
            return
        role = query.get("role", ["client"])[0]
        if role not in ("player", "client"):
            self.send_error(400, "Invalid role")
            return
        origin = self.headers.get("Origin", "")
        allowed_origins = ("", "null", "file://", "http://127.0.0.1:%d" % PORT, "http://localhost:%d" % PORT)
        if origin not in allowed_origins:
            self.send_error(403, "Origin not allowed")
            return
        key = self.headers.get("Sec-WebSocket-Key", "")
        if not key or self.headers.get("Upgrade", "").lower() != "websocket":
            self.send_error(400, "WebSocket upgrade required")
            return
        accept = base64.b64encode(hashlib.sha1((key + WS_GUID).encode("ascii")).digest()).decode("ascii")
        self.send_response(101, "Switching Protocols")
        self.send_header("Upgrade", "websocket")
        self.send_header("Connection", "Upgrade")
        self.send_header("Sec-WebSocket-Accept", accept)
        self.end_headers()
        self.wfile.flush()
        client = self.server.add_client(self.connection, role)
        try:
            if role == "client":
                self.server.send_to(client, {"type": "state", "sequence": self.server.sequence, "data": self.server.get_state()})
            else:
                self.server.send_to(client, {"type": "bridge_info", "version": VERSION, "clientCount": self.server.count_clients("client")})
            while True:
                opcode, payload = read_frame(self)
                if opcode is None:
                    break
                if opcode == 8:
                    send_frame(self.connection, b"", 8, client["lock"])
                    break
                if opcode == 9:
                    send_frame(self.connection, payload or b"", 10, client["lock"])
                    continue
                if opcode != 1 or payload is None:
                    continue
                try:
                    message = json.loads(payload.decode("utf-8"))
                except Exception:
                    continue
                if not isinstance(message, dict):
                    continue
                if role == "player" and message.get("type") == "state":
                    self.server.update_state(message.get("data", {}))
                elif role == "client" and message.get("type") == "command":
                    accepted, result = self.server.send_command(message.get("action"), message.get("value"), message.get("requestId"))
                    self.server.send_to(client, {"type": "command_ack", "requestId": message.get("requestId", ""), "ok": accepted, "result": result})
                elif message.get("type") == "ping":
                    self.server.send_to(client, {"type": "pong", "timestamp": int(time.time() * 1000)})
        except (OSError, socket.error, ValueError):
            pass
        finally:
            self.server.remove_client(client)


def main():
    print("=" * 60)
    print("  GLASSTRACK CONNECT  v%s" % VERSION)
    print("=" * 60)
    print("Servidor local: http://%s:%d" % (HOST, PORT))
    print("Widget:         http://%s:%d/widget.html" % (HOST, PORT))
    print("Estado:         http://%s:%d/api/health" % (HOST, PORT))
    print("Autenticación: token local configurado (no se muestra en consola).")
    print("Solo escucha en 127.0.0.1; no es accesible desde otros equipos.")
    print("Deja esta ventana abierta mientras uses widgets externos.")
    print("Presiona Ctrl+C para detener el puente.\n")
    try:
        server = BridgeServer((HOST, PORT), Handler)
    except OSError as error:
        print("No se pudo abrir el puerto %d: %s" % (PORT, error))
        print("Cierra otra instancia de Glasstrack Connect o cambia PORT en los archivos de configuración.")
        input("Presiona Enter para cerrar...")
        return 2
    try:
        server.serve_forever(poll_interval=0.4)
    except KeyboardInterrupt:
        print("\nDeteniendo Glasstrack Connect...")
    finally:
        with server.client_lock:
            clients = list(server.clients)
        for client in clients:
            try: send_frame(client["socket"], b"", 8, client["lock"])
            except Exception: pass
        server.shutdown()
        server.server_close()
    return 0

if __name__ == "__main__":
    sys.exit(main())

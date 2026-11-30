from http.server import HTTPServer, BaseHTTPRequestHandler

class SayfaIsleyici(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        mesaj = "<h1>Merhaba YZO 205!</h1><p>Docker ile yayinda! Surum 2</p>"
        self.wfile.write(mesaj.encode("utf-8"))

if __name__ == "__main__":
    sunucu = HTTPServer(("0.0.0.0", 8000), SayfaIsleyici)
    print("Sunucu 8000 portunda calisiyor...")
    sunucu.serve_forever()
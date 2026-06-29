# -*- coding: utf-8 -*-
import os
import re
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
import urllib.parse

# Automatyczne upewnienie się, że struktura folderów istnieje
os.makedirs("projekty", exist_ok=True)
os.makedirs(os.path.join("assets", "img"), exist_ok=True)

# KOD SZABLONU STRONY GENERATORA (HTML + CSS)
HTML_FORM = """<!DOCTYPE html>
<html lang="pl">
<head>
    <meta charset="UTF-8">
    <title>HAPPY CUP ;) | Generator</title>
    <style>
        body { background-color: #0a0a0c; color: #f5f5f7; font-family: 'Arial', sans-serif; padding: 40px 5%; margin: 0; }
        .container { max-width: 700px; margin: 0 auto; background: #16161a; padding: 40px; border-radius: 8px; box-shadow: 0 20px 40px rgba(0,0,0,0.5); }
        h1 { color: #fff200; margin-top: 0; font-size: 28px; text-transform: uppercase; letter-spacing: -1px; }
        p.sub { color: #a0a0a5; font-size: 11px; margin-bottom: 30px; text-transform: uppercase; font-weight: bold; letter-spacing: 1px; }
        .form-group { display: flex; flex-direction: column; margin-bottom: 20px; }
        label { font-size: 11px; font-weight: bold; text-transform: uppercase; color: #a0a0a5; margin-bottom: 8px; letter-spacing: 1px; }
        input, select, textarea { background-color: #0d0d11; color: #fff; border: 1px solid #33333b; padding: 12px; font-size: 14px; border-radius: 4px; outline: none; }
        input:focus, select:focus, textarea:focus { border-color: #fff200; }
        button { width: 100%; background-color: #fff200; color: #0a0a0c; border: none; padding: 16px; font-size: 14px; font-weight: bold; text-transform: uppercase; cursor: pointer; margin-top: 20px; border-radius: 4px; transition: 0.2s; }
        button:hover { background-color: #e6da00; transform: translateY(-2px); }
    </style>
</head>
<body>
    <div class="container">
        <h1>HAPPY CUP  ;)</h1>
        <p class="sub">Webowy Generator Podstron i Aktualizator Portfolio</p>
        <form action="/generate" method="POST">
            <div class="form-group"><label>Nazwa Projektu *</label><input type="text" name="title" placeholder="np. Gyozilla Gdansk" required></div>
            <div class="form-group"><label>Kategoria (np. TELEDYSK) *</label><input type="text" name="category" placeholder="np. Dynamic Gastro Reels" required></div>
            <div class="form-group">
                <label>Filtr Biblioteki</label>
                <select name="filt">
                    <option value="gastro">gastro (Gastronomia / Reels)</option>
                    <option value="mv">mv (Teledyski / Shorty)</option>
                    <option value="vfx">vfx (VFX & Art)</option>
                </select>
            </div>
            <div class="form-group"><label>Opis Projektu</label><textarea name="desc" rows="4" placeholder="Opisz wizje, klimat filmu oraz lokacje..."></textarea></div>
            <div class="form-group"><label>Reżyseria / Scenariusz</label><input type="text" name="director" value="Happy Cup Crew"></div>
            <div class="form-group"><label>Zdjęcia</label><input type="text" name="dop" value="Happy Cup Crew"></div>
            <div class="form-group"><label>Postprodukcja & VFX</label><input type="text" name="vfx" value="Happy Cup Crew"></div>
            <div class="form-group"><label>Kamera / Profil</label><input type="text" name="camera" value="Sony Alpha 7 III (S-Log Profile)"></div>
            <div class="form-group"><label>Stabilizacja</label><input type="text" name="stabilizer" value="DJI Ronin"></div>
            <div class="form-group"><label>Soft Postprodukcja</label><input type="text" name="software" value="Blender, Foundry Nuke, DaVinci Resolve"></div>
            <div class="form-group"><label>Link Embed Wideo (YT/Vimeo)</label><input type="text" name="video_url" value="https://www.youtube.com/embed/dQw4w9WgXcQ"></div>
            <div class="form-group"><label>Nazwa zdjęcia głównego (np. film1.jpg) *</label><input type="text" name="hero_img" placeholder="Wpisz dokladnie nazwe pliku, ktory wrzucisz do assets/img/" required></div>
            <div class="form-group"><label>Nazwy kadrów do galerii (rozdziel przecinkami)</label><input type="text" name="gallery_raw" placeholder="np. kadr1.jpg, kadr2.jpg, kadr3.jpg"></div>
            <button type="submit">Wygeneruj projekt i zaktualizuj witrynę</button>
        </form>
    </div>
</body>
</html>
"""

class WebGeneratorHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(HTML_FORM.encode("utf-8"))
        else:
            self.send_error(404, "Not Found")

    def do_POST(self):
        if self.path == "/generate":
            try:
                content_length = int(self.headers['Content-Length'])
                post_data = self.rfile.read(content_length).decode('utf-8')
                
                # Bezpieczne parsowanie danych z uwzględnieniem kodowania UTF-8
                fields = urllib.parse.parse_qs(post_data, keep_blank_values=True)
                
                title = fields.get('title', [''])[0].strip()
                category = fields.get('category', [''])[0].strip()
                filt = fields.get('filt', ['gastro'])[0].strip()
                desc = fields.get('desc', [''])[0].strip()
                director = fields.get('director', ['Happy Cup Crew'])[0].strip()
                dop = fields.get('dop', ['Happy Cup Crew'])[0].strip()
                vfx = fields.get('vfx', ['Happy Cup Crew'])[0].strip()
                camera = fields.get('camera', ['Sony Alpha 7 III (S-Log Profile)'])[0].strip()
                stabilizer = fields.get('stabilizer', ['DJI Ronin'])[0].strip()
                software = fields.get('software', ['Blender, Foundry Nuke, DaVinci Resolve'])[0].strip()
                video_url = fields.get('video_url', [''])[0].strip()
                hero_img = fields.get('hero_img', [''])[0].strip() or "film1.jpg"
                gallery_raw = fields.get('gallery_raw', [''])[0].strip()

                # Zamiana polskich znaków diakrytycznych w nazwie pliku (slug) na bezpieczne odpowiedniki
                pl_chars = str.maketrans("ąćęłńóśźżĄĆĘŁŃÓŚŹŻ ", "acelnoszzACELNOSZZ-")
                clean_title = title.translate(pl_chars).lower()
                slug = re.sub(r'[^a-z0-9_-]', '', clean_title)
                
                filename = os.path.join("projekty", f"projekt-{slug}.html")
                web_path = f"projekty/projekt-{slug}.html"
                
                gallery_items = [img.strip() for img in gallery_raw.split(',') if img.strip()] if gallery_raw else ["film1.jpg", "film2.jpg", "film3.jpg"]
                
                gallery_html = ""
                for i, img in enumerate(gallery_items):
                    modifier = ""
                    if i % 4 == 0: modifier = " item-wide"
                    elif i % 4 == 3: modifier = " item-tall"
                    gallery_html += f'                <div class="gallery-item{modifier}"><img src="../assets/img/{img}" alt="Kadr"></div>\n'

                template = f"""<!DOCTYPE html>
<html lang="pl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} | HAPPY CUP</title>
    <link rel="stylesheet" href="../style.css">
</head>
<body class="subpage-body">
    <header class="site-header">
        <div class="logo"><a href="../index.html" style="text-decoration: none; color: inherit;">HAPPY CUP</a> <span class="logo-icon">;)</span></div>
        <nav class="nav-menu">
            <a href="../portfolio.html" class="nav-link">Projekty</a>
            <a href="../index.html#o-nas" class="nav-link">O nas</a>
            <a href="../oferta.html" class="nav-link">Oferta</a>
            <a href="../index.html#kontakt" class="nav-link">Kontakt</a>
        </nav>
    </header>

    <main>
        <section class="project-hero">
            <div class="project-hero-bg"><img src="../assets/img/{hero_img}" alt="Hero Image" class="p-hero-img"></div>
            <div class="project-hero-content"><span class="project-category">{category.upper()}</span><h1 class="project-main-title">{title.upper()}</h1></div>
        </section>

        <section class="project-details-section">
            <div class="project-details-container">
                <div class="project-meta-left"><h2>O Projekcie</h2><p class="project-description">{desc}</p></div>
                <div class="project-meta-right">
                    <div class="meta-credit-box"><h3>EKIPA</h3><p><strong>Reżyseria / Scenariusz:</strong> {director}</p><p><strong>Zdjęcia:</strong> {dop}</p><p><strong>Postprodukcja & VFX:</strong> {vfx}</p></div>
                    <div class="meta-credit-box"><h3>ARSENAŁ</h3><p><strong>Kamera:</strong> {camera}</p><p><strong>Stabilizacja:</strong> {stabilizer}</p><p><strong>Postprodukcja:</strong> {software}</p></div>
                </div>
            </div>
        </section>

        <section id="project-video-watch" class="watch-video-section">
            <div class="watch-video-container"><div class="video-player-wrapper"><iframe src="{video_url}" frameborder="0" allowfullscreen></iframe></div></div>
        </section>

        <section class="project-gallery-section">
            <div class="gallery-title-wrapper"><h2 class="section-title white-title">Kadry & Backstage</h2></div>
            <div class="project-gallery-grid">{gallery_html}</div>
        </section>
    </main>

    <footer class="site-footer">
        <div class="footer-container">
            <div class="footer-bottom" style="border-top: 1px solid rgba(255,255,255,0.05); padding-top: 40px;">
                <p class="copyright">© 2026 HAPPY CUP. All rights reserved.</p>
            </div>
        </div>
    </footer>

    <button class="btn-back-to-top">↑</button>
    <div class="custom-cursor"></div>
   <script>
    const header = document.querySelector('.site-header');
    window.addEventListener('scroll', function() {{
        if (window.pageYOffset > 50) {{ header.classList.add('scrolled'); }}
        else {{ header.classList.remove('scrolled'); }}
    }});

    const backToTopBtn = document.querySelector('.btn-back-to-top');
    window.addEventListener('scroll', function() {{
        if (window.pageYOffset > 300) {{ backToTopBtn.classList.add('visible'); }}
        else {{ backToTopBtn.classList.remove('visible'); }}
    }});
    backToTopBtn.addEventListener('click', function() {{ window.scrollTo({{ top: 0, behavior: 'smooth' }}); }});

    const cursor = document.querySelector('.custom-cursor');
    window.addEventListener('mousemove', function(e) {{
        cursor.style.left = e.clientX + 'px';
        cursor.style.top = e.clientY + 'px';
    }});
    document.querySelectorAll('.nav-link, .logo, .gallery-item, .btn-back-to-top').forEach(link => {{
        link.addEventListener('mouseenter', () => cursor.classList.add('hover-link'));
        link.addEventListener('mouseleave', () => cursor.classList.remove('hover-link'));
    }});
</script>
</body>
</html>"""

                # Zapis pliku podstrony w UTF-8
                with open(filename, "w", encoding="utf-8") as f:
                    f.write(template)
                    
                # Aktualizacja portfolio.html
                if os.path.exists("portfolio.html"):
                    with open("portfolio.html", "r", encoding="utf-8") as f:
                        port_content = f.read()
                    
                    new_item = f"""                <a href="{web_path}" class="project-card archive-item" data-category="{filt}">
                    <div class="project-thumbnail">
                        <img src="assets/img/{hero_img}" alt="{title}">
                        <div class="project-hover-info">
                            <h3>{title}</h3>
                            <p>{category}</p>
                            <span class="project-tag">ZOBACZ PROJEKT →</span>
                        </div>
                    </div>
                </a>
"""
                    
                    if '<div class="archive-grid">' in port_content:
                        updated_port = port_content.replace('<div class="archive-grid">', f'<div class="archive-grid">\n{new_item}')
                        with open("portfolio.html", "w", encoding="utf-8") as f:
                            f.write(updated_port)

                # Przesłanie jasnej informacji zwrotnej do przeglądarki
                self.send_response(200)
                self.send_header("Content-type", "text/html; charset=utf-8")
                self.end_headers()
                success_msg = f"<html><body style='background:#0a0a0c; color:#fff200; font-family:Arial, sans-serif; text-align:center; padding-top:100px;'><h2>SUKCES!</h2><p style='color:#fff;'>Pomyslnie utworzono plik: <b>{filename}</b><br>oraz dopisano projekt do biblioteki portfolio.html!</p><br><a href='/' style='color:#fff200; font-weight:bold; text-decoration:none;'>← Dodaj kolejny projekt</a></body></html>"
                self.wfile.write(success_msg.encode("utf-8"))

            except Exception as e:
                self.send_response(500)
                self.send_header("Content-type", "text/html; charset=utf-8")
                self.end_headers()
                err_msg = f"<html><body><h2>Blad serwera:</h2><p>{str(e)}</p></body></html>"
                self.wfile.write(err_msg.encode("utf-8"))

    def log_message(self, format, *args):
        return

def run(server_class=HTTPServer, handler_class=WebGeneratorHandler, port=8080):
    server_address = ('', port)
    httpd = server_class(server_address, handler_class)
    print(f"Serwer Happy Cup dziala na porcie {port}. Otwieram panel...")
    webbrowser.open(f"http://localhost:{port}")
    httpd.serve_forever()

if __name__ == "__main__":
    run()
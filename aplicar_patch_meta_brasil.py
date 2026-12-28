if 'rel="manifest"' not in html:
    html = html.replace("<title>Meta Brasil 2027</title>", "<title>Meta Brasil 2027</title>\n" + head_tags, 1)

# 2. aplicarIconeApp() with fallback to ./icon/192.png -> config.appIconEmoji || "🇧🇷"
new_fn = """    function aplicarIconeApp() {
      const box = document.getElementById("appLogoBox");
      if (!box) return;
      if (config.appLogoDataUrl) {
        box.innerHTML = `<img src="${config.appLogoDataUrl}" alt="Logo" class="w-full h-full object-cover">`;
        return;
      }
      const img = document.createElement("img");
      img.src = "./icon/192.png";
      img.alt = "Logo";
      img.className = "w-full h-full object-cover";
      img.onerror = () => { box.textContent = config.appIconEmoji || "🇧🇷"; };
      box.innerHTML = "";
      box.appendChild(img);
    }"""
html = re.sub(
    r"function aplicarIconeApp\(\)\s*\{[\s\S]*?\n    \}",
    new_fn,
    html,
    count=1,
)

# 3. Register ./sw.js on DOMContentLoaded
if "serviceWorker.register" not in html:
    html = html.replace(
        "atualizarTela(); AgendaModulo.iniciar(calDiary); sincronizarPlanilhaAgora();",
        'atualizarTela(); AgendaModulo.iniciar(calDiary); sincronizarPlanilhaAgora();\n      if ("serviceWorker" in navigator) { navigator.serviceWorker.register("./sw.js").catch(() => {}); }',
        1,
    )

out = path.with_name(path.stem + "-pwa.html")
out.write_text(html, encoding="utf-8")
print(f"Atualizado: {out} ({len(html.splitlines())} linhas)")

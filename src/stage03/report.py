"""Versão HTML local do relatório da reunião, com PNGs incorporados."""
import base64
from html import escape
import re
from pathlib import Path

DOC = Path("docs/stage03")
CSS = """
:root{color-scheme:light;--ink:#142f44;--teal:#00776c;--line:#d7e1e7}
*{box-sizing:border-box}body{margin:0;color:var(--ink);background:white;font:17px/1.63 system-ui, sans-serif}
main{width:min(96%,1040px);margin:40px auto 90px;padding:0 3%}
h1,h2{line-height:1.18;letter-spacing:-.035em;text-wrap:balance}
h1{font-size:clamp(2rem,5.7vw,3.8rem);margin:.2em 0 .38em;max-width:22ch}
h1+p{color:var(--teal);font-weight:600;font-size:.94em}
h2{color:#093f53;font-size:1.8em;border-top:1px solid var(--line);padding-top:1em;margin-top:1.6em}
a{color:var(--teal);text-underline-offset:3px}p{max-width:88ch}strong{color:#0b4c59}
figure{margin:32px 0}img{display:block;width:100%;height:auto}
.wrap{overflow:auto;margin:1.25em 0}table{border-collapse:collapse;width:100%;font-size:.89rem;line-height:1.45;font-variant-numeric:tabular-nums}
td,th{padding:.7em .78em;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
thead{color:white;background:#123c51}tbody tr:nth-child(even){background:#f1f7f7}
.num{text-align:right;white-space:nowrap}nav{display:flex;gap:.6em 1.5em;flex-wrap:wrap;font-size:.89rem;margin:1.5em 0}
@media(max-width:600px){body{font-size:16px}main{margin-top:25px}h2{font-size:1.55em}td,th{min-width:7em}td:first-child{min-width:11em}}
@media print{@page{size:A4;margin:15mm}body{font-size:10.5pt}main{padding:0;margin:0;width:100%}nav{display:none}
figure,tr,h1,h2{break-inside:avoid}h1,h2{break-after:avoid}h1{font-size:26pt}h2{font-size:16pt}p{orphans:3;widows:3}
.wrap{overflow:visible}table{font-size:9pt}th,td{padding:.32em .52em}thead{color:var(--ink);background:white}
img{max-width:100%}a{text-decoration:none}}
"""


def inline(s):
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escape(s))
    return re.sub(r"\[([^]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)


def build():
    path = DOC/"RELATORIO.md"
    chunks = path.read_text("utf8").strip().split("\n\n")
    sections = []
    output = ['<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">',
              '<meta name="viewport" content="width=device-width, initial-scale=1">',
              '<title>Risco de crédito e lógica fuzzy | Etapa 3</title>',
              '<style>'+CSS+'</style></head><body><main>']
    for s in chunks:
        if s.startswith("# "):
            output.append("<h1>"+inline(s[2:])+"</h1>")
        elif s.startswith("## "):
            idx = len(sections)
            if idx == 0:
                output.append("NAVIGATION")
            sections.append(f'<a href="#s{idx}">{inline(s[3:])}</a>')
            output.append(f'<h2 id="s{idx}">{inline(s[3:])}</h2>')
        elif s.startswith("!["):
            alt, file = re.fullmatch(r"!\[([^]]+)\]\(([^)]+)\)", s).groups()
            data = base64.b64encode((DOC/file).read_bytes()).decode()
            output.append(f'<figure><img alt="{escape(alt)}" src="data:image/png;base64,{data}"></figure>')
        elif s.startswith("|"):
            lines = [[cell.strip() for cell in row[1:-1].split("|")] for row in s.splitlines()]
            output.append('<div class="wrap"><table><thead>')
            for i, cells in enumerate(lines):
                if i == 1:
                    output.append("</thead><tbody>")
                    continue
                if len(cells) != len(lines[1]):
                    raise ValueError("Tabela irregular")
                tag = "th" if i == 0 else "td"
                output.append("<tr>")
                for j, cell in enumerate(cells):
                    attr = ' class="num"' if lines[1][j].endswith(":") else ""
                    output.append(f"<{tag}{attr}>"+inline(cell)+f"</{tag}>")
                output.append("</tr>")
            output.append("</tbody></table></div>")
        elif s.startswith("1. "):
            output.append("<ol>"+"".join("<li>"+inline(t[3:])+"</li>" for t in s.splitlines())+"</ol>")
        else:
            output.append("<p>"+inline(s)+"</p>")
    output.append("</main></body></html>")
    html = "\n".join(output).replace("NAVIGATION", "<nav>"+"".join(sections)+"</nav>")
    (DOC/"RELATORIO.html").write_text(html+"\n", encoding="utf8", newline="\n")


if __name__ == "__main__":
    build()

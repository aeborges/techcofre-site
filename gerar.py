"""Gera o site estático (index, eula, privacidade) a partir dos .md de ../TechCofre/docs.
Os dados públicos NÃO incluem o CPF."""
import html, re, pathlib
AQUI = pathlib.Path(__file__).parent
DOCS = AQUI.parent / "TechCofre" / "docs"
CSS = "body{font:16px/1.6 system-ui,sans-serif;max-width:46rem;margin:2rem auto;padding:0 1rem;color:#222}h1,h2{line-height:1.2}nav a{margin-right:1rem}table{border-collapse:collapse}td,th{border:1px solid #ccc;padding:.4rem .7rem}a{color:#0b5cad}"
NAV = '<nav><a href="index.html">TechCofre</a><a href="eula.html">Licença de uso (EULA)</a><a href="privacidade.html">Privacidade</a></nav>'

def inline(t):
    t = html.escape(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
    return t

def md(texto):
    out, lista = [], False
    for ln in texto.splitlines():
        m = re.match(r"(#+) (.*)", ln)
        item = re.match(r"(?:\d+\.|-) (.*)", ln)
        if lista and not item:
            out.append("</ul>"); lista = False
        if m:
            out.append(f"<h{len(m[1])}>{inline(m[2])}</h{len(m[1])}>")
        elif item:
            if not lista: out.append("<ul>"); lista = True
            out.append(f"<li>{inline(item[1])}</li>")
        elif ln.strip():
            out.append(f"<p>{inline(ln)}</p>")
    if lista: out.append("</ul>")
    return "\n".join(out)

def pagina(titulo, corpo):
    return f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{titulo}</title><style>{CSS}</style></head><body>{NAV}{corpo}<hr><p><small>© André Eduardo Borges — Foz do Iguaçu/PR — techterra@hotmail.com</small></p></body></html>'

def sem_cpf(t):
    return re.sub(r", CPF [\d.\-]+", "", t)

for md_nome, saida, titulo in (("EULA.md", "eula.html", "TechCofre — Licença de uso"),
                               ("POLITICA_PRIVACIDADE.md", "privacidade.html", "TechCofre — Política de privacidade")):
    (AQUI / saida).write_text(pagina(titulo, md(sem_cpf((DOCS / md_nome).read_text(encoding="utf-8")))), encoding="utf-8")

INDEX = """# TechCofre
Cofre local de senhas e textos sigilosos, no formato KDBX 4 (Argon2id, ChaCha20), aberto por senha mestra. Tudo fica no seu computador: sem conta, sem nuvem, sem anúncios. Em português, inglês e espanhol.
## Planos
- **Teste grátis:** 15 dias com todos os recursos, sem cadastro.
- **Assinatura anual:** uso completo por 366 dias.
- **Licença perpétua:** não vence; inclui as versões lançadas em até 1 ano da compra.
- **Renovar atualizações:** mais 1 ano de versões novas para quem tem a perpétua.
Sem licença o cofre continua abrindo e exportando (somente leitura): seus dados nunca ficam presos.
## Comprar
Os links de pagamento ficam no próprio programa (botão Licença). Dúvidas: techterra@hotmail.com
## Transparência
O TechCofre ainda não passou por auditoria externa de segurança; houve revisão interna. Veja a [licença de uso](eula.html) e a [política de privacidade](privacidade.html).
"""
(AQUI / "index.html").write_text(pagina("TechCofre", md(INDEX).replace("[licença de uso](eula.html)", '<a href="eula.html">licença de uso</a>').replace("[política de privacidade](privacidade.html)", '<a href="privacidade.html">política de privacidade</a>')), encoding="utf-8")

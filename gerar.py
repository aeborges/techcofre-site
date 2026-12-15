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


# ------------------------------------------------------------------ landing page
import shutil, json
PRINTS = AQUI.parent / "TechCofre" / "demo" / "prints" / "pt"
(AQUI / "img").mkdir(exist_ok=True)
shutil.copyfile(AQUI.parent / "TechCofre" / "assets" / "icone_techcofre.png", AQUI / "img" / "icone.png")
(AQUI / "video").mkdir(exist_ok=True)
shutil.copyfile(AQUI.parent / "TechCofre" / "demo" / "video" / "techcofre-vertical.mp4", AQUI / "video" / "techcofre-vertical.mp4")
shutil.copyfile(AQUI.parent / "TechCofre" / "demo" / "video" / "cena-monitor_entrada.png", AQUI / "video" / "capa.png")
for n in ("1_entrada", "2_senhas", "3_textos", "4_ajuda", "6_licenca_insercao", "7_edicao_senha"):
    shutil.copyfile(PRINTS / f"{n}.png", AQUI / "img" / f"{n}.png")

LINK_DOWNLOAD = "https://github.com/aeborges/Downloads/releases/download/techcofre-latest/TechCofre-Setup.exe"   # vazio: o botão pede o instalador por e-mail
LINK_MERCADOLIVRE = ""   # anúncio da licença perpétua no Mercado Livre (vazio: o botão some)
LINKS = {"anual": "https://mpago.la/1LfPua2", "perpetua": "https://mpago.la/1okFbkQ", "renovacao": "https://mpago.la/2PreGDE"}
EMAIL = "techterra@hotmail.com"
SUPORTE_PARTES = ["5545", "9911", "6115", "9"]   # mesmo número do suporte do LotoCaos; em pedaços para não aparecer na página
baixar = LINK_DOWNLOAD or f"mailto:{EMAIL}?subject=TechCofre%20-%20quero%20o%20instalador%20de%20teste"
CSS_LP = """
:root{--bg:#06141f;--pn:#0d2535;--bd:#1d4561;--tx:#e8f1f8;--mu:#9db6c9;--ac:#ffd666;--ac2:#4fd1c5}
*{box-sizing:border-box}body{margin:0;font:17px/1.6 system-ui,Segoe UI,sans-serif;background:var(--bg);color:var(--tx)}
a{color:var(--ac2)}.w{max-width:1080px;margin:0 auto;padding:0 20px}
header{position:sticky;top:0;background:rgba(6,20,31,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--bd);z-index:5}
header .w{display:flex;align-items:center;justify-content:space-between;height:60px}
header b{font-size:22px;letter-spacing:.2px}.logo{color:#eaf2fa}.logo span{color:#00c8be}header nav a{margin-left:18px;text-decoration:none;color:var(--mu);font-size:15px}
.bt{display:inline-block;background:var(--ac);color:#241a00;font-weight:700;padding:13px 24px;border-radius:12px;text-decoration:none}
.bt.s{background:transparent;color:var(--tx);border:1px solid var(--bd)}
.hero{display:grid;grid-template-columns:1.05fr 1fr;gap:36px;align-items:center;padding:60px 20px 40px}
h1{font-size:46px;line-height:1.1;margin:0 0 16px}h1 em{color:var(--ac);font-style:normal}
.lead{color:var(--mu);font-size:19px}.ticks{color:var(--mu);font-size:15px;margin-top:14px}
.hero img,.shot img{width:100%;height:auto;border-radius:14px;border:1px solid var(--bd);box-shadow:0 24px 60px rgba(0,0,0,.5)}
section{padding:48px 0}h2{font-size:32px;margin:0 0 8px}.sub{color:var(--mu);margin:0 0 28px}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.card{background:var(--pn);border:1px solid var(--bd);border-radius:16px;padding:20px}.card h3{margin:0 0 6px;font-size:19px}
.card p{margin:0;color:var(--mu);font-size:15.5px}
.shots{display:grid;grid-template-columns:1fr 1fr;gap:20px}.shot{margin:0}.shot.ult{grid-column:1/-1;justify-self:center;width:calc(50% - 10px)}.shot img{aspect-ratio:16/9;object-fit:cover;object-position:top left}.shot figcaption{color:var(--mu);font-size:14px;margin-top:8px}
.planos{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.plano{background:var(--pn);border:1px solid var(--bd);border-radius:18px;padding:24px;display:flex;flex-direction:column}
.plano.dest{border-color:var(--ac);box-shadow:0 0 0 1px var(--ac)}
.plano .p{font-size:36px;font-weight:800;margin:6px 0}.plano .p small{font-size:16px;font-weight:600;color:var(--mu)}.plano .mes{color:var(--ac2);font-size:15px;margin:-4px 0 6px}.plano ul{color:var(--mu);padding-left:18px;font-size:15.5px;flex:1}
.plano .bt{text-align:center;margin-top:14px}
.frase{max-width:800px;margin:8px auto 24px;padding:26px 30px;background:var(--pn);border:1px solid var(--bd);border-left:4px solid var(--ac);border-radius:16px;text-align:left}.frase p{margin:0;font-size:23px;line-height:1.35;font-weight:700}.frase .sec{color:var(--mu);font-weight:500;font-size:20px;margin-top:4px}.frase .q{color:var(--ac);font-size:22px;font-weight:800;margin-top:16px}
details{background:var(--pn);border:1px solid var(--bd);border-radius:12px;padding:14px 18px;margin-bottom:10px}
summary{cursor:pointer;font-weight:600}details p{color:var(--mu);margin:10px 0 0}
.aviso{background:#2a2410;border:1px solid #6b5a1a;border-radius:14px;padding:16px 20px;color:#f1e3b0;font-size:15.5px}
footer{border-top:1px solid var(--bd);padding:28px 0;color:var(--mu);font-size:14.5px}footer a{margin-right:16px}
.vid{display:grid;grid-template-columns:auto 1fr;gap:36px;align-items:center}.vid video{width:300px;max-width:100%;border-radius:18px;border:1px solid var(--bd);box-shadow:0 24px 60px rgba(0,0,0,.5);background:#000}
.sup{display:grid;gap:12px;max-width:760px}.sup .l{display:grid;grid-template-columns:1fr 1fr;gap:16px}.sup label{display:block;margin-bottom:5px;font-weight:600;font-size:15px}
.sup input,.sup select,.sup textarea{width:100%;font:inherit;padding:10px 12px;border-radius:10px;border:1px solid var(--bd);background:var(--pn);color:var(--tx)}
.sup button.bt{border:0;cursor:pointer;font:inherit;font-weight:700;justify-self:start}.nota{color:var(--mu);font-size:14px;margin:0}
@media(max-width:860px){.vid,.sup .l{grid-template-columns:1fr}}
@media(max-width:860px){.hero,.shots,.grid,.planos{grid-template-columns:1fr}.shot.ult{width:100%}h1{font-size:36px}header nav{display:none}}
"""
ml = f'<a class="bt s" href="{LINK_MERCADOLIVRE}">Comprar no Mercado Livre</a>' if LINK_MERCADOLIVRE else ""
LP = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>TechCofre — cofre de senhas e textos sigilosos para Windows</title>
<meta name="description" content="Guarde senhas e textos sigilosos em um cofre cifrado que fica só no seu computador. Sem conta, sem nuvem, sem anúncios. Teste grátis por 15 dias.">
<link rel="icon" type="image/png" href="img/icone.png"><style>{CSS_LP}</style></head><body>
<header><div class="w"><b class="logo">Tech<span>Cofre</span></b><nav><a href="#recursos">Recursos</a><a href="#telas">Telas</a><a href="#suporte">Suporte</a><a href="#planos">Planos</a><a href="#duvidas">Dúvidas</a><a class="bt" style="color:#241a00;padding:8px 16px" href="{baixar}">Testar grátis</a></nav></div></header>
<main>
<div class="w hero"><div>
<h1>Suas senhas e textos sigilosos, <em>só no seu computador</em>.</h1>
<p class="lead">Um cofre cifrado em um único arquivo seu. Sem conta, sem nuvem, sem anúncios, sem enviar nada para ninguém.</p>
<p><a class="bt" href="{baixar}">Testar 15 dias grátis</a> &nbsp; <a class="bt s" href="#planos">Ver planos</a></p>
<p class="ticks">✓ Windows 10 e 11 &nbsp; ✓ Português, English, Español &nbsp; ✓ Sem cartão para testar</p></div>
<img src="img/1_entrada.png" alt="Tela inicial do TechCofre, com a logo" width="1368" height="770"></div>

<div class="w"><div class="frase"><p>Daqui para frente você vai se lembrar somente de uma senha</p><p class="sec">A do seu cofre. O resto ele guarda por você.</p><p class="q">Quanto vale a segurança dos seus segredos e senhas?</p></div></div>

<section id="recursos"><div class="w"><h2>Feito para quem desconfia da nuvem</h2><p class="sub">Segurança que você consegue entender, em um programa simples.</p>
<div class="grid">
<div class="card"><h3>Cifra moderna</h3><p>Formato aberto KDBX 4 com ChaCha20 e Argon2id. A senha mestra só você sabe, e nós não conseguimos abrir o seu cofre.</p></div>
<div class="card"><h3>100% local</h3><p>Nada de conta, sincronização ou telemetria. Pela internet vão apenas o número de série, um identificador do computador e a versão, na ativação.</p></div>
<div class="card"><h3>Janela protegida</h3><p>A janela não aparece em capturas de tela nem em gravações (Windows 10 versão 2004 ou superior).</p></div>
<div class="card"><h3>Senhas e textos</h3><p>Guarde logins, chaves, anotações e documentos de texto sigilosos, organizados por grupo, com busca.</p></div>
<div class="card"><h3>Cópia protegida</h3><p>Copie usuário e senha com limpeza automática da área de transferência e bloqueio por inatividade.</p></div>
<div class="card"><h3>Nunca fica preso</h3><p>Sem licença o cofre continua abrindo, mostrando e exportando os seus dados (somente leitura). Você não perde o que guardou.</p></div>
</div></div></section>

<section id="telas"><div class="w"><h2>Como é por dentro</h2><p class="sub">Telas reais do programa, com dados fictícios.</p>
<div class="shots">
<figure class="shot"><img src="img/2_senhas.png" alt="Senhas" loading="lazy"><figcaption>Senhas com busca, grupos e cópia protegida.</figcaption></figure>
<figure class="shot"><img src="img/3_textos.png" alt="Textos" loading="lazy"><figcaption>Textos sigilosos no mesmo cofre.</figcaption></figure>
<figure class="shot"><img src="img/7_edicao_senha.png" alt="Edição de senha" loading="lazy"><figcaption>Edição de uma senha, com gerador de senhas fortes.</figcaption></figure>
<figure class="shot"><img src="img/6_licenca_insercao.png" alt="Inserção da licença" loading="lazy"><figcaption>Licença: digite a série recebida na compra.</figcaption></figure>
<figure class="shot ult"><img src="img/4_ajuda.png" alt="Ajuda" loading="lazy"><figcaption>Ajuda embutida no programa.</figcaption></figure>
</div></div></section>

<section id="video"><div class="w"><div class="vid"><video controls preload="metadata" playsinline poster="video/capa.png" src="video/techcofre-vertical.mp4"></video>
<div><h2>Veja em menos de 30 segundos</h2><p class="sub">O TechCofre na prática: abrir o cofre com uma só senha, consultar, copiar e guardar textos sigilosos.</p><p><a class="bt" href="{baixar}">Testar 15 dias grátis</a></p></div></div></div></section>

<section id="planos"><div class="w"><h2>Planos</h2><p class="sub">Teste grátis por 15 dias com tudo liberado. Pagamento pelo Mercado Pago.</p>
<div class="planos">
<div class="plano"><h3>Anual</h3><div class="p">R$ 14,38<small> /mês</small></div><div class="mes">R$ 172,50 pagos anualmente</div><ul><li>Uso completo por 366 dias</li><li>Todas as atualizações do período</li><li>Renovação anual</li></ul><a class="bt s" href="{LINKS['anual']}">Assinar</a></div>
<div class="plano dest"><h3>Perpétua</h3><div class="p">R$ 431,25</div><ul><li>Pague uma vez, use a vida toda</li><li>Todas as atualizações durante 1 ano</li><li>As atualizações realizadas no período funcionam para sempre</li></ul><a class="bt" href="{LINKS['perpetua']}">Comprar</a>{ml}</div>
<div class="plano"><h3>Renovar licença</h3><div class="p">R$ 287,50</div><ul><li>Para quem tem a licença perpétua</li><li>Última versão</li><li>Mais 1 ano de atualizações</li></ul><a class="bt s" href="{LINKS['renovacao']}">Renovar</a></div>
</div>
<p class="sub" style="margin-top:18px">Depois do pagamento você recebe a série de ativação. Uma licença por computador.</p></div></section>

<section><div class="w"><div class="aviso"><b>Transparência.</b> O TechCofre roda só em Windows 10/11 (não há versão para celular, Mac ou Linux, nem extensão de navegador por enquanto) e não preenche senhas em sites: você copia e cola. Passou por revisão interna de segurança, mas ainda <b>não por auditoria externa independente</b>. Não existe recuperação da senha mestra: guarde-a em local seguro.</div></div></section>

<section id="suporte"><div class="w"><h2>Fale com o suporte</h2><p class="sub">Dúvida, problema com a licença ou sugestão? Escreva aqui e a mensagem segue pelo WhatsApp.</p>
<form class="sup" id="fs" autocomplete="off"><div class="l"><div><label for="sn">Seu nome</label><input id="sn" maxlength="80" placeholder="Como devemos chamar você"></div>
<div><label for="sa">Assunto</label><select id="sa"><option>Dúvida sobre o uso</option><option>Licença ou pagamento</option><option>Problema no programa</option><option>Sugestão</option></select></div></div>
<div><label for="sm">Mensagem</label><textarea id="sm" rows="5" maxlength="700" placeholder="Conte o que aconteceu. Se for sobre licença, informe o e-mail da compra."></textarea></div>
<div><button class="bt" type="submit">Enviar pelo WhatsApp</button></div>
<p class="nota">Ao enviar, o WhatsApp abre com a mensagem pronta; é só confirmar. Não escreva senhas nem dados de cartão.</p></form>
<p class="sub" style="margin-top:18px">Ou escreva para <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div></section>

<section id="duvidas"><div class="w"><h2>Dúvidas</h2><p class="sub"></p>
<details><summary>Preciso de internet?</summary><p>Só para ativar a licença (ou use um código, sem internet) e, na assinatura anual, para renovar. O cofre funciona offline.</p></details>
<details><summary>E se eu esquecer a senha mestra?</summary><p>Ninguém consegue abrir o cofre, nem nós. Guarde a senha mestra em local seguro (por exemplo, em papel, em um lugar físico protegido).</p></details>
<details><summary>Que arquivos posso guardar no cofre?</summary><p>Senhas (usuário, senha, endereço, notas) e <b>textos</b>, que você lê e edita dentro do programa. Também dá para importar outros arquivos, como fotos e PDF, de até 5 MB cada: eles ficam guardados e cifrados, mas só abrem fora do programa. Para vê-los, use Exportar, que cria uma cópia sem proteção; apague-a depois. Vídeos grandes não cabem.</p></details>
<details><summary>Posso copiar o arquivo do cofre?</summary><p>Pode. O arquivo do cofre já é cifrado, e qualquer cópia dele também: só abre com a sua senha mestra. Copiar protege contra perda do disco ou exclusão, sem deixar nada à vista. O que não tem proteção é o arquivo gerado por <i>Exportar</i>.</p></details>
<details><summary>Posso usar em mais de um computador?</summary><p>Cada licença vale para um computador. Para trocar de computador, fale conosco pelo e-mail abaixo.</p></details>
<details><summary>O que acontece se a licença vencer?</summary><p>O programa passa ao modo somente leitura: abrir, ver, copiar e exportar continuam funcionando. Só criar, alterar e excluir ficam desligados até renovar.</p></details>
<details><summary>Meus dados vão para algum servidor?</summary><p>Não. O arquivo do cofre e a sua senha ficam no seu computador. Veja a <a href="privacidade.html">política de privacidade</a>.</p></details>
</div></section>
</main>
<footer><div class="w"><a href="eula.html">Licença de uso</a><a href="privacidade.html">Privacidade</a><a href="mailto:{EMAIL}">{EMAIL}</a><br>© André Eduardo Borges — Foz do Iguaçu/PR</div></footer>
<script>
const SP={json.dumps(SUPORTE_PARTES)};
document.getElementById("fs").addEventListener("submit",e=>{{e.preventDefault();
const n=document.getElementById("sn").value.trim(),a=document.getElementById("sa").value,m=document.getElementById("sm").value.trim();
if(!m){{document.getElementById("sm").focus();return}}
const t="TechCofre — "+a+(n?"
Nome: "+n:"")+"

"+m;
window.open("https://wa.me/"+SP.join("")+"?text="+encodeURIComponent(t),"_blank","noopener")}});
</script>
</body></html>"""
(AQUI / "index.html").write_text(LP, encoding="utf-8")

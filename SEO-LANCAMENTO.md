# SEO — preparação para lançamento

Esta branch é uma proposta de SEO para o domínio principal. Ela **não** altera o site antigo, não remove o `noindex,nofollow` da prévia e não publica o domínio.

## Arquivos
- `sitemap.xml`: URL canônica da página inicial e 122 imagens locais, descritas no HTML e encontradas no repositório.
- `scripts/gerar-sitemap.py`: regenera o XML com Python 3.9+ após atualizar as fotos. Execute `python3 scripts/gerar-sitemap.py` na raiz do site e revise o diff antes de publicar.

O gerador omite imagens inline, URLs externas, imagens sem descrição ou sem arquivo presente e imagens com descrições indicativas de alunos, crianças ou famílias. A triagem por texto não substitui a revisão visual e a confirmação da autorização de publicação; 50 imagens ficaram reservadas nessa versão. O sitemap não controla a privacidade dos arquivos: remova do site público qualquer imagem sem autorização. Confirme a seleção definitiva antes da publicação.

## Checklist de lançamento
1. Fazer backup do site que já está em beaterista.com.br e confirmar o ambiente de hospedagem.
2. Finalizar o acervo, revisar as imagens (inclusive autorização, contexto e créditos), ajustar alt text e atualizar o sitemap.
3. Verificar as URLs canônicas e assets no novo domínio; remover o noindex/nofollow apenas após a autorização de lançamento.
4. Publicar a página e sitemap. Confirmar que `https://beaterista.com.br/sitemap.xml` responde com XML válido e que as URLs listadas abrem.
5. Enviar o sitemap no Google Search Console e inspecionar a página inicial para solicitar a indexação.
6. Acompanhar erros de rastreamento, impressões e cliques.

O sitemap auxilia descoberta; não garante indexação nem posicionamento.

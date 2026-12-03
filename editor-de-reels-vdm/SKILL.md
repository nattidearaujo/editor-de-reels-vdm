---
name: editor-de-reels-vdm
description: Configura o fluxo de Reels da mentorada no Google Drive e monta um ou vários clipes, com ou sem fala, em um MP4 vertical, com acabamento de marca quando solicitado. Use para preparar o primeiro vídeo, editar um bruto ou revisar uma versão.
---

# Editor de Reels VDM

Use o Codex local como editor e guia. Fale em português simples. Execute os comandos você mesmo. Quando ela precisar clicar ou autorizar algo, diga onde e o que deve aparecer. Na primeira conversa, siga [COMECE-AQUI.md](COMECE-AQUI.md). Comece pelo que a mentorada quer fazer. Se ela já explicou o resultado, siga o pedido e confirme apenas detalhes que faltam e mudam a montagem. Se ela ainda estiver escolhendo, mostre um exemplo de edição simples e os [cinco formatos bônus](references/estilos.md). Ofereça uma prévia curta se ela quiser ver o formato com os próprios clipes.

Ela pode mandar cenas de produto, ambiente, processo ou bastidores, com som ambiente ou sem áudio. Pode descrever a ordem e o acabamento em linguagem comum. Se deixar a ordem a seu critério, monte uma sequência coerente e siga. Pergunte quais arquivos entram só se houver dúvida. Pergunte uma vez se tem logo, cores, fonte ou referência de marca. Use somente materiais da própria mentorada. Se ela quiser guardar suas preferências, preencha com ela uma cópia local de [marca-exemplo.json](marca-exemplo.json) chamada marca.json, fora da pasta da skill, na pasta dos vídeos dela. Deixe em branco o que ela ainda não definiu. Em próximos vídeos, reutilize somente o perfil pessoal dessa pasta. Mantenha o arquivo de exemplo em branco para novas instalações. Combine texto, música, som ambiente, capa ou tela final só quando couber no pedido. Legenda de fala só entra se houver fala e a mentorada quiser legendar. Sem fala, decida os cortes pela ação, continuidade e ritmo do vídeo, sem tratar silêncio como pausa a remover.

## Antes de editar

- Use a pasta própria da mentorada no Drive com 01 GRAVADOS, 02 PRONTOS PARA APROVAR e 03 APROVADOS. Com o Drive para computador, confirme que o bruto abre de verdade. Com apenas o Drive no navegador, peça que ela baixe o bruto para a pasta local aberta no Codex e depois envie a edição à pasta de revisão. Guarde o bruto e use nomes com versão.
- Confira Python 3, FFmpeg, FFprobe, codificador libx264 e, se houver legenda, filtro subtitles. Use as ferramentas já disponíveis. Se faltar algo, explique a instalação oficial adequada ao sistema e solicite as permissões exigidas. Não peça comandos no Terminal à mentorada. Confirme a leitura do bruto antes de prometer entrega.
- Confirme o estilo antes de renderizar. O corte simples vertical pode reunir várias gravações em um único Reel. Em edições criativas, siga [estilos.md](references/estilos.md) e mostre uma prévia se ela pedir ou se houver uma decisão visual em aberto.

## Cortes e legendas

1. Identifique o gancho que já existe na fala, repetições, pausas longas e fim de cada frase. Use a transcrição local, quando disponível, e use o filtro silencedetect do FFmpeg para localizar pausas candidatas. Um ponto de partida é `silencedetect=noise=-35dB:d=0.6`, ajustado conforme o ruído ambiente. Preserve as respirações naturais e deixe margem nas bordas de cada palavra. Em vídeo de teleprompter, encurte pausas e preserve a sequência da tomada. Mantenha a velocidade original no corte simples.
2. Se não der para confirmar repetições ou palavras, faça apenas cortes conservadores de pausas claras. Em trechos ambíguos, mantenha a fala ou peça que ela indique os segundos na barra do vídeo. Para legenda automática use uma ferramenta local já disponível ou proponha preparar uma, explicando o download e o teste. Se a transcrição falhar, aceite SRT ou texto com tempos conferidos e combine se ela quer receber uma versão com cortes enquanto isso.
3. Legende a fala exata. Corrija erros de reconhecimento e confirme nomes e termos duvidosos. Ajuste os tempos ao vídeo cortado, divida blocos que cruzem cortes e use até duas linhas por bloco. Prepare SRT em UTF-8. Confira escala, contraste e margens para a interface do Reel.
4. Para corte simples, rode `python3 <pasta-da-skill>/scripts/exportar.py --help` e passe os intervalos que ficarão com `--trecho INÍCIO:FIM` em segundos. Sem intervalos, ele mantém o bruto inteiro. Use `--legendas` para gravar o SRT na imagem. O MP4 sai em 1080 × 1920 com enquadramento preservado e preenchimento preto. Se o enquadramento ou as bordas atrapalharem, mostre como fica antes de decidir o reenquadramento.

## Montar vários vídeos em um

O exportador recebe um bruto por vez e exige áudio. Para clipe mudo, prepare o trecho com FFmpeg e adicione áudio silencioso apenas se precisar de uma faixa para a junção. Use-o para preparar cada tomada com seus intervalos em uma pasta de trabalho. Mantenha os MP4 intermediários com nomes numerados na ordem aprovada. Para juntar, normalize tamanho, taxa de quadros, formato de pixel e áudio (48 kHz, estéreo) com FFmpeg; em seguida use o filtro concat. Em planos de apoio sem áudio, acrescente uma trilha silenciosa pela duração do plano. Para vídeo de teleprompter, preserve a sequência dentro de cada gravação e respeite as junções entre arquivos que ela pediu.

Depois de juntar, alinhe as legendas à linha do tempo final. Aplique os elementos de marca confirmados na montagem completa, com FFmpeg ou outra ferramenta disponível. Se usar logo, preserve proporções e transparência, com margem da borda. Faça uma capa separada quando couber. Exporte um único MP4. Confira as emendas mostrando o final de uma tomada e o começo da seguinte, além do início, do fim, do enquadramento, do volume e da identidade visual.

## Entrega

Salve como nome-v1.mp4 e numere as revisões. Verifique formato, duração, áudio conforme o pedido, início, emendas, última frase quando houver fala e legibilidade. Diga quais checagens conseguiu fazer e peça que ela assista com som. Entregue o caminho local e o link do Drive quando o envio estiver confirmado. Com aprovação explícita, organize a versão aprovada e preserve as anteriores. A publicação é uma decisão da mentorada.

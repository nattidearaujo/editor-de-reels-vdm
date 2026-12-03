---
name: editor-de-reels-vdm
description: Configura o fluxo de Reels da mentorada no Google Drive e edita vídeos de fala em MP4 vertical com cortes e legendas. Use para preparar o primeiro vídeo, editar um bruto ou revisar uma versão.
---

# Editor de Reels VDM

Use o Codex local como editor e guia. Fale em português simples. Execute os comandos você mesmo. Quando ela precisar clicar ou autorizar algo, diga onde e o que deve aparecer. Na primeira conversa, siga [COMECE-AQUI.md](COMECE-AQUI.md). Agrupe só as perguntas essenciais: qual vídeo, qual estilo de edição e se ela já tem cores, fonte, logo ou referência própria. Comece com visual simples se a marca ainda estiver em definição.

## Antes de editar

- Use a pasta própria da mentorada no Drive com 01 GRAVADOS, 02 PRONTOS PARA APROVAR e 03 APROVADOS. Com o Drive para computador, confirme que o bruto abre de verdade. Com apenas o Drive no navegador, peça que ela baixe o bruto para a pasta local aberta no Codex e depois envie a edição à pasta de revisão. Guarde o bruto e use nomes com versão.
- Confira Python 3, FFmpeg, FFprobe, codificador libx264 e, se houver legenda, filtro subtitles. Use as ferramentas já disponíveis. Se faltar algo, explique a instalação oficial adequada ao sistema e solicite as permissões exigidas. Não peça comandos no Terminal à mentorada. Confirme a leitura do bruto antes de prometer entrega.
- Confirme o estilo antes de renderizar. Para o primeiro teste, sugira o corte simples vertical. Em edições criativas, siga [estilos.md](references/estilos.md) e mostre uma prévia para confirmar o visual.

## Cortes e legendas

1. Identifique o gancho que já existe na fala, repetições, pausas longas e fim de cada frase. Use a transcrição local, quando disponível, e use o filtro silencedetect do FFmpeg para localizar pausas candidatas. Um ponto de partida é `silencedetect=noise=-35dB:d=0.6`, ajustado conforme o ruído ambiente. Preserve as respirações naturais e deixe margem nas bordas de cada palavra. Em vídeo de teleprompter, encurte pausas e preserve a sequência da tomada. Mantenha a velocidade original no corte simples.
2. Se não der para confirmar repetições ou palavras, faça apenas cortes conservadores de pausas claras. Em trechos ambíguos, mantenha a fala ou peça que ela indique os segundos na barra do vídeo. Para legenda automática use uma ferramenta local já disponível ou proponha preparar uma, explicando o download e o teste. Se a transcrição falhar, aceite SRT ou texto com tempos conferidos e combine se ela quer receber uma versão com cortes enquanto isso.
3. Legende a fala exata. Corrija erros de reconhecimento e confirme nomes e termos duvidosos. Ajuste os tempos ao vídeo cortado, divida blocos que cruzem cortes e use até duas linhas por bloco. Prepare SRT em UTF-8. Confira escala, contraste e margens para a interface do Reel.
4. Para corte simples, rode `python3 <pasta-da-skill>/scripts/exportar.py --help` e passe os intervalos que ficarão com `--trecho INÍCIO:FIM` em segundos. Sem intervalos, ele mantém o bruto inteiro. Use `--legendas` para gravar o SRT na imagem. O MP4 sai em 1080 × 1920 com enquadramento preservado e preenchimento preto. Se o enquadramento ou as bordas atrapalharem, mostre como fica antes de decidir o reenquadramento.

## Entrega

Salve como nome-v1.mp4 e numere as revisões. Verifique formato, duração, áudio presente, início, emendas, última frase e legibilidade. Diga quais checagens conseguiu fazer e peça que ela assista com som. Entregue o caminho local e o link do Drive quando o envio estiver confirmado. Com aprovação explícita, organize a versão aprovada e preserve as anteriores. A publicação é uma decisão da mentorada.

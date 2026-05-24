# Research: sources/desktop/kwin/po/pt_BR/docs/kcontrol/kwinscreenedges/index.docbook

Source group: `group-011122-c2233a2cbef3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/po/pt_BR/docs/kcontrol/kwinscreenedges/index.docbook`

**Purpose**
- Documento DocBook em pt_BR que descreve a tela de configuração de **Bordas da Tela** do KWin (hot corners/screen edges) no KDE System Settings.
- Explica como associar ações/efeitos às bordas/cantos e como ajustar comportamento de ativação.

**Important symbols / configuration**
- Metadados estruturais:
  - `<article id="kwinscreenedges" lang="&language;">`
  - DTD: `kdedbx45.dtd` (DocBook KDE variant)
  - Entidades: `% Brazilian-Portuguese "INCLUDE"`, `% addindex "IGNORE"`
  - `<date>30-01-2023</date>`, `<releaseinfo>Plasma 5.27</releaseinfo>`
- Opções de UI/documentadas via `<guilabel>`:
  - Associações de efeitos por borda/canto
  - Maximizar ao arrastar para topo
  - Lado a lado em bordas esquerda/direita + percentual de ativação
  - Permanecer ativo em tela cheia
  - Alternar área de trabalho na borda
  - Atrasos de ativação
- Referência cruzada:
  - `<ulink url="help:/kcontrol/kwineffects/index.html">` para módulo de efeitos.

**Dependencies**
- Infra de documentação KDE/DocBook (DTD e entidades de linguagem).
- Módulos de configuração citados: `kwineffects` e comportamento de janela (movimento/snap zones).
- Vocabulário de labels depende do que o módulo real expõe na UI.

**Integration role**
- Atua como página de ajuda local para o módulo de KWin Screen Edges na árvore de ajuda/configuração do KDE.
- Conecta conceitos entre efeitos de desktop, gestão de janelas e troca de área de trabalho por borda.

**Risks**
- **Drift de versão**: conteúdo fixado em Plasma 5.27 pode divergir da UI/labels no Plasma 6+.
- **Ambiguidade textual**: há dois parágrafos seguidos com “Atraso da ativação”; o segundo descreve comportamento de *cooldown* (pós-acionamento), sugerindo possível rótulo incorreto ou tradução conflituosa.
- Dependência de labels exatos da UI: mudanças de nomenclatura quebram consistência da documentação.

**Study notes**
- Comparar com o arquivo-fonte em inglês para validar a distinção entre atraso inicial vs atraso de repetição.
- Verificar em runtime (System Settings atual) se todos os labels citados ainda existem com o mesmo texto.
- Se for migração para Plasma 6, priorizar revisão de `releaseinfo`, labels e link `help:/kcontrol/kwineffects/index.html`.


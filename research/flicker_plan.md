---
title: Flicker — Plano do Projeto
tags:
  - flicker
  - plan
  - architecture
  - neuroscience
created: 2026-04-01
status: active
refs: "[[neuroscience_references]]"
---

# Flicker — Plano do Projeto

Sistema de rating de conteúdo visual (imagens/vídeos) baseado em ativação cerebral predita pelo modelo TRIBE v2 da Meta.

---

## 1. Visão e Premissa Científica

### O que o Flicker faz

Dado um vídeo ou imagem, o Flicker retorna uma nota multidimensional de **quão recompensador aquele conteúdo tende a ser para o cérebro humano** — baseado não em opinião, algoritmo de engajamento, ou métricas de plataforma, mas em predições de ativação fMRI derivadas do TRIBE v2.

### Por que isso é válido

A premissa não é especulação. Tong et al. (2020, PNAS — **REF-30**) demonstrou que a ativação do núcleo accumbens no onset de vídeos do YouTube predisse 28% da variância em visualizações reais agregadas em escala populacional. O sinal neural no onset do vídeo é preditivo de engajamento real no mundo — e Schott et al. (2008 — **REF-05**) validou que esse sinal BOLD correlaciona com liberação real de dopamina (r = 0.748).

A cadeia causal completa está estabelecida na literatura:

```
conteúdo visual
    → ativa circuito mesolímbico (VTA → NAcc)       [REF-08, REF-29]
    → libera dopamina                                [REF-05, REF-07]
    → sinal dopaminérgico = incentive salience       [REF-19, BOOK-03]
    → prediz comportamento de engajamento            [REF-30]
    → prediz uso compulsivo ao longo do tempo        [REF-34, REF-37]
```

---

## 2. Síntese da Literatura — O que cada fonte contribui

### 2.1 Contribuições dos Livros

---

**BOOK-01 — Lembke, *Dopamine Nation* (2021)**

Lembke documenta clinicamente o que acontece quando o sistema de dopamina é cronicamente superestimulado por conteúdo digital. O mecanismo é o **modelo de processo oponente de Solomon & Corbit**: cada pico de dopamina é seguido por um vale compensatório. Com exposição repetida, o vale fica mais profundo e o pico mais raso — criando tolerância e um estado basal de déficit dopaminérgico. O usuário não está mais buscando prazer; está buscando alívio do déficit.

*Contribuição para o Flicker:* justifica por que conteúdo altamente ativador não é equivalente a conteúdo satisfatório. Um score alto de WANTING sem LIKING correspondente sinaliza exatamente esse padrão de déficit — o que Lembke descreve como o estado clínico do vício digital. O `addictive_gap` (WANTING − LIKING) tem fundamentação clínica direta neste livro.

---

**BOOK-02 — Sapolsky, *Behave* (2017)**

O Capítulo 2 de Sapolsky fornece o insight mais operacionalmente importante para o Flicker: **dopamina não sinaliza prazer — sinaliza antecipação e incerteza**. Neurônios dopaminérgicos disparam maximamente quando a probabilidade de recompensa é ~50% — nem garantida nem impossível. A 100% de certeza, o disparo cessa.

Isso tem uma implicação direta para o design de conteúdo: o conteúdo mais dopaminérgico não é o mais gratificante, mas o mais imprevisível. Um vídeo cujo desfecho é ambíguo, um thumbnail que não revela o conteúdo, uma narrativa com tensão irresolvida — todos operam exatamente na janela de 50% de probabilidade. Os algoritmos de TikTok e Instagram são basicamente máquinas de maximizar esse estado de incerteza.

*Contribuição para o Flicker:* o score de WANTING não deve apenas medir ativação do NAcc em resposta a recompensa — deve ser sensível à *variabilidade* e *imprevisibilidade* do estímulo. Frames de onset (antes da resolução) devem ter peso maior que frames de conclusão.

---

**BOOK-03 — Berridge & Kringelbach, *Pleasures of the Brain* (2010)**
**BOOK-04 — Kringelbach, *The Pleasure Center* (2008)**

Estes dois volumes são a fonte primária da distinção teórica mais importante para o projeto. Berridge e Kringelbach demonstraram que "querer" (*wanting*) e "gostar" (*liking*) são mediados por sistemas neurais diferentes e dissociáveis:

- **Wanting** = incentive salience = dopamina = VTA → NAcc → estriado ventral. Motiva busca e aproximação. Pode existir sem liking — é o estado do viciado que compulsivamente busca mas não sente prazer genuíno.
- **Liking** = impacto hedônico = opioides (μ-opioides e endocanabinoides) = NAcc shell (hotspot de ~1mm³ no rostrodorsal medial), pallidum ventral posterior, OFC medial. É a experiência subjetiva de prazer. Só pode ser amplificado por opioides — não por dopamina.

A implicação clínica (e do Flicker): **dopamina não produz prazer. Dopamina produz querer**. Um conteúdo pode gerar wanting intenso (alta ativação dopaminérgica) enquanto produz liking mínimo — essa é a assinatura neural do vício, do doomscrolling, e do conteúdo "viciante mas insatisfatório".

*Contribuição para o Flicker:* a separação WANTING/LIKING é a distinção central do modelo de scoring. Não existe um score único e correto — existem dois sistemas que precisam ser medidos separadamente, e a diferença entre eles (`addictive_gap`) é a métrica mais clinicamente relevante.

---

**BOOK-05 — Brewer, *The Craving Mind* (2017)**

Brewer mapeia o loop de hábito/craving (trigger → comportamento → recompensa) ao circuito Default Mode Network (DMN). O DMN — que inclui mPFC, PCC e precuneus — é hiperativo durante "mind-wandering", auto-referência e craving. Brewer demonstrou que meditadores experientes com menos atividade no DMN reportam menos craving.

A conexão com redes sociais é direta: Su et al. (2021 — **REF-29**) encontrou que conteúdo TikTok personalizado ativa especificamente o DMN junto com o VTA — o mesmo padrão que Brewer associa a craving e comportamento habitual compulsivo.

*Contribuição para o Flicker:* justifica incluir regiões do DMN (mPFC, PCC, precuneus) no score de CRAVING, não apenas ínsula e ACC. Conteúdo que ativa o DMN além do VTA tem assinatura de craving-indução, não apenas de recompensa imediata.

---

**BOOK-06 — Alter, *Irresistible* (2017)**

Alter identifica os seis ingredientes que plataformas usam para engenheirar vício comportamental: objetivos convincentes, feedback positivo imprevisível, senso de progresso, escalada de dificuldade, tensões sociais irresolvidas, e experiências sociais incompletas. O segundo ingrediente — **feedback positivo imprevisível** — é Skinner aplicado ao design digital: variable-ratio schedule.

A contribuição mais útil de Alter para o Flicker não é neurológica mas fenomenológica: ele documenta que o conteúdo mais aditivo não é o que gera mais prazer, mas o que mantém o usuário em estado de antecipação irresolvida. Isso mapeia diretamente ao modelo de Schultz (REF-07) — dopamina máxima em incerteza — e a Sapolsky (BOOK-02) — 50% de probabilidade de recompensa.

*Contribuição para o Flicker:* valida o framework de scoring ao documentar empiricamente que as features de design mais aditivas são aquelas que maximizam a ativação dopaminérgica por incerteza — o mesmo fenômeno que o TRIBE v2 captura.

---

**BOOK-07 — Carr, *The Shallows* (2010)**

Carr documenta como o consumo crônico de conteúdo fragmentado (hiperlinks, scroll, autoplay) recabeia circuitos de atenção via neuroplasticidade. A internet treina processamento raso e varrida rápida em detrimento de atenção sustentada. Mecanicamente, isso ocorre porque cada fragmento de conteúdo novo dispara um mini-burst dopaminérgico de novidade — o cérebro aprende a preferir varredura rápida (muitos mini-bursts) sobre imersão profunda (um burst prolongado).

*Contribuição para o Flicker:* fornece o contexto evolutivo do problema que o Flicker mede. Um conteúdo com alto score de WANTING + baixo LIKING + alto CRAVING não é apenas um vídeo ruim — é um artefato otimizado para explorar exatamente o circuito de atenção fragmentada que Carr descreve.

---

**BOOK-08 — Twenge, *iGen* (2017)**

Twenge fornece a evidência epidemiológica em escala de que o fenômeno é real e grave: 11 milhões de jovens, múltiplos bancos de dados nacionais, correlação clara entre adoção de smartphone (2012+) e aumento de ansiedade, depressão e solidão. O capítulo sobre sono é particularmente relevante: telas antes de dormir disruptam a liberação de melatonina por supressão dopaminérgica, mas o mecanismo mais profundo é que o estado de antecipação dopaminérgica (checking compulsivo de notificações) é incompatível com o relaxamento necessário para o início do sono.

*Contribuição para o Flicker:* fornece a justificativa de impacto em saúde pública para o projeto. O Flicker não é um brinquedo — é uma ferramenta de mensuração de um fenômeno documentado em escala populacional.

---

**BOOK-09 — Skinner, *Science and Human Behavior* (1953)**

Skinner demonstrou que cronogramas de reforço variável (recompensas imprevisíveis, não fixas) produzem taxas de resposta mais altas e mais resistentes à extinção que qualquer outro cronograma. Um pombo em variable-ratio schedule continua pressionando uma alavanca muito depois que a recompensa para — muito mais do que um pombo em fixed-ratio schedule.

*Contribuição para o Flicker:* o fundamento comportamental clássico de tudo. O slot machine effect em redes sociais é literalmente Skinner. Toda notificação variável de like/comentário é um variable-ratio schedule. A análise do Flicker está medindo, em última instância, o quão bem um conteúdo ativa o mesmo circuito que Skinner identificou em 1953 — mas agora com resolução de voxel fMRI.

---

**BOOK-10 — Eyal, *Hooked* (2014)**

Eyal fornece o manual do design aditivo da perspectiva de produto. O Hook Model é: trigger (externo/interno) → ação → recompensa variável → investimento. O Capítulo 5 ("Variable Reward") é baseado explicitamente em Skinner e Schultz. Eyal documenta que as plataformas mais bem-sucedidas deliberadamente projetam variabilidade de recompensa para maximizar engajamento.

*Contribuição para o Flicker:* inversão útil do framework. Enquanto os estudos fMRI mostram o que o conteúdo faz ao cérebro, Eyal documenta que isso é feito de propósito. O Flicker está medindo o resultado de uma estratégia de design explícita — não um efeito colateral.

---

### 2.2 O que os Estudos fMRI Acrescentam

**A prova empírica de que o score funciona (REF-30 — Tong et al., PNAS 2020)**

NAcc BOLD no onset de vídeos prediz 28% da variância em visualizações reais. Este é o número mais importante para o projeto: não é 100%, mas é substancial para um preditor passivo baseado em 1-2 segundos de sinal neural.

**A validação do proxy BOLD → dopamina (REF-05 — Schott et al., 2008)**

BOLD do estriado ventral correlaciona r = 0.748 com liberação real de dopamina medida por PET. O sinal que o TRIBE v2 prediz não é metafórico — é um proxy fisiológico direto de neurotransmissão dopaminérgica.

**O circuito específico do TikTok (REF-29 — Su et al., 2021)**

Conteúdo TikTok personalizado ativa especificamente VTA + DMN. A personalização algorítmica amplifica a resposta neural — o que significa que o mesmo vídeo terá scores diferentes dependendo de se é servido de forma personalizada ou não.

**A hierarquia de ROIs com valores quantitativos (REF-03 — Jauhar et al., 2021)**

Meta-análise de 45 estudos fornece Hedges' g por região:
- Estriado ventral / ínsula: g = 0.42 → **peso primário**
- ACC / SMA: g = 0.39 → **peso secundário**

**A prova de estrutura cerebral modificada (REF-38, REF-39)**

Uso excessivo de redes sociais correlaciona com matéria cinzenta reduzida em NAcc e amígdala. Não é apenas ativação — é remodelação estrutural. O Flicker está medindo o gatilho de um processo que, cronicamente, altera anatomia cerebral.

---

## 3. Modelo de Scoring

### 3.1 Por que não existe um score único

A distinção de Berridge (BOOK-03, REF-19) torna qualquer score único cientificamente inadequado. "Quão viciante" e "quão satisfatório" são perguntas diferentes com respostas neuralmente dissociáveis. O Flicker responde às duas — e à diferença entre elas.

### 3.2 As quatro subscales

```
┌─────────────────────────────────────────────────────────────────┐
│  WANTING Score  (0-100)                                         │
│  "Quanto este conteúdo ativa motivação e busca dopaminérgica"   │
│                                                                  │
│  W = w₁·NAcc + w₂·VTA + w₃·Estriato_Ventral + w₄·Ínsula_ant   │
│                                                                  │
│  Regiões: NAcc (primário), VTA/SN, Estriado Ventral, Ínsula ant │
│  Base: REF-05, REF-07, REF-08, REF-19, BOOK-02, BOOK-03        │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│  LIKING Score   (0-100)                                         │
│  "Quanto este conteúdo gera prazer hedônico genuíno"            │
│                                                                  │
│  L = w₅·NAcc_shell + w₆·OFC_med + w₇·vmPFC + w₈·VP            │
│                                                                  │
│  Regiões: NAcc shell (hedonic hotspot), OFC medial, vmPFC,      │
│           Pallidum Ventral                                       │
│  Base: REF-10, REF-11, REF-19, REF-20, BOOK-03, BOOK-04        │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│  CRAVING Score  (0-100)                                         │
│  "Quanto este conteúdo induz urgência / cue-reactivity"         │
│                                                                  │
│  C = w₉·Ínsula_ant + w₁₀·ACC_dors + w₁₁·mPFC + w₁₂·DMN        │
│      − w₁₃·dlPFC                                                │
│                                                                  │
│  Regiões: Ínsula anterior, ACC dorsal, mPFC/DMN (+ Brewer)      │
│           dlPFC com peso NEGATIVO (controle inibitório)         │
│  Base: REF-12, REF-16, REF-17, REF-18, BOOK-05                 │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│  SOCIAL Score   (0-100)                                         │
│  "Quanto este conteúdo ativa drive de validação social"         │
│                                                                  │
│  S = w₁₄·FFA + w₁₅·mPFC + w₁₆·TPJ + w₁₇·Amígdala             │
│                                                                  │
│  Regiões: FFA (rostos), mPFC (mentalização), TPJ (perspectiva), │
│           Amígdala (saliência emocional)                         │
│  Base: REF-22, REF-23, REF-24, REF-28                          │
└─────────────────────────────────────────────────────────────────┘
```

### 3.3 O `addictive_gap` — a métrica mais importante

```
addictive_gap = WANTING − LIKING
```

Interpretação clínica baseada em Berridge (BOOK-03) e Lembke (BOOK-01):

| Gap | Interpretação |
|-----|--------------|
| gap ≤ 5 | Conteúdo equilibrado — wanting e liking alinhados |
| gap 5–20 | Leve tendência aditiva — engajamento supera satisfação |
| gap 20–40 | Conteúdo potencialmente viciante — padrão de doomscrolling |
| gap > 40 | Alta assinatura de vício — wanting intenso sem liking correspondente |

Este é o número que Lembke descreve clinicamente: usuários compulsivos não estão procurando prazer, estão aliviando déficit. O gap captura exatamente essa dissociação.

### 3.4 Score Total

```
TOTAL = α·WANTING + β·LIKING + γ·CRAVING + δ·SOCIAL
        (normalizado 0-100)
```

Pesos default (a calibrar empiricamente — ver Seção 6):

| Coeficiente | Valor inicial | Justificativa |
|-------------|--------------|---------------|
| α (WANTING) | 0.35 | Maior peso — preditor primário de engajamento (REF-30) |
| β (LIKING) | 0.25 | Segundo peso — componente de satisfação real |
| γ (CRAVING) | 0.25 | Terceiro peso — urgência e retenção compulsiva |
| δ (SOCIAL) | 0.15 | Menor peso — amplificador contextual |

### 3.5 Pesos de ROI — seed baseado em Hedges' g (REF-03)

| ROI | Hedges' g | Peso inicial | Subscale |
|-----|-----------|-------------|---------|
| NAcc / Estriado Ventral | 0.42 | 0.42 | WANTING |
| Ínsula anterior | 0.42 | 0.42 | WANTING + CRAVING |
| ACC dorsal | 0.39 | 0.39 | CRAVING |
| VTA / SN | — | 0.35 | WANTING |
| OFC medial | — | 0.30 | LIKING |
| vmPFC | — | 0.28 | LIKING |
| mPFC / DMN | — | 0.25 | CRAVING |
| Pallidum Ventral | — | 0.22 | LIKING |
| Amígdala | — | 0.20 | SOCIAL |
| FFA / Giro Fusiforme | — | 0.18 | SOCIAL |
| dlPFC | — | −0.25 | CRAVING (invertido) |
| TPJ | — | 0.15 | SOCIAL |

---

## 4. TRIBE v2 — Especificações Técnicas (verificadas no GitHub)

> [!important] Mudanças críticas vs. plano original
> O output do TRIBE v2 **NÃO é MNI volumétrico**. É uma superfície cortical fsaverage5. Isso muda completamente o atlas a usar e divide a inferência em dois caminhos (cortical + subcortical).

### 4.1 Output

| Parâmetro | Valor |
|-----------|-------|
| **Formato** | Superfície cortical **fsaverage5** (FreeSurfer) |
| **Shape** | `(n_timesteps, 20484)` float32 — 20.484 vértices, 10.242 por hemisfério |
| **Resolução temporal** | 1 Hz (1 predição/segundo) |
| **Lag hemodinâmico** | 5s offset aplicado internamente |
| **Sujeito** | Sujeito médio da população — zero-shot |

**Subcortical é um caminho separado:** 8.802 voxels subcorticais via `grids/run_subcortical.py`. **Não** é retornado pelo `predict()` principal.

### 4.2 Input

| Parâmetro | Valor |
|-----------|-------|
| **Formato aceito** | Arquivos de vídeo: `.mp4`, `.avi`, `.mkv`, `.mov`, `.webm` |
| **Imagens** | Precisam ser convertidas para vídeo via `moviepy.ImageClip` (~10fps, libx264) |
| **Chunk mínimo** | ~30s (o modelo processa sequências de 30–60s) |
| **Preprocessing** | Totalmente interno — apenas o path do arquivo |

### 4.3 Arquitetura interna

| Modalidade | Backbone | Dim |
|-----------|---------|-----|
| Vídeo | **V-JEPA2 Gigantic** — janela de 64 frames/4s | 1.280 |
| Áudio | Wav2Vec-BERT 2.0 | 1.024 |
| Texto | **LLaMA 3.2-3B** (requer HF auth) | 2.048 |

Fusion Transformer: 8 camadas, 8 heads, hidden 1.152 → projeta para 20.484 vértices.

### 4.4 Atlas para extração de ROIs

**NÃO usar Harvard-Oxford (volumétrico MNI).** Usar:

| Tipo | Atlas | ROIs |
|------|-------|------|
| **Cortical** | **Schaefer 400** (fsaverage5) | Ínsula, OFC, vmPFC, dlPFC, ACC, FFA, mPFC, TPJ |
| **Subcortical** | FreeSurfer aseg labels | NAcc, Amígdala, Pallidum Ventral, VTA (brainstem) |

### 4.5 Uso básico

```python
from tribev2 import TribeModel

model = TribeModel.from_pretrained("facebook/tribev2", cache_folder="./cache")

# Vídeo
df = model.get_events_dataframe(video_path="video.mp4")
preds, segments = model.predict(events=df)
# preds.shape → (n_seconds, 20484)

# Imagem: envolver em clip de 30s via moviepy primeiro
```

---

## 5. Arquitetura Técnica

### 5.1 Estrutura de arquivos

```
flicker/
├── Cargo.toml
├── src/
│   ├── main.rs              CLI — entrada, orquestração
│   ├── tribe_client.rs      HTTP client para o serviço Python
│   ├── score_engine.rs      Fórmulas WANTING/LIKING/CRAVING/SOCIAL
│   └── output.rs            Serialização JSON + terminal pretty
│
├── tribe_service/
│   ├── main.py              FastAPI server
│   ├── model.py             Wrapper TRIBE v2 (cortical + subcortical)
│   ├── roi_masker.py        Schaefer 400 (cortical) + aseg (subcortical)
│   └── requirements.txt
│
└── research/
    ├── neuroscience_references.md
    └── flicker_plan.md
```

### 5.2 Pipeline detalhado

```
INPUT: path para image/video
         │
         ▼
┌──────────────────────────────────────────┐
│  tribe_client.rs                         │
│  POST /predict  { "path": "..." }        │
└──────────────┬───────────────────────────┘
               │
               ▼
┌──────────────────────────────────────────┐
│  tribe_service/model.py                  │
│                                          │
│  Se imagem → moviepy.ImageClip(30s)     │
│  Se vídeo  → usa direto                 │
│                                          │
│  model.predict(events=df)               │
│  → preds_cortical: f32(n_sec, 20484)   │
│  → preds_subcortical: f32(n_sec, 8802) │  ← caminho separado
│                                          │
│  Agrega no tempo: mean sobre n_sec      │
│  → cortical: f32(20484,)               │
│  → subcortical: f32(8802,)             │
└──────────────┬───────────────────────────┘
               │
               ▼
┌──────────────────────────────────────────┐
│  tribe_service/roi_masker.py             │
│                                          │
│  CORTICAL (Schaefer 400, fsaverage5):   │
│  • Ínsula ant → parcel labels Ins_*     │
│  • OFC       → parcel labels OFC_*      │
│  • vmPFC     → Limbic_OFC / Default_PFC │
│  • dlPFC     → Cont_PFC_*              │
│  • ACC       → CingOper_*              │
│  • FFA       → Vis_*fusiform           │
│  • mPFC      → Default_PFC_*           │
│  • TPJ       → Default_Par_*           │
│                                          │
│  SUBCORTICAL (FreeSurfer aseg labels):  │
│  • NAcc      → label 26/58             │
│  • Amígdala  → label 18/54             │
│  • Pallidum  → label 13/52             │
│  • VTA/SN    → brainstem region        │
│                                          │
│  → dict[roi_name, float]               │
└──────────────┬───────────────────────────┘
               │ JSON: {"nacc": 0.82, "insula": 0.71, ...}
               ▼
┌──────────────────────────────────────────┐
│  score_engine.rs                         │
│                                          │
│  normalize z-score por ROI              │
│  clip [0, 1]                            │
│                                          │
│  WANTING = w·NAcc + w·VTA + w·Estr     │
│  LIKING  = w·NAcc_sh + w·OFC + w·VP   │
│  CRAVING = w·Ins + w·ACC - w·dlPFC     │
│  SOCIAL  = w·FFA + w·mPFC + w·TPJ     │
│  TOTAL   = α·W + β·L + γ·C + δ·S      │
│  GAP     = WANTING - LIKING            │
└──────────────┬───────────────────────────┘
               │
               ▼
┌──────────────────────────────────────────┐
│  output.rs                               │
│  JSON + terminal pretty-print            │
└──────────────────────────────────────────┘
```

### 5.3 Output JSON

```json
{
  "total": 78.4,
  "wanting": 85.2,
  "liking": 62.1,
  "craving": 71.8,
  "social": 88.3,
  "addictive_gap": 23.1,
  "interpretation": "Leve tendência aditiva — engajamento supera satisfação",
  "top_regions": [
    { "roi": "nucleus_accumbens", "activation": 0.87, "subscale": "WANTING" },
    { "roi": "vta", "activation": 0.81, "subscale": "WANTING" },
    { "roi": "fusiform_face_area", "activation": 0.79, "subscale": "SOCIAL" }
  ],
  "frames_analyzed": 5,
  "model": "facebook/tribev2"
}
```

---

## 6. Calibração dos Pesos

### 6.1 Pesos iniciais

Os pesos das subscales são seeded pelos valores de Hedges' g da meta-análise de Jauhar et al. (REF-03). Esses valores representam o efeito médio observado em estudos de recompensa — são um ponto de partida fundamentado, não arbitrário.

### 6.2 Estratégia de calibração empírica

**Ground truth disponível:**
- YouTube Analytics: tempo de visualização médio, taxa de replay, CTR (click-through rate)
- TikTok Creator Analytics: taxa de conclusão de vídeo, shares, saves
- Dataset público: o próprio estudo de Tong et al. (REF-30) tem dados de NAcc vs. viewership

**Processo:**
1. Coletar N vídeos com métricas de engajamento real conhecidas
2. Rodar o pipeline Flicker em todos
3. Regressão: `engajamento_real ~ α·WANTING + β·LIKING + γ·CRAVING + δ·SOCIAL`
4. Usar coeficientes resultantes como pesos calibrados

**Validação esperada:** baseado em REF-30, esperamos que NAcc (componente principal de WANTING) explique ~28% da variância de engajamento. Um modelo completo com 4 subscales deve explicar substancialmente mais.

---

## 7. Cronograma de Desenvolvimento

### Fase 1 — Fundação (investigação)
- [ ] Clonar `facebookresearch/tribev2` e inspecionar código/README
- [ ] Determinar: shape do output, espaço MNI, latência por frame
- [ ] Rodar demo interativo em `aidemos.atmeta.com/tribev2`
- [ ] Implementar `roi_masker.py` com Harvard-Oxford atlas

### Fase 2 — Prova de conceito
- [ ] `tribe_service/` mínimo — FastAPI + TRIBE v2 + ROI masking
- [ ] `tribe_client.rs` — HTTP client em Rust
- [ ] `score_engine.rs` — fórmulas com pesos fixos (seed de REF-03)
- [ ] Teste de sanidade: vídeo viral vs. vídeo entediante → scores divergentes?

### Fase 3 — Pipeline completo
- [ ] `sampler.rs` — frame sampling com detecção de onset
- [ ] `output.rs` — JSON + terminal pretty-print
- [ ] CLI completa (`flicker <path>`)

### Fase 4 — Calibração
- [ ] Dataset de vídeos com métricas de engajamento real
- [ ] Regressão dos pesos α, β, γ, δ
- [ ] Validação cruzada

---

## 8. Questões em Aberto

| Questão | Impacto | Onde descobrir |
|---------|---------|----------------|
| Espaço de saída do TRIBE v2 (MNI?) | Alto — define se atlas aplica diretamente | GitHub repo |
| Inferência frame-a-frame ou sequência? | Alto — define Frame Sampler | GitHub repo / paper |
| Latência por frame em GPU | Médio — define se é realtime ou batch | Benchmarks locais |
| Output por sujeito médio ou zero-shot? | Médio — define variabilidade do score | GitHub repo |
| Resolução suficiente para separar NAcc shell/core? | Médio — afeta WANTING vs. LIKING | Paper técnico |
| TRIBE v2 aceita video clip diretamente ou só frames? | Alto — afeta arquitetura do sampler | GitHub repo |

---

## 9. Diagrama Conceitual — Por que o `addictive_gap` importa

```
        LIKING
        (prazer real)
           ▲
    Alto   │    ● Conteúdo genuinamente bom
    LIKING │    (documentário, arte, música profunda)
           │
           │         ● Entretenimento equilibrado
           │         (filme bem feito, vídeo educativo)
           │
    Baixo  │                        ● ZONA DE VÍCIO
    LIKING │                        (scroll infinito, shorts, reels)
           │                        alto WANTING, baixo LIKING
           └─────────────────────────────────────────► WANTING
                 Baixo WANTING          Alto WANTING
                 (conteúdo monótono)    (conteúdo dopaminérgico)

addictive_gap = distância horizontal da diagonal
```

Conteúdo na diagonal inferior-direita tem alto wanting mas baixo liking — é o que Lembke descreve como o padrão clínico do vício digital, o que Berridge fundamenta teoricamente, e o que o Flicker torna mensurável objetivamente.

---

*Última atualização: 2026-04-01 | Projeto: [[Flicker]] | Refs: [[neuroscience_references]]*

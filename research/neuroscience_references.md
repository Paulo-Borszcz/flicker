---
title: Neuroscience References — Social Media Reward & Brain Activation
tags:
  - neuroscience
  - flicker
  - research
  - fMRI
  - dopamine
  - reward
  - social-media
created: 2026-04-01
project: "[[Flicker]]"
status: active
---

# Neuroscience References: Social Media Reward, Brain Activation & Content Addiction

Base de referências para o projeto **Flicker** — sistema de rating de conteúdo baseado em ativação cerebral predita (TRIBE v2).

## Índice

1. [[#1. Circuito de Recompensa — Anatomia e Hierarquia de ROIs]]
2. [[#2. Núcleo Accumbens e Estriado Ventral]]
3. [[#3. VTA, Dopamina e Predição de Recompensa]]
4. [[#4. Córtex Orbitofrontal e vmPFC]]
5. [[#5. Amígdala e Saliência Emocional]]
6. [[#6. Ínsula — Craving e Interoception]]
7. [[#7. Córtex Pré-Frontal (dlPFC/ACC) — Controle Inibitório]]
8. [[#8. Wanting vs. Liking — A Distinção de Berridge]]
9. [[#9. Estudos fMRI em Redes Sociais — Likes e Feedback Social]]
10. [[#10. Estudos Específicos TikTok, Instagram e Short-Form Video]]
11. [[#11. Mudanças Estruturais Cerebrais e Uso de Redes Sociais]]
12. [[#12. Revisões Gerais — Neurociência do Vício em Redes Sociais]]
13. [[#13. Atlases Neurológicos para Definição de ROIs]]
14. [[#14. Tabela Pesos de ROI para o Score de Reward]]

---

## 1. Circuito de Recompensa — Anatomia e Hierarquia de ROIs

### REF-01 — The Reward Circuit: Linking Primate Anatomy and Human Imaging

| Campo | Valor |
|-------|-------|
| **Autores** | Suzanne N. Haber, Brian Knutson |
| **Ano** | 2010 |
| **Journal** | Neuropsychopharmacology, 35(1): 4–26 |
| **DOI** | https://doi.org/10.1038/npp.2009.129 |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC3055449/ |

> [!abstract] Resumo
> Referência canônica para anatomia do circuito de recompensa. Define o circuito central como: estriado ventral (NAcc, caudado ventral), OFC/vmPFC, ACC, VTA/substantia nigra, e pallidum ventral. Descreve a **espiral striato-nigro-striatal** — circuito que propaga sinais de recompensa para sistemas de hábito/motor — mecanismo fundamental para entender como conteúdo digital gera vício comportamental.

---

### REF-02 — Using fMRI to Study Reward Processing in Humans: Past, Present, and Future

| Campo | Valor |
|-------|-------|
| **Autores** | Kainan S. Wang, David V. Smith, Mauricio R. Delgado |
| **Ano** | 2016 |
| **Journal** | Journal of Neurophysiology, 115(3): 1664–1678 |
| **DOI** | https://doi.org/10.1152/jn.00333.2015 |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC4808130/ |

> [!abstract] Resumo
> Revisão metodológica de como o sinal BOLD no NAcc/estriado ventral é extraído em paradigmas de recompensa. Documenta que respostas do estriado ventral correlacionam com visualização passiva de estímulos de recompensa condicionados — diretamente relevante para scoring de conteúdo visual. Cobre abordagens de definição de ROI (máscaras anatômicas, coordenadas de meta-análise, functional localizers).

---

### REF-03 — Brain Activations Associated with Anticipation and Delivery of Monetary Reward: Meta-Analysis

| Campo | Valor |
|-------|-------|
| **Autores** | S. Jauhar et al. |
| **Ano** | 2021 |
| **Journal** | PLOS ONE, 16(8): e0255292 |
| **DOI** | https://doi.org/10.1371/journal.pone.0255292 |

> [!abstract] Resumo
> Meta-análise de 45 estudos fMRI que fornece uma das poucas **hierarquias quantitativas de ROI** por tamanho de cluster e effect size. Durante antecipação de recompensa, o maior cluster foi **estriado ventral / ínsula** (5.644 voxels, Hedges' g = 0.42), seguido por ACC/SMA (3.961 voxels, g = 0.39). Diretamente utilizável para ponderar ROIs no sistema de scoring: regiões com clusters maiores e g mais alto devem receber maior peso.

> [!tip] Relevância para o Flicker
> Este é um dos únicos papers que fornece hierarquia *quantitativa* de ROIs — usar os valores de Hedges' g diretamente como pesos iniciais antes da calibração empírica.

---

## 2. Núcleo Accumbens e Estriado Ventral

### REF-04 — The Ventral Striatum Dissociates Information Expectation, Reward Anticipation, and Reward Receipt

| Campo | Valor |
|-------|-------|
| **Autores** | Phelps, E.A. et al. |
| **Ano** | 2020 |
| **Journal** | PNAS, 117(26): 15200–15208 |
| **DOI** | https://doi.org/10.1073/pnas.1911778117 |

> [!abstract] Resumo
> Demonstra que o estriado ventral é funcionalmente subdividido: diferentes sub-regiões dissociam expectativa de informação, antecipação e recebimento de recompensa. O NAcc shell (hotspot hedônico) e o caudado ventral (predição de valor) devem ser tratados separadamente. Justifica a separação entre sub-ROIs do NAcc em um sistema de scoring de alta resolução.

---

### REF-05 — Mesolimbic fMRI Activations during Reward Anticipation Correlate with Ventral Striatal Dopamine Release

| Campo | Valor |
|-------|-------|
| **Autores** | Björn H. Schott et al. |
| **Ano** | 2008 |
| **Journal** | Journal of Neuroscience, 28(52): 14311–14319 |
| **DOI** | https://doi.org/10.1523/JNEUROSCI.2058-08.2008 |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC6671462/ |

> [!abstract] Resumo
> Estudo PET/fMRI multimodal que **valida diretamente o sinal BOLD como proxy de liberação de dopamina** no estriado ventral. Atividade BOLD do SN/VTA correlacionou com deslocamento de [¹¹C]raclopride no NAcc (r = 0.748, p = 0.004). Estabelece que ativação fMRI do NAcc em resposta a conteúdo visual reflete genuinamente transmissão dopaminérgica mesolímbica — a base fisiológica para usar esse sinal como score de reward.

> [!important] Achado-chave
> r = 0.748 entre BOLD e dopamina real. Justificativa fisiológica direta para usar o output do TRIBE v2 como proxy de liberação dopaminérgica.

---

### REF-06 — High-Resolution fMRI of Dopaminergic Midbrain and Nucleus Accumbens during Reward and Salience Processing

| Campo | Valor |
|-------|-------|
| **Autores** | Kahnt, T. et al. |
| **Ano** | 2020 |
| **Journal** | European Neuropsychopharmacology, 36: 71–82 |
| **DOI** | https://doi.org/10.1016/j.euroneuro.2020.05.009 |
| **PubMed** | https://pubmed.ncbi.nlm.nih.gov/32546416/ |

> [!abstract] Resumo
> fMRI a 7T dissecando VTA, SN, NAcc core vs. shell durante tarefas de recompensa. NAcc ventromedial (hedônico) vs. dorsolateral (motor/cognitivo) mostram perfis funcionais distintos. Justifica tratar NAcc shell (hedônico) e core (motivacional) como features separadas no scoring se a resolução do atlas permitir.

---

## 3. VTA, Dopamina e Predição de Recompensa

### REF-07 — Dopamine Reward Prediction Error Coding

| Campo | Valor |
|-------|-------|
| **Autores** | Wolfram Schultz |
| **Ano** | 2016 |
| **Journal** | Dialogues in Clinical Neuroscience |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC4826767/ |

> [!abstract] Resumo
> Revisão definitiva do pesquisador que descobriu o sinal de **reward prediction error (RPE)** em neurônios dopaminérgicos. Neurônios de dopamina disparam maximamente para recompensas inesperadas (RPE positivo), são suprimidos quando recompensas esperadas não chegam (RPE negativo), e neutros para recompensas totalmente previstas. Notificações variáveis de redes sociais — timing e valência imprevisíveis de likes, comentários, mensagens — criam as condições exatas para ativação máxima de RPE dopaminérgico. Este é o mecanismo neurobiológico do **"efeito slot machine"** no design de plataformas.

---

### REF-08 — Speed-Related Activation in the Mesolimbic Dopamine System during Driver-View Videos

| Campo | Valor |
|-------|-------|
| **Autores** | Kiyohito Iigaya et al. |
| **Ano** | 2018 |
| **Journal** | Scientific Reports, 8 |
| **DOI** | https://doi.org/10.1038/s41598-017-18792-y |

> [!abstract] Resumo
> Um dos poucos estudos fMRI examinando ativação do VTA em resposta a **visualização passiva de vídeo**. O sinal BOLD do VTA aumentou com conteúdo visual de maior velocidade/dinamismo em vídeos POV. Demonstra que o sistema dopaminérgico mesolímbico responde a estímulos visuais dinâmicos com features de saliência motivacional — suportando a inclusão do VTA como feature de scoring em vídeos, mesmo sem demanda de tarefa ativa.

---

### REF-09 — The Formation and Function of the VTA Dopamine System

| Campo | Valor |
|-------|-------|
| **Ano** | 2024 |
| **Journal** | Frontiers in Neuroscience |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC11011984/ |

> [!abstract] Resumo
> Revisão do circuito VTA-NAcc (via mesolímbica), central para comportamento motivado, aprendizado por reforço e predição de recompensa. Neurônios de glutamato do VTA podem conduzir reforço positivo mesmo sem co-liberação de dopamina. Explica como conteúdo digital que dispara novidade (sinal de novidade do VTA) ativa consistentemente aprendizado de recompensa mesmo quando o conteúdo não é intrinsecamente recompensador.

---

## 4. Córtex Orbitofrontal e vmPFC

### REF-10 — Subjective Reward Value of Visual Stimuli is Coded in Human Striatum and Orbitofrontal Cortex

| Campo | Valor |
|-------|-------|
| **Autores** | Sanja Klein et al. |
| **Ano** | 2020 |
| **Journal** | Behavioural Brain Research, 393: 112792 |
| **DOI** | https://doi.org/10.1016/j.bbr.2020.112792 |

> [!abstract] Resumo
> Mede diretamente como o **valor subjetivo de recompensa de estímulos visuais** é codificado no estriado e OFC via fMRI (n=72). Atividade BOLD no NAcc, caudado, e OFC correlacionou positivamente com ratings individuais de arousal e preferência para clipes visuais. Indivíduos com maior alinhamento neural-preferência nessas regiões mostraram maiores sintomas de visualização problemática — link direto entre codificação de recompensa OFC/estriato e engajamento aditivo.

---

### REF-11 — Multivariate Neural Representations of Value during Reward Anticipation and Consummation in the Human OFC

| Campo | Valor |
|-------|-------|
| **Autores** | Howard, J.D. and Kahnt, T. |
| **Ano** | 2016 |
| **Journal** | Scientific Reports, 6: 29079 |
| **DOI** | https://doi.org/10.1038/srep29079 |

> [!abstract] Resumo
> Usando MVPA (multi-voxel pattern analysis), demonstra que o OFC codifica **magnitude e valência de outcomes de recompensa** — OFC lateral codifica perdas, OFC medial codifica ganhos. Respostas BOLD do OFC são linearmente relacionadas à pleasantness subjetiva reportada, estabelecendo essa região como o "medidor de valor hedônico" do cérebro. Justifica OFC medial como um peso quantitativo forte para intensidade hedônica em um score contínuo.

---

### REF-12 — Dysfunction of the Prefrontal Cortex in Addiction: Neuroimaging Findings and Clinical Implications

| Campo | Valor |
|-------|-------|
| **Autores** | Rita Z. Goldstein, Nora D. Volkow |
| **Ano** | 2011 |
| **Journal** | Nature Reviews Neuroscience, 12(11): 652–669 |
| **DOI** | https://doi.org/10.1038/nrn3119 |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC3462342/ |

> [!abstract] Resumo
> Revisão definitiva de disfunção pré-frontal em vício, propondo a síndrome **iRISA** (Impaired Response Inhibition and Salience Attribution). dlPFC mostra hipoatividade durante controle inibitório; vmPFC/mOFC mostra hiperatividade a cues de recompensa. Para o scoring, justifica um **peso inverso para dlPFC**: menor ativação dlPFC durante visualização de conteúdo indica maior engajamento aditivo (falha do controle top-down).

---

### REF-13 — Activity in dlPFC and its Effective Connectivity to vmPFC are Associated with Temporal Discounting

| Campo | Valor |
|-------|-------|
| **Autores** | Todd A. Hare, Jonathan Camerer, Antonio Rangel |
| **Ano** | 2014 |
| **Journal** | Frontiers in Neuroscience, 8: 50 |
| **DOI** | https://doi.org/10.3389/fnins.2014.00050 |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC3957025/ |

> [!abstract] Resumo
> Autocontrole bem-sucedido envolve dlPFC ativado exercendo conectividade efetiva sobre vmPFC, down-regulando o sinal de valor subjetivo codificado lá. vmPFC codifica **valor subjetivo independente do tipo de recompensa** (comida, dinheiro, estímulos sociais) — tornando-o um dos alvos de quantificação de recompensa mais domain-general disponíveis. O ratio de acoplamento dlPFC→vmPFC pode indexar engajamento auto-regulatório.

---

## 5. Amígdala e Saliência Emocional

### REF-14 — Amygdala fMRI — A Critical Appraisal of the Extant Literature

| Campo | Valor |
|-------|-------|
| **Autores** | Tim Varkevisser, Elbert Geuze, Jack van Honk |
| **Ano** | 2024 |
| **Journal** | Neuroscience & Biobehavioral Reviews |
| **DOI** | https://doi.org/10.1177/26331055241270591 |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC11325331/ |

> [!abstract] Resumo
> Revisão abrangente da literatura de fMRI da amígdala. A subdivisão basolateral é o **principal sítio onde associações estímulo-recompensa e estímulo-punição são formadas**. Responde preferencialmente a estímulos visuais emocionalmente salientes, imprevisíveis ou biologicamente significativos (rostos com expressões emocionais, sinais sociais) com conectividade bidirecional com o córtex visual — ativação da amígdala pode amplificar processamento visual precoce de conteúdo recompensador.

---

### REF-15 — Brain Anatomy Alterations Associated with Social Networking Site (SNS) Addiction

| Campo | Valor |
|-------|-------|
| **Autores** | Qinghua He, Ofir Turel, Antoine Bechara |
| **Ano** | 2017 |
| **Journal** | Scientific Reports (Nature) |
| **DOI** | https://doi.org/10.1038/srep45064 |
| **PubMed** | https://pubmed.ncbi.nlm.nih.gov/28332625/ |

> [!abstract] Resumo
> MRI estrutural por voxel-based morphometry em indivíduos com vício em SNS revelou **volume de matéria cinzenta reduzido bilateralmente na amígdala** — região crítica para processamento emocional e saliência de recompensa. Ao contrário do vício em substâncias (onde ACC diminui), aqui ACC correlacionou positivamente com severidade do vício, sugerindo perfil neural distinto onde hiper-reatividade emocional (disfunção da amígdala), não falha de inibição, conduz uso compulsivo.

---

## 6. Ínsula — Craving e Interoception

### REF-16 — The Insula and Drug Addiction: An Interoceptive View of Pleasure, Urges, and Decision-Making

| Campo | Valor |
|-------|-------|
| **Autores** | Nasir H. Naqvi, Antoine Bechara |
| **Ano** | 2010 |
| **Journal** | Brain Structure and Function, 214(5–6): 435–450 |
| **DOI** | https://doi.org/10.1007/s00429-010-0268-7 |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC3698865/ |

> [!abstract] Resumo
> Estabelece a ínsula como **substrato neural do craving e urgências subjetivas** via representação interoceptiva. Pacientes com lesões da ínsula tiveram disrupção dramática do vício (63% vs 8% em controles). Para scoring de conteúdo visual, ativação da ínsula representa o grau em que conteúdo dispara ressonância interoceptiva — o componente corporal sentido do "querer" — tornando-a um peso específico de craving distinto do prazer hedônico puro.

---

### REF-17 — The Insula: A Critical Neural Substrate for Craving and Drug Seeking under Conflict and Risk

| Campo | Valor |
|-------|-------|
| **Autores** | Pushpa Joshi, Alain Dagher |
| **Ano** | 2014 |
| **Journal** | Frontiers in Psychiatry, 5: 68 |
| **DOI** | https://doi.org/10.3389/fpsyt.2014.00068 |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC4114146/ |

> [!abstract] Resumo
> A ínsula anterior é especificamente ativada durante **craving induzido por cue em condições de conflito e incerteza**. Ativação da ínsula durante exposição a cue correlaciona com ratings subjetivos de craving em múltiplos tipos de vício. Suporta usar ativação da ínsula anterior como **subscale de craving** dentro de um score composto, separado do prazer hedônico (NAcc/OFC) e wanting motivacional (VTA/estriato).

---

## 7. Córtex Pré-Frontal (dlPFC/ACC) — Controle Inibitório

### REF-18 — Role of the Anterior Cingulate and Medial OFC in Processing Drug Cues in Cocaine Addiction

| Campo | Valor |
|-------|-------|
| **Autores** | Rita Z. Goldstein et al. |
| **Ano** | 2007 |
| **Journal** | Neuroscience, 144(4): 1153–1159 |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC1852512/ |

> [!abstract] Resumo
> Dissociação do ACC caudal-dorsal (monitoramento de conflito cognitivo; ativação correlacionou r = −0.86 com valência negativa atribuída a cues) do ACC rostroventral/OFC medial (regulação emocional e monitoramento de erro). Para scoring: **ativação elevada do ACC dorsal** sinaliza conflito motivacional aumentado e captura atencional por conteúdo; **redução ACC ventral / mOFC** é marcador de controle inibitório diminuído.

---

## 8. Wanting vs. Liking — A Distinção de Berridge

> [!note] Por que isso importa para o Flicker
> Dopamina ≠ prazer. O score precisa separar *wanting* (motivação dopaminérgica) de *liking* (prazer hedônico opioidérgico). Um conteúdo pode ser altamente viciante (alto wanting) sem ser genuinamente prazeroso — esta distinção é central para o modelo de scoring.

### REF-19 — Dissecting Components of Reward: 'Liking', 'Wanting', and Learning

| Campo | Valor |
|-------|-------|
| **Autores** | Kent C. Berridge, Terry E. Robinson, J. Wayne Aldridge |
| **Ano** | 2009 |
| **Journal** | Current Opinion in Pharmacology, 9(1): 65–73 |
| **DOI** | https://doi.org/10.1016/j.coph.2008.12.014 |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC2756052/ |

> [!abstract] Resumo
> O paper definitivo dissecando recompensa em três componentes neurobiologicamente distintos: **liking** (impacto hedônico; mu-opioides e endocanabinoides no NAcc shell e pallidum ventral), **wanting** (saliência de incentivo; dopamina em rede mesolímbica ampla), e **learning** (predição de recompensa; dopamina e glutamato). Criticamente, **dopamina NÃO media prazer** — depleção de dopamina elimina motivação sem eliminar prazer hedônico. Fundação teórica para um sistema de scoring multi-escala: separar "wanting subscale" (NAcc, VTA, estriato ventral) de "liking subscale" (NAcc shell hotspot, OFC pleasantness).

---

### REF-20 — Pleasure Systems in the Brain (Hedonic Hotspots)

| Campo | Valor |
|-------|-------|
| **Autores** | Kent C. Berridge, Morten L. Kringelbach |
| **Ano** | 2015 |
| **Journal** | Neuron, 86(3): 646–664 |
| **DOI** | https://doi.org/10.1016/j.neuron.2015.02.018 |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC4425246/ |

> [!abstract] Resumo
> Mapeia todos os **hedonic hotspots** identificados no cérebro: zona ~1mm³ no NAcc shell rostrodorsal medial (liking amplificado por opioides), hotspot ventral pallidum posterior (o único cuja lesão abole todo prazer normal), e hotspots prováveis em OFC e ínsula. Justifica tratar ativação do NAcc shell como o peso primário de "intensidade hedônica", com VP, OFC e ínsula como amplificadores hedônicos secundários.

---

### REF-21 — The Incentive-Sensitization Theory of Addiction — 30 Years On

| Campo | Valor |
|-------|-------|
| **Autores** | Terry E. Robinson, Kent C. Berridge |
| **Ano** | 2025 |
| **Journal** | Annual Review of Psychology, 76 |
| **DOI** | https://doi.org/10.1146/annurev-psych-011624-024031 |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC11773642/ |

> [!abstract] Resumo
> Retrospectiva de 30 anos da Incentive-Sensitization Theory (IST): sistemas dopaminérgicos mesolímbicos mediam "wanting" mas NÃO "liking", e exposição repetida sensibiliza esses sistemas tornando-os **hiper-reativos a cues** sem aumentar prazer real. O paper estende IST para vícios comportamentais (jogo, internet, pornografia). Fundamento teórico chave: sistemas mesolímbicos sensibilizados produzem wanting excessivo disparado por cue, conduzindo engajamento compulsivo — razão pela qual scoring de circuitos de recompensa via fMRI prediz potencial aditivo.

---

## 9. Estudos fMRI em Redes Sociais — Likes e Feedback Social

### REF-22 — Nucleus Accumbens Response to Gains in Reputation Predicts Social Media Use

| Campo | Valor |
|-------|-------|
| **Autores** | Dar Meshi, Carmen Morawetz, Hauke R. Heekeren |
| **Ano** | 2013 |
| **Journal** | Frontiers in Human Neuroscience |
| **URL** | https://www.frontiersin.org/journals/human-neuroscience/articles/10.3389/fnhum.2013.00439/full |
| **PubMed** | https://pubmed.ncbi.nlm.nih.gov/24009567/ |

> [!abstract] Resumo
> Primeiro estudo fMRI a ligar atividade cerebral diretamente ao uso real do Facebook. O **NAcc esquerdo** mostrou ativação significativamente maior para ganhos de reputação pessoal vs. observar ganhos dos outros — e essa ativação do NAcc **prediu a intensidade de uso do Facebook**. Recompensa monetária não prediu uso, isolando recompensa social como o driver principal. Estabelece que o circuito de dopamina mesolímbico responde à validação social da mesma forma que a recompensas primárias.

---

### REF-23 — The Power of the Like in Adolescence: Neural and Behavioral Responses to Social Media

| Campo | Valor |
|-------|-------|
| **Autores** | Lauren E. Sherman et al. |
| **Ano** | 2016 |
| **Journal** | Psychological Science |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC5387999/ |
| **PubMed** | https://pubmed.ncbi.nlm.nih.gov/27247125/ |

> [!abstract] Resumo
> Estudo fMRI landmark usando paradigma simulado do Instagram com adolescentes. Visualizar fotos com muitos likes ativou **NAcc, caudado, putâmen, tálamo, VTA e tronco cerebral** — o circuito completo de dopamina mesolímbica. Endosso de pares (alta contagem de likes) também ativou regiões de cognição social (mPFC medial, precuneus) e imitação (GFI), demonstrando que o mecanismo de "like" sequestra simultaneamente circuitos de recompensa e aprendizado social.

---

### REF-24 — What the Brain 'Likes': Neural Correlates of Providing Feedback on Social Media

| Campo | Valor |
|-------|-------|
| **Autores** | Dar Meshi, Eva Morawetz et al. |
| **Ano** | 2018 |
| **Journal** | Social Cognitive and Affective Neuroscience |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC6121147/ |

> [!abstract] Resumo
> fMRI examinando resposta cerebral quando participantes dão likes a outros. Dar feedback ativou **estriado ventral, vmPFC, estriado dorsal, amígdala e ACC** — espelhando quase completamente a ativação de receber likes. O mecanismo de recompensa é bidirecional: tanto dar quanto receber aprovação social engaja o circuito de recompensa, explicando loops de reforço embutidos na "like economy".

---

### REF-25 — The Effects of Social Feedback Through the "Like" Feature on Brain Activity: Systematic Review

| Campo | Valor |
|-------|-------|
| **Autores** | Artemisa R. Dores et al. |
| **Ano** | 2025 |
| **Journal** | Healthcare (Basel) |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC11719588/ |

> [!abstract] Resumo
> Revisão sistemática de 11 estudos de neuroimagem (n=504) sobre resposta cerebral a likes. **NAcc, VTA, vmPFC, córtex cingulado médio e amígdala** ativados consistentemente por feedback positivo; vlPFC e mPFC esquerdo ativados por feedback negativo. Achado quantitativo chave: ativação do NAcc a feedback social positivo foi **positivamente correlacionada com intensidade de uso de redes sociais** (κ de Cohen = 0.93 para confiabilidade interavaliadores).

---

### REF-26 — Disclosing Information About the Self is Intrinsically Rewarding

| Campo | Valor |
|-------|-------|
| **Autores** | Diana I. Tamir, Jason P. Mitchell |
| **Ano** | 2012 |
| **Journal** | PNAS |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC3361411/ |
| **DOI** | https://doi.org/10.1073/pnas.1202129109 |

> [!abstract] Resumo
> Estudo fMRI demonstrando que auto-divulgação — o comportamento central das redes sociais — ativa o **sistema de dopamina mesolímbico incluindo NAcc e VTA**, o mesmo circuito de comida, sexo e dinheiro. Participantes renunciaram voluntariamente a recompensa monetária para falar sobre si mesmos. Como ~80% dos posts em redes sociais são auto-referenciais, isso explica por que postar conteúdo é neurologicamente reforçador independente de receber qualquer feedback.

---

### REF-27 — Reward-Related Neural Activation During Social Media Exposure in Young Women with Non-Suicidal Self-Injury

| Campo | Valor |
|-------|-------|
| **Ano** | 2025 |
| **Journal** | Translational Psychiatry (Nature) |
| **URL** | https://www.nature.com/articles/s41398-025-03536-8 |

> [!abstract] Resumo
> fMRI com paradigma naturalístico do Instagram (comentários positivos/negativos em fotos reais). Participantes clínicas mostraram ativação **embotada no NAcc, caudado e córtex frontal medial** para comentários positivos — evidência de desregulação de recompensa. Controles saudáveis mostraram ativação estriatal robusta. Fornece evidência direta para um continuum de severidade na rede neural de recompensa.

---

### REF-28 — The Emerging Neuroscience of Social Media

| Campo | Valor |
|-------|-------|
| **Autores** | Dar Meshi, Diana I. Tamir, Hauke R. Heekeren |
| **Ano** | 2015 |
| **Journal** | Trends in Cognitive Sciences |
| **URL** | https://www.sciencedirect.com/science/article/abs/pii/S1364661315002284 |
| **PubMed** | https://pubmed.ncbi.nlm.nih.gov/26578288/ |

> [!abstract] Resumo
> Revisão seminal que estabelece o campo da neurociência de redes sociais. Propõe três sistemas neurais que sustentam o comportamento em redes sociais: (1) circuitos de recompensa/valoração (estriato, vmPFC), (2) redes de mentalização (TPJ, mPFC) para entender estados mentais de outros usuários, e (3) sistemas auto-referenciais (precuneus, PCC) para gerenciamento de identidade.

---

## 10. Estudos Específicos: TikTok, Instagram e Short-Form Video

### REF-29 — Viewing Personalized TikTok Videos Activates Default Mode Network and VTA

| Campo | Valor |
|-------|-------|
| **Autores** | Conghui Su et al. |
| **Ano** | 2021 |
| **Journal** | NeuroImage |
| **DOI** | https://doi.org/10.1016/j.neuroimage.2021.118136 |

> [!abstract] Resumo
> **O mais direto estudo fMRI de consumo de conteúdo TikTok até hoje.** Participantes visualizando vídeos personalizados pelo TikTok (vs. não personalizados) mostraram ativação significativamente mais forte no **Default Mode Network, VTA, córtex pré-frontal lateral, tálamo anterior e cerebelo**. Análise PPI revelou acoplamento mais forte entre sub-regiões ativadas do DMN e vias de processamento audiovisual e rede frontoparietal. ~5.9% dos usuários de TikTok na amostra mostraram sinais de uso problemático significativo.

> [!tip] Relevância para o Flicker
> As regiões ativadas por conteúdo TikTok personalizado (VTA + DMN) são exatamente as que o TRIBE v2 precisa mascarar. Este estudo valida empiricamente o ROI set.

---

### REF-30 — Brain Activity Forecasts Video Engagement in an Internet Attention Market

| Campo | Valor |
|-------|-------|
| **Autores** | Lester C. Tong et al. |
| **Ano** | 2020 |
| **Journal** | PNAS |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC7104008/ |
| **DOI** | https://doi.org/10.1073/pnas.1905178117 |

> [!abstract] Resumo
> Participantes assistiram clipes do YouTube no scanner fMRI sem tarefa; sinais neurais no onset do vídeo previram tanto escolhas individuais quanto **audiência real do mundo real**. Atividade do **NAcc no onset do vídeo prediu duração de visualização individual** (β = 0.039, p < 0.001) e respondeu por 28% da variância em frequência de visualizações agregadas. Atividade da ínsula anterior (arousal negativo) teve efeito oposto (β = −0.047). Estabelece ativação do NAcc como **neuro-marcador mensurável de conteúdo viral**.

> [!important] Validação direta do conceito Flicker
> NAcc BOLD no onset do vídeo prediz visualizações reais (28% da variância). Esta é a evidência empírica direta de que ativação do NAcc → engajamento real — o fundamento do sistema de scoring.

---

### REF-31 — Neuroanatomical and Functional Substrates of Short Video Addiction

| Campo | Valor |
|-------|-------|
| **Autores** | Yuanyuan Gao et al. |
| **Ano** | 2025 |
| **Journal** | NeuroImage |
| **DOI** | https://doi.org/10.1016/j.neuroimage.2025.121029 |

> [!abstract] Resumo
> Estudo de neuroimagem multimodal ligando severidade de Short Video Addiction (SVA) a **volume aumentado de matéria cinzenta no OFC e cerebelo bilateral**, e atividade espontânea neural elevada no dlPFC, PCC, cerebelo e polo temporal. Apresenta assinaturas transcriptômicas e celulares específicas do SVA, com expressão predominante em neurônios excitatórios e inibitórios.

---

### REF-32 — Loss Aversion and Evidence Accumulation in Short-Video Addiction

| Campo | Valor |
|-------|-------|
| **Autores** | Chang Liu et al. |
| **Ano** | 2025 |
| **Journal** | NeuroImage |
| **DOI** | https://doi.org/10.1016/j.neuroimage.2025.121250 |
| **PubMed** | https://pubmed.ncbi.nlm.nih.gov/40324736/ |

> [!abstract] Resumo
> Severidade de SVA foi negativamente correlacionada com coeficientes de aversão à perda — usuários aditivos são menos sensíveis a perdas financeiras e tomam decisões mais impulsivas. Correlatos neurais: ativação reduzida de ganho no **precuneus direito** e atividade de perda aumentada no cerebelo direito e giro pós-central esquerdo.

---

### REF-33 — How Short Video Addiction Affects Risk Decision-Making (fNIRS Study)

| Campo | Valor |
|-------|-------|
| **Autores** | Shu Zhang, Shiyi Li |
| **Ano** | 2025 |
| **Journal** | Frontiers in Human Neuroscience |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC12015723/ |

> [!abstract] Resumo
> Usando fNIRS em 45 participantes (23 SVA, 22 controles), indivíduos com SVA mostraram **ativação elevada no OFC direito e área frontopolar direita** durante decisões de risco quando cues relacionados a vídeo estavam presentes. Exposição a cues de vídeo vs. neutros em SVA: taxa de explosão de balão significativamente mais alta (10.14 vs. 8.40, p < 0.01, η² = 0.172) e tempos de reação mais curtos.

---

### REF-34 — Association of Habitual Social Media Checking with Longitudinal Functional Brain Development

| Campo | Valor |
|-------|-------|
| **Autores** | Maria T. Maza, Eva H. Telzer et al. |
| **Ano** | 2023 |
| **Journal** | JAMA Pediatrics |
| **DOI** | https://doi.org/10.1001/jamapediatrics.2022.4924 |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC9857400/ |

> [!abstract] Resumo
> Estudo longitudinal fMRI de 3 anos com 169 adolescentes. Checadores habituais (15+ checks/dia) mostraram trajetórias neurais divergentes: **menor sensibilidade neural basal no NAcc/ínsula posterior/estriato ventral e dlPFC**, que aumentou ao longo do tempo — oposto de não-checadores. Essa sensibilização neurológica ao feedback social (β = 0.11–0.19 entre regiões) pode preparar ciclos de checking compulsivo.

---

### REF-35 — Modern Day High: The Neurocognitive Impact of Social Media Usage (EEG Study)

| Campo | Valor |
|-------|-------|
| **Autores** | Abhijeet Satani et al. |
| **Ano** | 2025 |
| **Journal** | Cureus |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC12329480/ |

> [!abstract] Resumo
> Estudo EEG de 30 minutos em 100 adultos saudáveis mapeando mudanças em brainwaves durante sessões ao vivo de redes sociais. Posts emocionalmente intensos eliciaram **62% de aumento em gama** vs. conteúdo neutro; **redução de 22% em beta pré-frontal** após apenas 20 minutos de uso. Participantes femininas mostraram respostas gama 25% mais fortes a conteúdo estético (p < 0.01); ANOVA: F(2,198) = 24.5, p < 0.001.

---

### REF-36 — Mobile Phone Short Video Use Negatively Impacts Attention Functions: EEG Study

| Campo | Valor |
|-------|-------|
| **Autores** | Tingting Yan et al. |
| **Ano** | 2024 |
| **Journal** | Frontiers in Human Neuroscience |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC11236742/ |

> [!abstract] Resumo
> Poder teta (4–8 Hz) no PFC durante tarefa de controle executivo foi **negativamente correlacionado com scores de tendência de vício em short-video** (r = −0.395, p = 0.007). Scores de autocontrole também negativamente correlacionados (r = −0.320, p = 0.026). Oscilações teta são marcadores neurais bem estabelecidos de controle cognitivo — usuários com maior tendência aditiva mostram engajamento pré-frontal mensuravelmente mais fraco.

---

### REF-37 — Developmental Changes in Brain Function Linked with Addiction-Like Social Media Use Two Years Later

| Campo | Valor |
|-------|-------|
| **Autores** | Jessica S. Flannery, Eva H. Telzer et al. |
| **Ano** | 2024 |
| **Journal** | Social Cognitive and Affective Neuroscience |
| **DOI** | https://doi.org/10.1093/scan/nsae008 |

> [!abstract] Resumo
> Rastreando 103 adolescentes por múltiplos scans fMRI, hiper-responsividade pré-puberal no vmPFC, mPFC e PCC **prediu maior uso de redes sociais semelhante a vício dois anos depois**. vmPFC mostrou 358 voxels de mudança significativa, mPFC 393 voxels. Diminuição da responsividade do vmPFC ao longo da puberdade prediu uso aditivo elevado, que então prediu sintomas depressivos — especificamente em meninas.

---

## 11. Mudanças Estruturais Cerebrais e Uso de Redes Sociais

### REF-38 — Excess Social Media Use is Associated with Amygdala-Striatal but Not Prefrontal Morphology

| Campo | Valor |
|-------|-------|
| **Autores** | Qinghua He, Ofir Turel, Antoine Bechara |
| **Ano** | 2017 |
| **Journal** | Psychiatry Research: Neuroimaging |
| **URL** | https://www.sciencedirect.com/science/article/abs/pii/S0925492717302159 |

> [!abstract] Resumo
> Em usuários não-clínicos de redes sociais, uso excessivo correlacionou com **matéria cinzenta reduzida na amígdala bilateral e NAcc ventral direito**. Scores de vício inversamente correlacionados com volume do NAcc direito. O córtex pré-frontal (sede do controle inibitório) não foi afetado significativamente, sugerindo que em uso excessivo sub-clínico, o sistema de recompensa é comprometido estruturalmente antes dos sistemas de controle inibitório.

---

### REF-39 — Structural Gray Matter Differences in Problematic Usage of the Internet: Meta-Analysis

| Campo | Valor |
|-------|-------|
| **Ano** | 2021 |
| **Journal** | Molecular Psychiatry (Nature) |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC9054652/ |

> [!abstract] Resumo
> Meta-análise de mudanças de matéria cinzenta em uso problemático de internet. Encontrou matéria cinzenta reduzida no **OFC, ACC, DLPFC esquerdo** e aumentada no **putâmen e NAcc direito**. O padrão espelha de perto mudanças cerebrais estruturais vistas em transtornos por uso de substâncias, suportando vício em internet/redes sociais como vício comportamental genuíno com substrato neurológico.

---

### REF-40 — Systematic Review of Structural and Functional MRI of Social Networking Site Use

| Campo | Valor |
|-------|-------|
| **Autores** | Michael Wadsley, Niklas Ihssen |
| **Ano** | 2023 |
| **Journal** | Brain Sciences (MDPI) |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC10216498/ |

> [!abstract] Resumo
> Síntese meta-nível de 28 estudos de neuroimagem (9 MRI estrutural, 6 resting-state fMRI, 13 task-based fMRI). Identifica três sistemas neurais centrais: rede de recompensa (estriato, VTA, NAcc), rede de mentalização (mPFC, TPJ) e rede auto-referencial (precuneus, PCC). A convergência dos três sistemas em tarefas de redes sociais explica por que o conteúdo parece profundamente relevante e difícil de desengajar.

---

## 12. Revisões Gerais — Neurociência do Vício em Redes Sociais

### REF-41 — Neurobiologic Advances from the Brain Disease Model of Addiction

| Campo | Valor |
|-------|-------|
| **Autores** | Nora D. Volkow, George F. Koob, A. Thomas McLellan |
| **Ano** | 2016 |
| **Journal** | New England Journal of Medicine |
| **DOI** | https://doi.org/10.1056/NEJMra1511480 |
| **PubMed** | https://pubmed.ncbi.nlm.nih.gov/26816013/ |

> [!abstract] Resumo
> Revisão NEJM que é a base científica do modelo de doença cerebral do vício. Detalha o ciclo de vício de três estágios — binge/intoxicação, retirada/afeto negativo, preocupação/antecipação — e seus circuitos cerebrais correspondentes: gânglios basais (recompensa), amígdala estendida (estresse/retirada) e PFC (controle executivo). Todos os três estágios foram documentados em vícios comportamentais incluindo uso de redes sociais.

---

### REF-42 — Social Media Algorithms and Teen Addiction: Neurophysiological Impact and Ethical Considerations

| Campo | Valor |
|-------|-------|
| **Autores** | Debasmita De et al. |
| **Ano** | 2025 |
| **Journal** | Cureus |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC11804976/ |

> [!abstract] Resumo
> Revisão interdisciplinar ligando escolhas de design algorítmico (entrega variável de recompensa, personalização, scroll infinito) a vias de vício neurofisiológico em adolescentes. Sistemas de IA de plataformas que fornecem continuamente conteúdo levemente novo, mas familiar, exploram mecanismos de RPE enquanto evitam habituação — um cronograma quase ótimo para liberação sustentada de dopamina. Documenta reduções de densidade de matéria cinzenta pré-frontal em usuários pesados.

---

### REF-43 — Neurobiological Risk Factors for Problematic Social Media Use: Narrative Review

| Campo | Valor |
|-------|-------|
| **Ano** | 2023 |
| **Journal** | Frontiers in Psychiatry |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC10251362/ |

> [!abstract] Resumo
> Revisão narrativa sistemática de fatores de risco neurobiológicos específicos para uso problemático de redes sociais. Identifica hipersensibilidade de recompensa, matéria cinzenta reduzida em regiões relacionadas a recompensa, e impulsividade elevada como biomarcadores convergentes. Contribuições dopaminérgicas e serotonérgicas revisadas; adolescência destacada como janela crítica de vulnerabilidade.

---

### REF-44 — Dopamine-Scrolling: A Modern Public Health Challenge

| Campo | Valor |
|-------|-------|
| **Autores** | BT Sharpe, RA Spooner |
| **Ano** | 2025 |
| **Journal** | Perspectives in Public Health |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC12322333/ |

> [!abstract] Resumo
> Caracterização formal do "dopamine-scrolling" como distinto de doom-scrolling e IAD. Descreve liberação de dopamina VTA–NAcc em cronogramas de recompensa variável criados por scroll infinito e autoplay, com mais de 1 bilhão de pessoas com média de 3+ horas diárias de scrolling em redes sociais.

---

### REF-45 — The Addictive Potential of Social Media, Explained (Stanford Medicine)

| Campo | Valor |
|-------|-------|
| **Autores** | Anna Lembke, MD (Stanford Addiction Medicine) |
| **Ano** | 2021 |
| **URL** | https://med.stanford.edu/news/insights/2021/10/addictive-potential-of-social-media-explained.html |

> [!abstract] Resumo
> Declaração pública de especialista acadêmica (autora de *Dopamine Nation*) descrevendo o **estado de déficit de dopamina basal** criado pelo engajamento crônico em redes sociais, o papel da novidade personalizada por IA em derrotar a habituação, e o smartphone como mecanismo de entrega de "dopamina digital". Citável como declaração de especialista acadêmica de acesso público.

---

### REF-46 — Demystifying Brain Rot in the Digital Era: A Review

| Campo | Valor |
|-------|-------|
| **Autores** | Ahmed Mohamed Fahmy Yousef et al. |
| **Ano** | 2025 |
| **Journal** | Brain Sciences (MDPI) |
| **PMC** | https://pmc.ncbi.nlm.nih.gov/articles/PMC11939997/ |

> [!abstract] Resumo
> Revisão científica de "brain rot" (Word of the Year do Oxford 2024). Sintetiza evidência neurológica de que conteúdo short-form excessivo degrada consolidação de memória, atenção sustentada, flexibilidade de resolução de problemas e função executiva via superestimulação dopaminérgica crônica. Cita meta-análise de 71 estudos (~100.000 participantes, Psychological Bulletin). Insight mecanístico chave: é a **troca rápida de conteúdo** — não o tempo total — que é a variável crítica na degradação atencional.

---

## 13. Atlases Neurológicos para Definição de ROIs

> [!note]
> Para definir ROIs no espaço MNI (saída padrão do TRIBE v2), usar os seguintes atlases:

| Atlas | Cobertura | Uso | Acesso |
|-------|-----------|-----|--------|
| **Harvard-Oxford Atlas** (FSL) | Regiões corticais + subcorticais probabilísticas | OFC, ACC, ínsula, amígdala, putâmen, caudado, NAcc | https://fsl.fmrib.ox.ac.uk/fsl/fslwiki/Atlases |
| **FreeSurfer aparc (Desikan-Killiany)** | Parcelação cortical completa em superfície nativa | dlPFC (rostral middle frontal), vmPFC (medial orbitofrontal), ACC, ínsula | https://surfer.nmr.mgh.harvard.edu/ |
| **FreeSurfer Subcortical (aseg)** | Segmentação de volume subcortical | NAcc, caudado, putâmen, amígdala, hipocampo como labels individuais | https://surfer.nmr.mgh.harvard.edu/ |
| **MNI152** | Espaço de referência universal | Todas estruturas subcorticais; coordenadas de pico de meta-análises | Via FSL/SPM |

**Coordenadas MNI de referência para ROIs principais** (baseadas em meta-análises):

| ROI | Coordenadas MNI |
|-----|----------------|
| NAcc | ±10, 12, −8 |
| VTA | 0, −16, −12 |
| Amígdala | ±24, −4, −18 |
| Ínsula anterior | ±35, 10, 0 |
| OFC medial | 0, 44, −18 |

**Tutorial prático:** [Andy's Brain Book — ROI Analysis](https://andysbrainbook.readthedocs.io/en/latest/fMRI_Short_Course/fMRI_09_ROIAnalysis.html)

---

## 14. Tabela: Pesos de ROI para o Score de Reward

Baseado na literatura consolidada acima, hierarquia sugerida para o sistema de scoring:

| ROI | Componente de Reward | Peso Relativo Sugerido | Refs Chave |
|-----|---------------------|----------------------|------------|
| **NAcc / Estriado Ventral** | Incentive salience (wanting), RPE dopaminérgico, antecipação de recompensa | **Alto (primário)** | [[#REF-03]], [[#REF-05]], [[#REF-06]], [[#REF-19]], [[#REF-22]] |
| **VTA / SN** | Fonte de dopamina; bursts de novidade/saliência | **Alto** | [[#REF-05]], [[#REF-07]], [[#REF-08]] |
| **OFC (medial)** | Codificação de valor subjetivo; magnitude de pleasantness | **Alto** | [[#REF-10]], [[#REF-11]], [[#REF-12]] |
| **vmPFC** | Valor subjetivo domain-general; falha de autocontrole | **Alto** | [[#REF-12]], [[#REF-13]] |
| **Ínsula (anterior)** | Craving, urgência interoceptiva, reatividade a cue | **Médio-Alto** | [[#REF-16]], [[#REF-17]] |
| **Amígdala** | Saliência emocional, formação de associação estímulo-recompensa | **Médio** | [[#REF-01]], [[#REF-14]], [[#REF-15]] |
| **ACC (dorsal)** | Conflito motivacional, captura atencional por conteúdo | **Médio** | [[#REF-18]], [[#REF-12]] |
| **dlPFC** | Controle inibitório top-down **(peso invertido: menor = mais engajamento aditivo)** | **Médio (invertido)** | [[#REF-12]], [[#REF-13]] |
| **Pallidum Ventral** | Amplificação hedônica; intensidade de prazer | **Médio** | [[#REF-20]], [[#REF-19]] |
| **FFA / Giro Fusiforme** | Saliência visual-social; recompensa de faces | **Baixo-Médio** | — |
| **V1–V4, MT+** | Codificação visual precoce; modulada por recompensa via feedback top-down | **Baixo (modificador)** | [[#REF-02]] |

### Subscales recomendadas (baseadas em Berridge [[#REF-19]] / [[#REF-20]])

```
Score_WANTING  = w1*NAcc + w2*VTA + w3*Estriato_Ventral + w4*Insula
Score_LIKING   = w5*NAcc_shell + w6*OFC_medial + w7*vmPFC + w8*Pallidum_Ventral
Score_CRAVING  = w9*Insula_anterior + w10*ACC_dorsal + (-w11*dlPFC)
Score_SOCIAL   = w12*FFA + w13*mPFC + w14*TPJ

Score_TOTAL    = α*WANTING + β*LIKING + γ*CRAVING + δ*SOCIAL
```

> [!warning] Calibração necessária
> Os pesos (w1..w14, α..δ) precisam de calibração empírica com dados de ground truth — ex: métricas de engajamento real como tempo de visualização, taxa de replay, shares. Os valores de Hedges' g do [[#REF-03]] podem servir como ponto de partida.

---

---

## 15. Livros de Referência

Organizados em três tiers por credencial do autor e relevância científica.

---

### TIER 1 — Por Neurocientistas / Clínicos (Maior Credibilidade Acadêmica)

---

#### BOOK-01 — *Dopamine Nation: Finding Balance in the Age of Indulgence*

| Campo | Valor |
|-------|-------|
| **Autor** | Anna Lembke, MD |
| **Credencial** | Professora de Psiquiatria, Stanford; Chefe do Stanford Addiction Medicine Dual Diagnosis Clinic |
| **Ano** | 2021 |
| **Archive.org** | https://archive.org/details/dopamine-nation-by-anna-lembke-pdf |
| **Site da autora** | https://www.annalembke.com/dopamine-nation |
| **Stanford Medicine** | https://med.stanford.edu/news/insights/2021/10/addictive-potential-of-social-media-explained.html |

> [!abstract] Resumo
> A superestimulação dopaminérgica moderna (smartphones, redes sociais, pornografia, comida industrializada) drive dopamina abaixo do baseline criando um **estado crônico de déficit** e comportamento compulsivo de busca. O smartphone é descrito como "uma agulha hipodérmica moderna entregando dopamina digital 24/7." Partes I e II cobrem a neurociência da dopamina, o balanço dor/prazer e o modelo de processo oponente.

> [!tip] Capítulos mais relevantes para o Flicker
> Parts I e II — neurociência do equilíbrio dopamínico; modelo de processo oponente de Solomon & Corbit (prazer → tolerância → déficit basal → craving).

---

#### BOOK-02 — *Behave: The Biology of Humans at Our Best and Worst*

| Campo | Valor |
|-------|-------|
| **Autor** | Robert Sapolsky |
| **Credencial** | Professor de Biologia e Neurologia, Stanford; MacArthur "Genius" Fellow |
| **Ano** | 2017 |
| **Archive.org** | https://archive.org/details/BehaveTheBiologyOfHumansAtOurBestAndWorst_201812 |
| **PDF completo** | https://static1.squarespace.com/static/6032762e67a0aa2fe9c91b47/t/607f4a6d2430e34daec91d0b/1618954861420/BEHAVE+PROJECT+final.pdf |

> [!abstract] Resumo
> Capítulo 2 ("One Second Before") fornece a explicação moderna mais citada de **dopamina como sinal de antecipação/incerteza** — não prazer. Neurônios dopaminérgicos disparam mais a 50% de probabilidade de recompensa que a 100%. As redes sociais (likes imprevisíveis, notificações variáveis) criam exatamente essa condição. O livro cobre VTA, NAcc, amígdala, estriado e ACC.

> [!important] Achado-chave para o Flicker
> Dopamina máxima ocorre em 50% de probabilidade de recompensa — o ponto exato onde o algoritmo de redes sociais opera. Fundamentação científica para por que variabilidade de feedback = máxima ativação dopaminérgica.

---

#### BOOK-03 — *Pleasures of the Brain* (volume acadêmico)

| Campo | Valor |
|-------|-------|
| **Autores** | Kent C. Berridge & Morten L. Kringelbach (eds.) |
| **Credencial** | Berridge: James Olds Distinguished Prof., U. Michigan (criador da teoria wanting/liking). Kringelbach: Senior Research Fellow, Oxford |
| **Ano** | 2010 |
| **Editora** | Oxford University Press |
| **Archive.org** | https://archive.org/details/isbn_9780195331028 |
| **PDF capítulo** | https://www.kringelbach.org/papers/SR_Kringelbach2010.pdf |

> [!abstract] Resumo
> Volume acadêmico com a teoria completa de hedonic hotspots: "wanting" (incentive salience, dopamina) e "liking" (impacto hedônico, opioides) são sistemas neuralmente dissociáveis. Dopamina conduz wanting compulsivo mesmo sem prazer correspondente — o mecanismo central do vício e, por extensão, do uso compulsivo de redes sociais. Cobre NAcc shell, dopamina mesolímbica, pallidum ventral.

---

#### BOOK-04 — *The Pleasure Center: Trust Your Animal Instincts*

| Campo | Valor |
|-------|-------|
| **Autor** | Morten L. Kringelbach |
| **Credencial** | Senior Research Fellow, Oxford; Professor, Aarhus University |
| **Ano** | 2008 |
| **Editora** | Oxford University Press |
| **Google Books** | https://books.google.com/books/about/The_Pleasure_Center.html?id=rCRnDAAAQBAJ |
| **OUP preview** | https://global.oup.com/academic/product/the-pleasure-center-9780195322859 |

> [!abstract] Resumo
> 11 capítulos cobrindo a tríade wanting/liking/learning, funções da dopamina, vício em drogas (wanting sem liking) e doenças mentais. Acessível ao não-especialista mas com rigor acadêmico. Descreve dopamina como "um dos principais químicos que auxiliam a sinalização neural" no OFC e NAcc.

---

#### BOOK-05 — *The Craving Mind: From Cigarettes to Smartphones to Love*

| Campo | Valor |
|-------|-------|
| **Autor** | Judson Brewer, MD, PhD |
| **Credencial** | Associate Professor of Psychiatry, Brown University; Director of Research, Brown Mindfulness Center |
| **Ano** | 2017 |
| **Editora** | Yale University Press |
| **Archive.org** | https://archive.org/details/cravingmindfromc0000brew |
| **Site do autor** | https://drjud.com/book/ |

> [!abstract] Resumo
> Loops de hábito e craving (trigger → comportamento → recompensa) são conduzidos por aprendizado por reforço dopaminérgico. **Smartphones e redes sociais são examinados explicitamente** como habit-forming pelos mesmos circuitos neurais que o vício em substâncias. Mindfulness interrompe esses loops desacoplando wanting de comportamento. Cobre DMN (default mode network) e craving.

---

### TIER 2 — Pesquisadores com Credenciais Empíricas Sólidas

---

#### BOOK-06 — *Irresistible: The Rise of Addictive Technology and the Business of Keeping Us Hooked*

| Campo | Valor |
|-------|-------|
| **Autor** | Adam Alter |
| **Credencial** | Associate Professor of Marketing & Psychology, NYU Stern; PhD Princeton |
| **Ano** | 2017 |
| **Archive.org** | https://archive.org/details/irresistiblerise0000alte |
| **NYU Stern** | https://www.stern.nyu.edu/experience-stern/faculty-research/alter-irresistible |

> [!abstract] Resumo
> Vício comportamental (telas, redes sociais, games) segue a mesma arquitetura neurológica e comportamental do vício em substâncias. Identifica seis ingredientes que plataformas usam para engenheirar vício: **objetivos convincentes, feedback positivo imprevisível** (variable reward), senso de progresso, tarefas progressivamente mais difíceis, tensões sociais irresolvidas, e experiências sociais que deixam pessoas incompletas. Parte 2 é a mais diretamente relevante.

> [!tip] Perspectiva inversa útil
> Este livro é o manual de design que as plataformas são acusadas de seguir. Capítulo 5 ("Variable Reward") cobre diretamente dopamina e reforço imprevisível — Skinner aplicado ao design de produto.

---

#### BOOK-07 — *The Shallows: What the Internet Is Doing to Our Brains*

| Campo | Valor |
|-------|-------|
| **Autor** | Nicholas Carr |
| **Ano** | 2010 |
| **Prêmio** | Finalista Pulitzer Prize em Non-Fiction (2011) |
| **Archive.org (texto completo)** | https://archive.org/stream/the-shallows/The%20Shallows_djvu.txt |
| **Archive.org** | https://archive.org/details/shallowswhatinte0000carr_r4d5 |

> [!abstract] Resumo
> A internet recabeia vias neurais via neuroplasticidade, erodindo leitura profunda, concentração sustentada e memória de trabalho. Hiperlinks e reforço intermitente treinam o cérebro para processamento raso e distraído. Baseado na neurociência de Maryanne Wolf (leitura) e Michael Merzenich (neuroplasticidade). Capítulos 2, 6 e 7 são os mais relevantes para sistemas de atenção/recompensa.

---

#### BOOK-08 — *iGen: Why Today's Super-Connected Kids Are Growing Up Less Rebellious, More Tolerant, Less Happy*

| Campo | Valor |
|-------|-------|
| **Autor** | Jean Twenge, PhD |
| **Credencial** | Professora de Psicologia, San Diego State University; pesquisa baseada em 11 milhões de jovens |
| **Ano** | 2017 |
| **Archive.org** | https://archive.org/details/igenwhytodayssup0000twen_o7f8 |

> [!abstract] Resumo
> A geração iPhone (nascidos após 1995) mostra aumentos sem precedentes em ansiedade, depressão e solidão correlacionados com adoção de smartphone e redes sociais. Abordagem empírica/epidemiológica (não primariamente neurobiológica). O capítulo sobre sono liga diretamente o tempo de tela à disrupção dopaminérgica dos ritmos circadianos.

---

### TIER 3 — Obras Fundacionais / Clássicas

---

#### BOOK-09 — *Science and Human Behavior*

| Campo | Valor |
|-------|-------|
| **Autor** | B.F. Skinner |
| **Ano** | 1953 |
| **Archive.org** | https://archive.org/details/sciencehumanbeha0000skin_p4g5 |
| **PDF gratuito oficial** | https://www.bfskinner.org/newtestsite/wp-content/uploads/2014/02/ScienceHumanBehavior.pdf |

> [!abstract] Resumo
> A fonte primária do conceito de **variable-ratio schedules** (capítulos 6-7). Cronogramas de reforço variável produzem as taxas mais altas e persistentes de comportamento — o fundamento comportamental de por que slot machines e notificações de redes sociais são tão compulsivos. Toda discussão de "efeito slot machine" em vício digital remonta a este livro.

---

#### BOOK-10 — *Hooked: How to Build Habit-Forming Products*

| Campo | Valor |
|-------|-------|
| **Autor** | Nir Eyal |
| **Ano** | 2014 |
| **Archive.org** | https://archive.org/details/hookedhowtobuild0000eyal |
| **Site do autor** | https://www.nirandfar.com/hooked/ |

> [!abstract] Resumo
> **Perspectiva do design de produto** — o manual que plataformas de redes sociais são acusadas de seguir. O "Hook Model" é um loop de quatro fases: trigger → ação → **recompensa variável** → investimento. Capítulo 5 ("Variable Reward") é explicitamente baseado no Skinner de Berridge e no modelo de Schultz. Útil como documento de intenção de design.

> [!note]
> Este é o livro da perspectiva "o que as plataformas fazem de propósito" — contraposição direta aos estudos fMRI que mostram o que isso faz ao cérebro.

---

### Recursos Acadêmicos Gratuitos

---

#### TEXTBOOK-01 — *Introduction to Behavioral Neuroscience* (OpenStax, 2024)

| Campo | Valor |
|-------|-------|
| **Editora** | OpenStax (Rice University) — **totalmente gratuito, open access** |
| **Ano** | 2024 |
| **Capítulo direto** | https://openstax.org/books/introduction-behavioral-neuroscience/pages/14-3-neural-circuitry-of-drug-reward |
| **Índice completo** | https://openstax.org/books/introduction-behavioral-neuroscience/pages/index |
| **LibreTexts** | https://socialsci.libretexts.org/Bookshelves/Psychology/Biological_Psychology/Behavioral_Neuroscience_(OpenStax) |

> [!abstract] Resumo
> Capítulo 14.3: "Neural Circuitry of Drug Reward" — cobre via dopaminérgica mesolímbica, VTA, NAcc e anatomia do circuito de recompensa de forma completa e gratuita. **O melhor ponto de partida gratuito** para a base neuroanatômica do projeto.

---

#### TEXTBOOK-02 — *The Neuroscience of Drug Reward and Addiction* (Volkow et al., 2019)

| Campo | Valor |
|-------|-------|
| **Autores** | Nora D. Volkow et al. (NIDA) |
| **Journal** | Physiological Reviews |
| **PDF gratuito** | https://www.orienta.univpm.it/wp-content/uploads/2024/02/volkow-et-al-2019-the-neuroscience-of-drug-reward-and-addiction.pdf |

> [!abstract] Resumo
> Review científica de alto nível da Diretora do NIDA (National Institute on Drug Abuse). Cobre vias dopaminérgicas, VTA, NAcc, e neurobiologia do vício de forma academicamente rigorosa. Volkow não tem livro standalone — este é o substituto.

---

#### TEXTBOOK-03 — Berridge Lab Papers (Open Access)

| Recurso | URL |
|---------|-----|
| "The debate over dopamine's role in reward" (2007) | https://sites.lsa.umich.edu/berridge-lab/wp-content/uploads/sites/743/2019/10/Berridge-2007-Debate-over-dopamine-incentive-salience-Psychopharmacology.pdf |
| "Liking, wanting, and the incentive-sensitization theory" (PMC) | https://pmc.ncbi.nlm.nih.gov/articles/PMC5171207/ |
| Berridge Lab overview | https://sites.lsa.umich.edu/berridge-lab/research-overview/neuroscience-of-linking-and-wanting/ |

---

#### TEXTBOOK-04 — MIT OpenCourseWare — Dopamine and Reward Systems

| Campo | Valor |
|-------|-------|
| **Curso** | Introduction to Psychology (9.00SC) |
| **URL** | https://ocw.mit.edu/courses/9-00sc-introduction-to-psychology-fall-2011/resources/dopamine-and-reward-systems/ |

---

### Tabela Resumo de Livros

| Livro | Autor | Ano | Archive.org | Outro Acesso Gratuito | Tier |
|-------|-------|-----|-------------|----------------------|------|
| Dopamine Nation | Lembke | 2021 | Sim (empréstimo) | Excerpt no site da autora | 1 |
| Behave | Sapolsky | 2017 | Sim (empréstimo) | PDF completo disponível | 1 |
| Pleasures of the Brain | Berridge & Kringelbach | 2010 | Sim | PDFs de capítulos (kringelbach.org) | 1 |
| The Pleasure Center | Kringelbach | 2008 | Não | Google Books preview, OUP | 1 |
| The Craving Mind | Brewer | 2017 | Sim (empréstimo) | Site do autor | 1 |
| Irresistible | Alter | 2017 | Sim (empréstimo) | NYU Stern page | 2 |
| The Shallows | Carr | 2010 | Sim (texto completo) | nicholascarr.com | 2 |
| iGen | Twenge | 2017 | Sim (empréstimo) | — | 2 |
| Science and Human Behavior | Skinner | 1953 | Sim (texto completo) | **PDF oficial gratuito** (bfskinner.org) | 3 |
| Hooked | Eyal | 2014 | Sim (empréstimo) | nirandfar.com | 3 |
| Intro to Behavioral Neuroscience | OpenStax | 2024 | N/A | **100% gratuito** (openstax.org) | Textbook |

---

*Última atualização: 2026-04-01 | Projeto: [[Flicker]]*

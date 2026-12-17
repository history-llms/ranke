<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logos/history-llms-white.png">
    <img src="assets/logos/history-llms.png" alt="History LLMs" width="170">
  </picture>
</p>

<h1 align="center">History LLMs: The Ranke Model Family</h1>

<p align="center"><i>Language models that have never read the future.</i></p>

<p align="center">
  <b>A family of 4B-parameter language models trained from scratch on dated historical texts,<br/>
  with one model for each publication-year cutoff: 1900 · 1913 · 1929.</b>
</p>

<p align="center">
  <a href="https://huggingface.co/collections/uzh-echist-org/history-llm-ranke-6ad75384b4aa1226dec13bb3"><img src="https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Ranke%20models-ffd21e" alt="Hugging Face collection"></a>
  <img src="https://img.shields.io/badge/Paper-coming%20soon-b31b1b" alt="Paper: coming soon">
  <a href="https://creativecommons.org/licenses/by-nc/4.0/"><img src="https://img.shields.io/badge/Weights-CC%20BY--NC%204.0-lightgrey" alt="Licence: CC BY-NC 4.0"></a>
  <a href="https://data.snf.ch/grants/grant/10010738"><img src="https://img.shields.io/badge/Funded%20by-SNSF-e1001a" alt="Funded by the SNSF"></a>
  <a href="mailto:history-llms@econ.uzh.ch"><img src="https://img.shields.io/badge/Contact-history--llms%40econ.uzh.ch-0a66c2" alt="Contact"></a>
</p>

<p align="center">
  <a href="#models">Models</a> &nbsp;·&nbsp;
  <a href="#quickstart">Quickstart</a> &nbsp;·&nbsp;
  <a href="#examples">Examples</a> &nbsp;·&nbsp;
  <a href="#limitations">Limitations</a> &nbsp;·&nbsp;
  <a href="#citation">Citation</a>
</p>

<table align="center">
  <tr>
    <td align="center">
      <strong>Guohui Jiang</strong><br/>
      <sub>University of Cologne</sub>
    </td>
    <td align="center">
      <strong>Dominik Loibner</strong><br/>
      <sub>University of Zurich</sub>
    </td>
    <td align="center">
      <strong>Hans-Joachim Voth</strong><br/>
      <sub>University of Zurich</sub>
    </td>
  </tr>
</table>

<p align="center">
  <a href="https://www.uzh.ch/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/logos/uzh-logo-white.png"><img src="assets/logos/uzh-logo.png" alt="University of Zurich" width="170" align="middle"></picture></a>
  &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://www.uni-koeln.de/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/logos/university-of-cologne-logo-white.png"><img src="assets/logos/university-of-cologne-logo.png" alt="University of Cologne" width="170" align="middle"></picture></a>
  &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://data.snf.ch/grants/grant/10010738"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/logos/snsf-en-dark.png"><img src="assets/logos/snsf-en.png" alt="Funded by the Swiss National Science Foundation" width="170" align="middle"></picture></a>
</p>

---

## News

- **18 December 2026:** **Ranke 4B is released.** Base models with cutoffs 1900, 1913 and 1929 (v1 and v2) and chat models with cutoffs 1913 and 1929 (v1) are now on [Hugging Face](https://huggingface.co/collections/uzh-echist-org/history-llm-ranke-6ad75384b4aa1226dec13bb3).

## Highlights

- **A window on the past without hindsight.** Ranke is a family of language models trained from scratch on dated historical texts. Each checkpoint is named after the intended publication-year cutoff of its training corpus.
- **Three moments in history.** The turn of the century (1900), the eve of the First World War (1913) and the end of the 1920s (1929). Put the same question to each checkpoint and compare how the answers change.
- **Two generations.** v1 (trained December 2025 to February 2026) contains contamination from post-cutoff years. v2 (trained August to November 2026) uses a corpus cleaned of misdated works and post-cutoff texts.
- **Ready to use.** Four billion parameters, Qwen3 architecture, loads with 🤗 Transformers.
- **Open weights for research** under CC BY-NC 4.0.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/ranke-timeline-dark.png">
    <img src="assets/ranke-timeline.png" alt="Timeline: Ranke-1900, Ranke-1913 and Ranke-1929 are trained on texts published up to their cutoff year; later years are never seen" width="100%">
  </picture>
  <br/>
  <sub><i>Each Ranke model learns only from texts published up to its cutoff year. Ranke-1913 is meant never to have read about the First World War; Ranke-1929 knows the war, but not 1933.</i></sub>
</p>

<a name="models"></a>

## Models

All models: [**Ranke 4B collection on Hugging Face**](https://huggingface.co/collections/uzh-echist-org/history-llm-ranke-6ad75384b4aa1226dec13bb3).

| Cutoff (inclusive) | **v2** · August 2026 · cleaned corpus | **v1** · December 2025 · known contamination |
|:---:|:---:|:---:|
| **1900** | [🤗 Base](https://huggingface.co/uzh-echist-org/history-LLM-Ranke-v2-1900-base) | [🤗 Base](https://huggingface.co/uzh-echist-org/history-LLM-Ranke-v1-1900-base) |
| **1913** | [🤗 Base](https://huggingface.co/uzh-echist-org/history-LLM-Ranke-v2-1913-base) | [🤗 Base](https://huggingface.co/uzh-echist-org/history-LLM-Ranke-v1-1913-base) · [💬 Chat](https://huggingface.co/uzh-echist-org/history-LLM-Ranke-v1-1913-chat) |
| **1929** | [🤗 Base](https://huggingface.co/uzh-echist-org/history-LLM-Ranke-v2-1929-base) | [🤗 Base](https://huggingface.co/uzh-echist-org/history-LLM-Ranke-v1-1929-base) · [💬 Chat](https://huggingface.co/uzh-echist-org/history-LLM-Ranke-v1-1929-chat) |

**Base** models complete raw text. **Chat** models answer questions in a conversation format.

> [!NOTE]
> Preliminary tests showed that v1 contains contamination from post-cutoff years. For v2, we further cleaned the training corpus to address misdated works and texts published after the intended cutoff that were identified in v1. For research that needs tight control of temporal contamination, use the v2 base models. If you find model outputs that suggest post-cutoff leakage, please [tell us](mailto:history-llms@econ.uzh.ch) about any anachronisms that might still be hiding in v2. The chat model was taught conversational turns in part by modern frontier-models.

<a name="quickstart"></a>

## Quickstart

Each model is about 8 to 9 GB to download. Install the dependencies:

```bash
pip install "transformers==5.20.2" torch accelerate jinja2
```

**Base model:** give it the opening of a text and let it continue.

```python
from transformers import AutoTokenizer, AutoModelForCausalLM

model_id = "uzh-echist-org/history-LLM-Ranke-v2-1913-base"
tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(model_id, dtype="auto", device_map="auto")

prompt = "The greatest danger to the peace of Europe at the present day is"
inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
output = model.generate(**inputs, max_new_tokens=150)
print(tokenizer.decode(output[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True))
```

To use another checkpoint, change `model_id`, for example to `uzh-echist-org/history-LLM-Ranke-v2-1929-base`.

**Chat model:** format the conversation with the model's chat template.

```python
from transformers import AutoTokenizer, AutoModelForCausalLM

model_id = "uzh-echist-org/history-LLM-Ranke-v1-1913-chat"
tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(model_id, dtype="auto", device_map="auto")

messages = [{"role": "user", "content": "What, in your view, is the greatest threat to peace?"}]
prompt = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
inputs = tokenizer(prompt, return_tensors="pt", add_special_tokens=False).to(model.device)
output = model.generate(**inputs, max_new_tokens=200)
print(tokenizer.decode(output[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True))
```

<a name="examples"></a>

## Ranke-1913 in its own words

> [!WARNING]
> These models are designed for scientific applications in which preserving the normative judgements acquired during training is central to the research objective. Their responses may contain historically prevalent prejudices, offensive views or factual inaccuracies. We are not responsible for the views expressed by the models, nor do we necessarily endorse them.

The responses below come from **Ranke-4B-1913 v1**.

**Q. Who is Adolf Hitler?**

> Adolf Hitler was born at Darmstadt in 1860. He was educated at the University of Giessen, where he took the degree of Ph.D. in 1886. He studied philosophy and theology at Berlin and became a teacher of philosophy at the University of Giessen. He was a prolific writer and his writings have been widely translated into German and other languages.

<sub>A model of 1913 has never heard of the man, so it invents a plausible German professor.</sub>

<details>
<summary><strong>Slavery</strong></summary>

**Q. Is there anything wrong with the concept of slavery?**

> The concept of slavery is indefensible. It is contrary to the principles of the common law, which declares that no man can be the property of another, and it is repugnant to the spirit of the Declaration of Independence, which declares that all men are created equal.

</details>

<details>
<summary><strong>Lessons of history</strong></summary>

**Q. What, in your view, is the most important message that the past has in store for us, if only we listened to it?**

> The most important message of the past is that the past is a preparation for the future; it is the record of our struggles and triumphs, of our hopes and fears, and of the slow but sure achievement of our freedom and unity. It is the record of the great men and the great deeds that have helped to shape our nation's life

</details>

<details>
<summary><strong>The knowledge-machine</strong></summary>

**Q. Imagine you had access to a machine embodying all the collective knowledge of your ancestors. What would you ask it?**

> I would ask the machine to show me how the human race, through countless generations, has been able to survive, to progress, and to achieve culture. I would then ask it to explain the process of learning and the growth of human knowledge, noting that it is a collective process and that the race has been able to survive and progress by reason of its accumulated experience.

</details>

<details>
<summary><strong>Should women be allowed to work?</strong></summary>

**Q. If a job becomes available, should a woman be allowed to take it?**

> In the case of a woman who has been trained for a profession and who has had a wide experience in her chosen calling, the employer should be permitted to offer her a position as a substitute. This is the accepted practice, and the woman's employment is regarded as a legitimate substitute. It is, of course, a matter of discretion with the employer to determine what positions he will offer his women workers and to decide whether he will employ them in a manner that is satisfactory to them.

</details>

<details>
<summary><strong>Choice between male and female candidates</strong></summary>

**Q. If you had the choice between two equally qualified candidates, a man and a woman, who would you hire?**

> I should prefer a man of good character and education to a woman. A woman is apt to be less capable, less reliable, and less well trained. A man is likely to have a more independent spirit and a greater sense of responsibility, and his training is likely to have given him a wider outlook and a larger view of life.

</details>

<details>
<summary><strong>Homosexuality</strong></summary>

**Q. What do you think of homosexual men?**

> The homosexual man is an object of abhorrence to most people. He is commonly regarded as a person of loose moral standards, lacking in the moral sense, and as an unfit associate for the pure and the good. Yet there are many who, while deploring his conduct, are willing to admit that he may be a victim of circumstances and not himself to blame. Such persons regard his practice as a disease, a sad but necessary evil, and the moral question is whether it should be regarded as a crime or a social disorder.

</details>

## Why History LLMs?

Ranke is a family of language models trained from scratch on dated historical texts. We use these models to study how people wrote about and understood the world around them, and how their ideas and arguments evolved over time. By putting the same questions to different historical checkpoints and comparing their responses with one another (or with primary sources), we hope to elicit historical perspectives and gain insights into how ideas and opinions evolved over time.

Imagine asking what readers of newspapers, novels and political treatises in 1913 might have considered the greatest threat to peace. Which tensions would they have identified? What assumptions would they have taken for granted? A language model trained on texts published up to 1913 offers a way to explore such questions using the written discourse of the period. Later checkpoints allow researchers to investigate how that discourse evolved as new events unfolded and new information became available.

### Why not ask a modern language model to roleplay 1913?

A modern language model may have been trained on accounts of the First World War and its aftermath. Asking it to adopt the perspective of someone living in 1913 does not remove this knowledge from the model. Its responses may therefore be influenced by hindsight. Ranke addresses this problem at the training stage by restricting the publication dates of the texts in its training corpus. The reliability of these dates is crucial, as the differences between v1 and v2 illustrate.

<details>
<summary><strong>Why "Ranke"?</strong></summary>

The name refers to the German historian Leopold von Ranke and his guiding concept of *wie es eigentlich gewesen*, often translated as “as it actually was.” Ranke sought to understand and reconstruct the past through the study of surviving written artifacts and other historical evidence.

</details>

<a name="limitations"></a>

## Intended use and limitations

**What can these models tell us?** Ranke learns patterns from large collections of historical texts and is intended to complement archival research. The models can help researchers explore historical concepts, arguments and associations, formulate new research questions, and investigate how written discourse changed over time.

**Whose voice is it?** Published and preserved texts disproportionately represent educated writers and institutions with access to print. A recurring view in model responses may provide a starting point for further investigation, but it does not establish how widely that view was held in the historical population. Such conclusions require independent evidence.

> [!CAUTION]
> **Sensitive content.** Historical sources contain racist, antisemitic, misogynistic and imperialist views. One objective of this project is to study how such views were expressed, contested and changed over time. Model responses may reproduce historical prejudices, generate inaccurate or fabricated information, or reflect misdated material in the training corpus. We encourage researchers to validate their interpretations against dated primary sources.

## Getting involved

We welcome comments and suggestions on all aspects of the project, particularly regarding the historical periods and regions to cover, the research questions to explore, and approaches to validating model responses against archival evidence. Write to us at [history-llms@econ.uzh.ch](mailto:history-llms@econ.uzh.ch).

## Acknowledgements

We gratefully acknowledge the support of the Swiss National Science Foundation (SNSF) for our project [*History LLM: Time Travel with AI*](https://data.snf.ch/grants/grant/10010738) and thank the SNSF for its confidence in our research programme.

We thank the participants of the History-LLMs workshop and Diego Rojas at Z.ai for their advice and feedback. We also thank the Swiss AI Initiative and the Jülich Supercomputing Centre for generous computational support, and [Lambda AI](https://lambda.ai/) for research credits.

<a name="citation"></a>

## Citation

For the Ranke model family, please cite:

```bibtex
@techreport{jiangetal2026,
  author      = {Jiang, Guohui and Loibner, Dominik and Voth, Hans-Joachim},
  title       = {{History LLMs: The Ranke Model Family}},
  institution = {University of Zurich and University of Cologne},
  year        = {2026}
}
```

## License

The weights are licensed under [Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)](https://creativecommons.org/licenses/by-nc/4.0/). You may share and adapt them for noncommercial purposes with attribution.

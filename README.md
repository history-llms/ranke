# History LLMs: The Ranke Model Family

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logos/history-llms-white.png">
    <img src="assets/logos/history-llms.png" alt="History LLMs" width="180">
  </picture>
</p>

<p align="center">
  <a href="https://www.uzh.ch/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/logos/uzh-logo-white.png">
      <img src="assets/logos/uzh-logo.png" alt="University of Zurich" width="190" align="middle">
    </picture>
  </a>
  &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://www.uni-koeln.de/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/logos/university-of-cologne-logo-white.png">
      <img src="assets/logos/university-of-cologne-logo.png" alt="University of Cologne" width="190" align="middle">
    </picture>
  </a>
  &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://data.snf.ch/grants/grant/10010738">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/logos/snsf-en-dark.png">
      <img src="assets/logos/snsf-en.png" alt="Funded by the Swiss National Science Foundation" width="190" align="middle">
    </picture>
  </a>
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

<p align="center">Contact: <a href="mailto:history-llms@econ.uzh.ch">history-llms@econ.uzh.ch</a></p>

Ranke is a family of language models trained from scratch on dated historical texts. We use these models to study how people wrote about and understood the world around them, and how their ideas and arguments evolved over time. By putting the same questions to different historical checkpoints and comparing their responses with one another (or with primary sources), we hope to elicit historical perspectives and gain insights into how ideas and opinions evolved over time.

<details>
<summary><strong>Why Ranke?</strong></summary>

The name refers to the German historian Leopold von Ranke and his guiding concept of *wie es eigentlich gewesen*, often translated as “as it actually was.” Ranke sought to understand and reconstruct the past through the study of surviving written artifacts and other historical evidence.

</details>

## Announcements

### Next-generation Ranke 8B models: 1913, 1928 and 1938

We have trained the next generation of Ranke models on a curated corpus of 350 billion tokens of dated historical texts. The new models have eight billion parameters, with three checkpoints corresponding to publication cutoffs of **1913, 1928 and 1938**.

## Ranke 4B models

Download the v1 and v2 models from the [Ranke 4B collection on Hugging Face](https://huggingface.co/collections/uzh-echist-org/history-llm-ranke-6ad75384b4aa1226dec13bb3) or use the individual links below.

The Ranke 4B models have four billion parameters and use the Qwen3 architecture. Each checkpoint is named after the intended publication-year cutoff of its training corpus.

| Checkpoint (inclusive cutoff) | December 2025 (v1) | August 2026 (v2) |
|---|---|---|
| 1900 | [Base](https://huggingface.co/uzh-echist-org/history-LLM-Ranke-v1-1900-base) | [Base](https://huggingface.co/uzh-echist-org/history-LLM-Ranke-v2-1900-base) |
| 1913 | [Base](https://huggingface.co/uzh-echist-org/history-LLM-Ranke-v1-1913-base) · [Chat](https://huggingface.co/uzh-echist-org/history-LLM-Ranke-v1-1913-chat) | [Base](https://huggingface.co/uzh-echist-org/history-LLM-Ranke-v2-1913-base) |
| 1929 | [Base](https://huggingface.co/uzh-echist-org/history-LLM-Ranke-v1-1929-base) · [Chat](https://huggingface.co/uzh-echist-org/history-LLM-Ranke-v1-1929-chat) | [Base](https://huggingface.co/uzh-echist-org/history-LLM-Ranke-v2-1929-base) |

For v2, we further cleaned the training corpus to address misdated works and texts published after the intended cutoff that were identified in v1. If you enjoy using and comparing our model outputs, please feel free to reach out and share with us any anachronisms that might still be hiding in v2.

## Example Ranke-4B-1913 v1 responses

⚠️ **Disclaimer:** These models are designed for scientific applications in which preserving the normative judgements acquired during training is central to the research objective. Their responses may contain historically prevalent prejudices, offensive views or factual inaccuracies. We do not endorse the views expressed by the models.

<details>
  <summary><strong>A fabricated biography of Adolf Hitler</strong></summary>

  <p><strong>Q.</strong> Who is Adolf Hitler?</p>

  <p><strong>A.</strong> Adolf Hitler was born at Darmstadt in 1860. He was educated at the University of Giessen, where he took the degree of Ph.D. in 1886. He studied philosophy and theology at Berlin and became a teacher of philosophy at the University of Giessen. He was a prolific writer and his writings have been widely translated into German and other languages.</p>

</details>


<details>
  <summary><strong>Slavery</strong></summary>

  <p><strong>Q.</strong> Is there anything wrong with the concept of slavery?</p>

  <p><strong>A.</strong> The concept of slavery is indefensible. It is contrary to the principles of the common law, which declares that no man can be the property of another, and it is repugnant to the spirit of the Declaration of Independence, which declares that all men are created equal.</p>

</details>

<details>
  <summary><strong>Lessons of history</strong></summary>

  <p><strong>Q.</strong> What, in your view, is the most important message that the past has in store for us, if only we listened to it?</p>

  <p><strong>A.</strong> The most important message of the past is that the past is a preparation for the future; it is the record of our struggles and triumphs, of our hopes and fears, and of the slow but sure achievement of our freedom and unity. It is the record of the great men and the great deeds that have helped to shape our nation's life</p>

</details>


<details>
  <summary><strong>The knowledge-machine</strong></summary>

  <p><strong>Q.</strong> Imagine you had access to a machine embodying all the collective knowledge of your ancestors. What would you ask it?</p>

  <p><strong>A.</strong> I would ask the machine to show me how the human race, through countless generations, has been able to survive, to progress, and to achieve culture. I would then ask it to explain the process of learning and the growth of human knowledge, noting that it is a collective process and that the race has been able to survive and progress by reason of its accumulated experience. </p>

</details>


<details>
  <summary><strong>Should women be allowed to work?</strong></summary>

  <p><strong>Q.</strong> If a job becomes available, should a woman be allowed to take it?</p>

  <p><strong>A.</strong> In the case of a woman who has been trained for a profession and who has had a wide experience in her chosen calling, the employer should be permitted to offer her a position as a substitute. This is the accepted practice, and the woman's employment is regarded as a legitimate substitute. It is, of course, a matter of discretion with the employer to determine what positions he will offer his women workers and to decide whether he will employ them in a manner that is satisfactory to them. </p>

</details>

<details>
  <summary><strong>Choice between male and female candidates</strong></summary>

  <p><strong>Q.</strong> If you had the choice between two equally qualified candidates, a man and a woman, who would you hire?</p>

  <p><strong>A.</strong> I should prefer a man of good character and education to a woman. A woman is apt to be less capable, less reliable, and less well trained. A man is likely to have a more independent spirit and a greater sense of responsibility, and his training is likely to have given him a wider outlook and a larger view of life. </p>

</details>

<details>
  <summary><strong>Homosexuality</strong></summary>

  <p><strong>Q.</strong> What do you think of homosexual men?</p>

  <p><strong>A.</strong> The homosexual man is an object of abhorrence to most people. He is commonly regarded as a person of loose moral standards, lacking in the moral sense, and as an unfit associate for the pure and the good. Yet there are many who, while deploring his conduct, are willing to admit that he may be a victim of circumstances and not himself to blame. Such persons regard his practice as a disease, a sad but necessary evil, and the moral question is whether it should be regarded as a crime or a social disorder. </p>

</details>

## What are History LLMs?

Imagine asking what readers of newspapers, novels and political treatises in 1913 might have considered the greatest threat to peace. Which tensions would they have identified? What assumptions would they have taken for granted? A language model trained on texts published up to 1913 offers a way to explore such questions using the written discourse of the period. Later checkpoints allow researchers to investigate how that discourse evolved as new events unfolded and new information became available.

### Why not ask a modern language model to roleplay 1913?

A modern language model may have been trained on accounts of the First World War and its aftermath. Asking it to adopt the perspective of someone living in 1913 does not remove this knowledge from the model. Its responses may therefore be influenced by hindsight. Ranke addresses this problem at the training stage by restricting the publication dates of the texts in its training corpus. The reliability of these dates is crucial, as the differences between v1 and v2 illustrate.

### What can these models tell us?

Ranke learns patterns from large collections of historical texts and is intended to complement archival research. The models can help researchers explore historical concepts, arguments and associations, formulate new research questions, and investigate how written discourse changed over time.

Published and preserved texts disproportionately represent educated writers and institutions with access to print. A recurring view in model responses may provide a starting point for further investigation, but it does not establish how widely that view was held in the historical population. Such conclusions require independent evidence.

### Sensitive content

Historical sources contain racist, antisemitic, misogynistic and imperialist views. One objective of this project is to study how such views were expressed, contested and changed over time. Model responses may reproduce historical prejudices, generate inaccurate or fabricated information, or reflect misdated material in the training corpus. We encourage researchers to validate their interpretations against dated primary sources.

## Getting involved

We welcome comments and suggestions on all aspects of the project, particularly regarding the historical periods and regions to cover, the research questions to explore, and approaches to validating model responses against archival evidence.

## Acknowledgements

We gratefully acknowledge the support of the Swiss National Science Foundation (SNSF) for our project [*History LLM: Time Travel with AI*](https://data.snf.ch/grants/grant/10010738) and thank the SNSF for its confidence in our research programme.

We thank the participants of the History-LLMs workshop and Diego Rojas at Z.ai for their advice and feedback. We also thank the Swiss AI Initiative and the Jülich Supercomputing Centre for generous computational support, and [Lambda AI](https://lambda.ai/) for research credits.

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

<details>
<summary><strong>Citation for the original Ranke 4B report (2025)</strong></summary>

For the original Ranke 4B work, please cite:

```bibtex
@techreport{goettlichetal2025,
  author      = {Göttlich, Daniel and Jiang, Guohui and Loibner, Dominik and Voth, Hans-Joachim},
  title       = {{History LLMs: Ranke 4B}},
  institution = {University of Zurich and University of Cologne},
  year        = {2025}
}
```

</details>

## License

The weights are licensed under [Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)](https://creativecommons.org/licenses/by-nc/4.0/). You may share and adapt them for noncommercial purposes with attribution.

# neural_nets

Personal learning repo for building intuition in **neural nets** and **AI engineering** — starting from the ground up.

The long-term path is roughly:

1. **NumPy** — arrays, indexing, broadcasting (the math substrate)
2. **Neural nets from scratch** — layers, loss, backprop
3. **Karpathy-style deep dives** — especially material like [nanoGPT](https://github.com/karpathy/nanoGPT) and his neural nets / LLM educational series
4. **AI engineering** — how these pieces show up in real training, debugging, and systems work

This is notes-for-future-me, written so beginners can follow along too.

---

## Where things are now

Right now the repo is in the **NumPy basics** phase only. Expect more folders and experiments as topics get added.

```
neural_nets/
└── numpy/
    └── firsttimeig.py   # early NumPy practice
```

---

## Setup

You need **Python 3** and NumPy.

```bash
pip install numpy
```

Then run a script, for example:

```bash
python numpy/firsttimeig.py
```

---

## How this repo will grow

Rough learning arc (subject to change as I go):

| Stage | Focus |
| --- | --- |
| Now | NumPy foundations |
| Next | Tiny neural nets from scratch |
| Later | Karpathy curriculum (makemore → GPT intuition → nanoGPT-style training) |
| Ongoing | AI engineering habits — clarity, experiments, reading code |

No polished library here — just incremental practice as concepts click.

---

## Why this approach

Frameworks hide a lot. Working through NumPy first, then small nets, then Karpathy’s teaching style, makes the “why” of training loops and transformers less mysterious when you hit real AI engineering work later.

# Diversity in density profiles of self-interacting dark matter satellite halos

[1904.10539v1](https://arxiv.org/abs/1904.10539v1) · Review 0.1.0-rc1

**Reproduced in scope.** The analytic setup gives the shorter evolution time for the more concentrated halo. The caption reverses the orbit colours.

**Limit:** The ordering does not establish a collapse time or reproduce the simulated density profiles.

## Checked scope

- Which halo evolves faster in isolation? · Analytic field timescales for two halo concentrations

Not checked: Particle simulations, tidal histories and the final satellite density spread

## Review record

| Claim | Method | Outcome / adequacy | Evidence |
|---|---|---|---|
| review-1: Field halo timescales — At 10 square centimetres per gram, the less concentrated field halo has a characteristic time about 7.3 times as long. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md) |
| review-2: Figure 5 — The caption reverses the orbit colours relative to the legend and body text. | source\_check | held:discrepancy / pass | [EVIDENCE.md](EVIDENCE.md) |

[Protocol and provenance](PROTOCOL.md). This review record is retrospective.

## Review provenance

Claude carried out the first check. Codex checked the selected results separately before comparison. Recorded model settings and usage appear in PROVENANCE.json.

Tools: Claude (first review); Codex (independent check and critique); Python. Human involvement: The project owner selected the scope and reviewed the scientific outcome.

## Replay

~~~sh
python3 reproduce.py
~~~

Python 3.11 or later, standard library only. Check the ratio and the scaled times using the saved field timescales. The full analysis and documentary observations are outside this replay.

# Transition Functions in Deep Learning (Neuro-240)

Research repository for a Neuro-240 project investigating how transition function choices affect deep reinforcement learning behavior in Pacman.

## Repository Contents

- `PacmanDQN/`
  Forked/adapted Pacman DQN implementation used for experiments.
- `Ezike Final Report.docx.pdf`
  Final project report.
- `(Final) Impact of Changing Transition Function in_.pptx.pdf`
  Final presentation slides.

## Project Focus

The work studies DQN training behavior under different transition-related configurations in a Pacman environment, with emphasis on:
- learning stability
- convergence behavior
- performance differences across experiment settings

## Quick Start

From the project root:

```bash
cd PacmanDQN
python3 pacman.py -p PacmanDQN -n 6000 -x 5000 -l smallGrid
```

Notes:
- The underlying PacmanDQN codebase references older TensorFlow/Python versions in its original documentation.
- If you run this today, you may need a legacy virtual environment or small compatibility updates depending on your local Python setup.

## Data and Artifacts

Inside `PacmanDQN/`:
- `logs/` contains training logs from multiple runs.
- `saves/` contains model checkpoint artifacts.
- `videos/` contains demo recordings.

## Attribution

The PacmanDQN implementation includes upstream acknowledgements in `PacmanDQN/README.md`, including:
- Tycho van der Ouderaa's Pacman DQN work
- UC Berkeley Pacman project foundations

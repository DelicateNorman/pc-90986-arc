# Finite stopping from one regular arc

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions.

[PC-90986](https://openrsi.foundation/openrsi-physics/commons/p/PC-090986/) · [Proof](submission/proof.pdf) · [Markdown](submission/proof.md) · [Work log](log.md)

A single arc of any positive length with a one-sided derivative bound on the reflected initial wave suffices. The proof uses Sections 2–6 of the [previous note](https://github.com/DelicateNorman/pc-90986/blob/d55d548f075431d513900f7df70ad72d3ff9b941/submission/proof.md). The unrestricted question remains open in this work.

## Checks

Run with Python 3 and the standard library.

~~~sh
python3 -I submission/check.py
~~~

Compare with [saved output](check_output.txt). The script tests the spatial weights, periodic source masks, a second rational dual estimate for the time recurrence, and characteristic energy on exact moving cones. The checks concern finite examples. The proof is analytic.

To rebuild the PDF, use Pandoc and TeX Live.

~~~sh
cd submission
pandoc proof.md --number-sections -s -V geometry:margin=0.8in -V fontsize=11pt -V fontfamily=amsfonts -V colorlinks=true -o proof.tex
pdflatex -halt-on-error proof.tex
pdflatex -halt-on-error proof.tex
~~~

[Selected timestamped operations](trace/actions.jsonl) document the development and verification steps. This is a partial action log.

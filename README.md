# Square classes on the Bremner–Macleod cubic and the Hasse principle

**Xuankai Rong** · Shijiazhuang Tiedao University  
Manuscript prepared for the *Bulletin of the Australian Mathematical Society*.

The paper gives an explicit set of prime square classes of relative density
13/16 excluded from the pairwise coordinate products of positive solutions.
For the weights (1,1,d) and (1,2,d), it classifies the Hasse failures and
derives their prime densities and squarefree counting exponents.

- [Read the manuscript](manuscript/main.pdf)
- [Edit the LaTeX source](manuscript/main.tex)
- [Reproduce the finite calculations](supplement/README.md)
- [View the reference transcript](supplement/expected-output.txt)

## Run the verification

From the repository root, run:

    python3 supplement/verify.py

Python 3.9 or later is sufficient. On a system with Make and diff, the following
command also checks the output against the reference transcript:

    make check

## Build the paper and figures

Use a LaTeX distribution with pdfLaTeX, BibTeX, PGF/TikZ and txfonts. From
the repository root, run:

    make paper

Alternatively, open manuscript/main.tex as the main file in Overleaf, or run
the following commands inside the manuscript directory:

    pdflatex main.tex
    bibtex main
    pdflatex main.tex
    pdflatex main.tex

Figure 1 is drawn in TikZ from the elliptic equation. Run the following from
the repository root to regenerate its input:

    python3 manuscript/draw_real.py

Figure 2 is editable in [sieve.tex](manuscript/sieve.tex). The cosets function
in [verify.py](supplement/verify.py) computes its marked coordinates.

The journal class and bibliography style retain the copyright and licence
notices in their file headers. Their source is the
[official Bulletin author instructions](https://journal.austms.org.au/ojs/index.php/Bulletin/about/submissions).

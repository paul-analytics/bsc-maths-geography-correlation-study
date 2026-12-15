# Mathematics and Geography Performance: A Correlation Study

Undergraduate research project, B.Sc.(Ed) Mathematics, Federal University Dutsin-Ma, Nigeria (2018). Course EDU452, grade B (65%).

## Question
Does students' performance in mathematics relate to their performance in geography in senior secondary schools?

## Method
- Two achievement tests designed for the study; test-retest reliability r = 0.82
- 150 senior secondary students sampled from three schools (50 per school)
- Pearson product-moment correlation, analysed in SPSS

## Results

| School | n | Maths mean | Geography mean | Pearson r | p |
|---|---|---|---|---|---|
| Community | 50 | 16.74 | 17.56 | 0.64 | < 0.001 |
| Girls' Day | 50 | 17.10 | 16.68 | 0.56 | < 0.001 |
| Darawa | 50 | 9.68 | 11.00 | 0.29 | 0.041 |

All three correlations are positive and significant at the 0.05 level. The strength differs widely between schools, so school context matters.

**Correction:** the original report gives p = 0.410 for Darawa. Re-running the original data gives p = 0.041, which is significant.

## Repository contents
- `report/`: full project report (Chapters 1 to 5) in .docx and .pdf, plus one combined PDF with all appendices
- `instruments/`: achievement test, marking scheme, answer sheet, data collection sheet, lesson plan
- `data/`: anonymised scores (`scores.csv`, SPSS `scores.sav`) and the original SPSS output files (.spv)
- `analysis/correlation_analysis.py`: reproduces the results table in Python

## Reproduce
```bash
pip install -r requirements.txt
python analysis/correlation_analysis.py
```

## Author
Paul Owoicho-Oche John

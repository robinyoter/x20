# Children per woman (40+) by religious group

Builds the `fert` data block in `dist/religion/index.html`.

1. Download the GSS 1972–2024 cumulative Stata file (`GSS_stata.zip`, gss.norc.org) and unzip it.
2. `python extract.py <gss7224_r3a.dta> .` and `python extract2.py <gss7224_r3a.dta> .` (needs pandas) — pull the needed columns.
3. `python base.py` — women aged 40+ with a valid number of children.
4. `python groups.py 2000 2024` — detailed groups; `python pools.py` — groups and pools of similar churches (writes `pools.json`).
5. `python mapping.py` — assigns each of the 374 ARDA groups a GSS group, a pool of similar groups, a published figure or an analogy (writes `fertility.json`). `arda_groups.json` is the group list exported from the page.

Weights: WTSSPS. Survey years 2000–2024; detailed Protestant denominations (DENOM_7222) exist up to 2022.

# Reproducing data in "Mapping of subthalamic nucleus using microelectrode recordings during deep brain stimulation" with a random number generator

**Summary**

- In the supplementary PDF's Tables 1–3, 202 of the 213 printed rows have a correlation
  coefficient and a P value. All 404 of these values equal MATLAB's default random stream
  (Mersenne Twister, seed 5489) to 8 decimals (the PDF drops trailing zeros).
- The recipe is two calls in a fresh MATLAB session: `r = 0.05 + 0.2*rand(204,1)` for the
  correlation coefficients and `p = 0.05 + 0.6*rand(204,1)` for the P values. The 202 rows take
  the values in one fixed order across the 20 sub-tables.
- The 11 rows that are not reproduced are the rows marked with an asterisk as significant. Nine
  of them are correlations quoted in the Results.
- The paper presents the tables as its correlation results: "All correlation results have been
  detailed in supplementary table." (Results). No statement that any values were simulated was
  found.
- In the reproduced rows, r and P are unrelated (Spearman's rho 0.008). For a Pearson test on any
  one sample size, P falls as |r| rises.

**Paper.** Koirala N., Serrano L., Paschen S., Falk D., Anwar A. R., Kuravi P., Deuschl G.,
Groppa S., Muthuraman M. "Mapping of subthalamic nucleus using microelectrode recordings during
deep brain stimulation." *Scientific Reports* 2020; 10: 19241.
[doi:10.1038/s41598-020-74196-5](https://doi.org/10.1038/s41598-020-74196-5) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC7648837).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article at
   [doi:10.1038/s41598-020-74196-5](https://doi.org/10.1038/s41598-020-74196-5) and download its
   one supplementary file, `41598_2020_74196_MOESM1_ESM.pdf` ("Supplementary file1", under
   Supplementary information). Pages 1–7 hold Table 1 (spike parameters), Table 2 (background
   activity parameters) and Table 3 (MER, background activity and clinical scores). Each table is
   made of sub-tables with the columns `Parameters`, `Correlation coefficient` and `P value`.
   There are 20 sub-tables and 213 rows in all. `supplementary_tables.csv` in this repository
   transcribes every row as printed, asterisks included. It numbers the sub-tables 1–20 in
   printed order and the rows within each sub-table from 1.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Scientific-Reports-2020-PMC7648837-10.1038--s41598-020-74196-5-stn-correlation-tables.git
   cd Scientific-Reports-2020-PMC7648837-10.1038--s41598-020-74196-5-stn-correlation-tables
   ```
3. **Install.** Python 3, then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState`, whose stream has not changed between NumPy
   versions and equals MATLAB's `rand` after `rng('default')`. `replay.m` needs GNU Octave or
   MATLAB.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Supplementary Tables 1-3 (41598_2020_74196_MOESM1_ESM.pdf): 213 rows in 20 sub-tables
   rows filled from the stream: 202 (MATLAB draws 1-202 for r, 205-406 for p)
   rows not filled (printed with an asterisk): 11
   largest |published - generated|: 4.99e-09
   404 of 404 published values (r and P of 202 rows) reproduced exactly to 8 decimals (the PDF drops trailing zeros).
   ```
   Success is the last line `404 of 404 ...` and exit status 0. The script writes `compare.csv`,
   with the published value, the generator's exact output and the difference for every cell.
5. **Check it by hand, without this repository's code.** Paste this into Python with NumPy:
   ```python
   import numpy as np
   u = np.random.RandomState(5489).random_sample(408)   # = MATLAB rand after rng('default')
   for k in range(4):
       r = 0.05 + 0.2 * u[k]          # draw k+1
       p = 0.05 + 0.6 * u[204 + k]    # draw 205+k
       print(f"{r:.8f}  {p:.8f}")
   ```
   It prints:
   ```
   0.21294474  0.26043626
   0.23115839  0.61340094
   0.07539736  0.57556569
   0.23267517  0.38009381
   ```
   These are the first four rows of Supplementary Table 1, page 1: `Mean_Low Vs Mean_SR`
   (0.21294474, 0.26043626), `Max_Low Vs Mean_SR` (0.23115839, 0.61340094),
   `Mean_alpha Vs Mean_SR` (0.07539736, 0.57556569) and `Max_alpha Vs Mean_SR`
   (0.23267517, 0.38009381).
6. **The other language.** `octave --no-gui --quiet replay.m` (or `replay.m` in MATLAB) prints
   as its last line `404 of 404 published values (r and P of 202 rows) reproduced exactly in MATLAB/Octave.`

## Tables

The supplementary PDF has three captions: "Table 1: The correlation coefficient and P values are
listed for the spikes related parameters.", "Table 2: The correlation coefficient and P values
are listed for the background activity related parameters." and "Table 3: The correlation
coefficient and P values are listed for the MER, background activity and clinical scores." Each
row is named like `Max_beta Vs Max_SR`, a pair of the paper's MER parameters (band amplitudes,
spike rate, ISI, burst index, LvR, RMS) or a parameter and a clinical score (`Med_OFF`,
`Med_ON` UPDRS, `LDOPA`). Significant P values carry an asterisk.

What the article says about them:

- Methods: "the parameters obtained in the target location were further correlated with clinical
  parameters using Pearson correlation coefficient for determining the sensorimotor subdivision
  of the STN." and "The multiple comparison correction was performed for all the correlation
  results for each subset of independent variables using Bonferroni correction."
- Results: "All correlation results have been detailed in supplementary table."
- The cohort: "16 patients underwent bilateral STN-DBS." (Abstract) and "32 possible final
  target locations from 16 subjects with bi-lateral DBS electrodes were identified." (Results)
- Software: "MER data was analysed offline using in-house customised MATLAB (Mathworks Inc.,
  Natick, USA) script and wave_clus" (Methods).
- The article has no data availability statement. Apart from "simulation parameters" in the
  Introduction, in a list of other studies, the only mentions of randomness or simulation concern
  spike sorting and spike removal ("simulated interactions" in superparamagnetic clustering,
  and noise reconstructed "from a random location within the same recorded trace"), not these
  tables.

## Finding

All 202 rows without an asterisk are reproduced, both columns, by this MATLAB program run in a
fresh session. It writes the rows to `generated_rows.csv`:

```matlab
rng('default');                  % a fresh MATLAB session: Mersenne Twister, seed 5489
r = 0.05 + 0.2*rand(204,1);      % 'Correlation coefficient' entries, draws 1-204
p = 0.05 + 0.6*rand(204,1);      % 'P value' entries, draws 205-408

% The 20 sub-tables of the supplementary PDF, numbered 1-20 as printed, in the order
% they take values, with the rows (1-based, as printed) that are filled.
% The rows left out are the rows printed with an asterisk.
order = {
  1,  1:12                  % Table 1, "Vs Mean_SR"
  2,  [1:5 7:9 11:12]       % Table 1, "Vs Max_SR"   (rows 6 and 10 asterisked)
  4,  1:12                  % Table 1, "Vs ISI"
  5,  1:12                  % Table 1, "Vs BI"
  7,  [1:5 7:8 10:12]       % Table 1, "Vs LvR"      (rows 6 and 9 asterisked)
  3,  1:12                  % Table 1, "Vs Mean_RMS"
  6,  1:12                  % Table 1, "Vs Max_RMS"
  12, 1:10                  % Table 2, "Vs Max_Gamma"
  11, [1:4 6:9]             % Table 2, "Vs Mean_Gamma" (rows 5 and 10 asterisked)
  10, 1:12                  % Table 2, "Vs Max_Beta" and "Vs Mean_Beta"
  9,  1:10                  % Table 2, "Vs Mean_low"
  8,  1:10                  % Table 2, "Vs Max_low"
  13, 1:10                  % Table 2, "Vs Mean_alpha"
  14, 1:10                  % Table 2, "Vs Max_alpha"
  15, [1:5 7:9 11:12]       % Table 3, "Vs Med_OFF"  (rows 6 and 10 asterisked)
  16, [1:5 7:9 11:12]       % Table 3, "Vs Med_ON"   (rows 6 and 10 asterisked)
  17, [1:10 12]             % Table 3, "Vs LDOPA"    (row 11 asterisked)
  18, 1:7                   % Table 3, spike parameters "Vs LDOPA"
  19, 1:7                   % Table 3, spike parameters "Vs Med_ON"
  20, 1:7                   % Table 3, spike parameters "Vs Med_OFF"
};

% Write the values row by row, taking the next r and the next P each time,
% printed with 8 decimals as in the supplementary PDF.
fid = fopen('generated_rows.csv', 'w');
fprintf(fid, 'sub_table,row,Correlation coefficient,P value\n');
k = 0;
for s = 1:size(order, 1)
  for row = order{s, 2}
    k = k + 1;
    fprintf(fid, '%d,%d,%.8f,%.8f\n', order{s, 1}, row, r(k), p(k));
  end
end
fclose(fid);
```

- **Distributions.** Every reproduced correlation coefficient is a uniform draw between 0.05
  and 0.25, and every reproduced P value a uniform draw between 0.05 and 0.65. All the
  coefficients are positive.
- **Stream positions.** The coefficients are draws 1–202 of the stream. The P values are draws
  205–406, so row *k* of the fill order takes draws *k* and 204 + *k*. Draws 203 and 204 are not
  in the tables.
- **Order.** The rows are filled sub-table by sub-table, and printed order within each
  sub-table, skipping the asterisked rows. The sub-table order is not the printed order: Table 1
  runs Mean_SR, Max_SR, ISI, BI, LvR, Mean_RMS, Max_RMS. Table 2 runs Max_Gamma, Mean_Gamma,
  Max_Beta/Mean_Beta, Mean_low, Max_low, Mean_alpha, Max_alpha (printed sub-tables 12, 11, 10,
  9, 8, 13, 14). Table 3 is in printed order.
- **No derived values.** Each cell is one draw, printed with 8 decimals (trailing zeros dropped,
  as in `0.1593763`).
- Neither the supplementary PDF nor the article says that any of these values were generated.

See "How to reproduce" for running and checking it.

## Published vs generated values

The first and last reproduced row of each sub-table, in the order the rows take draws ("Draws"
gives the draw numbers of r and P). "Generated" is the program's output at 8 decimals.
`compare.csv` has all 202 rows with the unrounded values and the differences. All 404 pairs are
identical.

<table>
  <thead>
    <tr><th rowspan="2">Table</th><th rowspan="2">Sub-table</th><th rowspan="2">Row</th><th rowspan="2">Parameters</th><th rowspan="2">Draws</th><th colspan="2">Correlation coefficient</th><th colspan="2">P value</th></tr>
    <tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
  </thead>
  <tbody>
    <tr><td align="center">1</td><td align="center">1</td><td align="center">1</td><td>Mean_Low Vs Mean_SR</td><td align="center">1, 205</td><td align="right">0.21294474</td><td align="right">0.21294474</td><td align="right">0.26043626</td><td align="right">0.26043626</td></tr>
    <tr><td align="center">1</td><td align="center">1</td><td align="center">12</td><td>Max_gamma Vs Mean_SR</td><td align="center">12, 216</td><td align="right">0.24411856</td><td align="right">0.24411856</td><td align="right">0.16685857</td><td align="right">0.16685857</td></tr>
    <tr><td align="center">1</td><td align="center">2</td><td align="center">1</td><td>Mean_Low Vs Max_SR</td><td align="center">13, 217</td><td align="right">0.24143339</td><td align="right">0.24143339</td><td align="right">0.18555307</td><td align="right">0.18555307</td></tr>
    <tr><td align="center">1</td><td align="center">2</td><td align="center">12</td><td>Max_gamma Vs Max_SR</td><td align="center">22, 226</td><td align="right">0.05714234</td><td align="right">0.05714234</td><td align="right">0.63784903</td><td align="right">0.63784903</td></tr>
    <tr><td align="center">1</td><td align="center">4</td><td align="center">1</td><td>Mean_Low Vs ISI</td><td align="center">23, 227</td><td align="right">0.21982586</td><td align="right">0.21982586</td><td align="right">0.31332198</td><td align="right">0.31332198</td></tr>
    <tr><td align="center">1</td><td align="center">4</td><td align="center">12</td><td>Max_gamma Vs ISI</td><td align="center">34, 238</td><td align="right">0.05923428</td><td align="right">0.05923428</td><td align="right">0.24126698</td><td align="right">0.24126698</td></tr>
    <tr><td align="center">1</td><td align="center">5</td><td align="center">1</td><td>Mean_Low Vs BI</td><td align="center">35, 239</td><td align="right">0.06942636</td><td align="right">0.06942636</td><td align="right">0.30450006</td><td align="right">0.30450006</td></tr>
    <tr><td align="center">1</td><td align="center">5</td><td align="center">12</td><td>Max_gamma Vs BI</td><td align="center">46, 250</td><td align="right">0.14795288</td><td align="right">0.14795288</td><td align="right">0.3253093</td><td align="right">0.3253093</td></tr>
    <tr><td align="center">1</td><td align="center">7</td><td align="center">1</td><td>Mean_Low Vs LvR</td><td align="center">47, 251</td><td align="right">0.13911724</td><td align="right">0.13911724</td><td align="right">0.62785312</td><td align="right">0.62785312</td></tr>
    <tr><td align="center">1</td><td align="center">7</td><td align="center">12</td><td>Max_gamma Vs LvR</td><td align="center">56, 260</td><td align="right">0.14967281</td><td align="right">0.14967281</td><td align="right">0.6427892</td><td align="right">0.6427892</td></tr>
    <tr><td align="center">1</td><td align="center">3</td><td align="center">1</td><td>Mean_Low Vs Mean_RMS</td><td align="center">57, 261</td><td align="right">0.24194879</td><td align="right">0.24194879</td><td align="right">0.07264332</td><td align="right">0.07264332</td></tr>
    <tr><td align="center">1</td><td align="center">3</td><td align="center">12</td><td>Max_gamma Vs Mean_RMS</td><td align="center">68, 272</td><td align="right">0.07772489</td><td align="right">0.07772489</td><td align="right">0.44225441</td><td align="right">0.44225441</td></tr>
    <tr><td align="center">1</td><td align="center">6</td><td align="center">1</td><td>Mean_Low Vs Max_RMS</td><td align="center">69, 273</td><td align="right">0.0798588</td><td align="right">0.0798588</td><td align="right">0.34650436</td><td align="right">0.34650436</td></tr>
    <tr><td align="center">1</td><td align="center">6</td><td align="center">12</td><td>Max_gamma Vs Max_RMS</td><td align="center">80, 284</td><td align="right">0.14465777</td><td align="right">0.14465777</td><td align="right">0.33795328</td><td align="right">0.33795328</td></tr>
    <tr><td align="center">2</td><td align="center">12</td><td align="center">1</td><td>Mean_Low Vs Max_Gamma</td><td align="center">81, 285</td><td align="right">0.1203319</td><td align="right">0.1203319</td><td align="right">0.59283334</td><td align="right">0.59283334</td></tr>
    <tr><td align="center">2</td><td align="center">12</td><td align="center">10</td><td>Max_beta Vs Max_Gamma</td><td align="center">90, 294</td><td align="right">0.16356433</td><td align="right">0.16356433</td><td align="right">0.06720449</td><td align="right">0.06720449</td></tr>
    <tr><td align="center">2</td><td align="center">11</td><td align="center">1</td><td>Mean_Low Vs Mean_Gamma</td><td align="center">91, 295</td><td align="right">0.06517086</td><td align="right">0.06517086</td><td align="right">0.34394083</td><td align="right">0.34394083</td></tr>
    <tr><td align="center">2</td><td align="center">11</td><td align="center">9</td><td>Mean_beta Vs Mean_Gamma</td><td align="center">98, 302</td><td align="right">0.14387813</td><td align="right">0.14387813</td><td align="right">0.45918314</td><td align="right">0.45918314</td></tr>
    <tr><td align="center">2</td><td align="center">10</td><td align="center">1</td><td>Mean_Low Vs Max_Beta</td><td align="center">99, 303</td><td align="right">0.05238041</td><td align="right">0.05238041</td><td align="right">0.07545868</td><td align="right">0.07545868</td></tr>
    <tr><td align="center">2</td><td align="center">10</td><td align="center">12</td><td>Max_gamma Vs Mean_Beta</td><td align="center">110, 314</td><td align="right">0.19963032</td><td align="right">0.19963032</td><td align="right">0.4393949</td><td align="right">0.4393949</td></tr>
    <tr><td align="center">2</td><td align="center">9</td><td align="center">1</td><td>Mean_alpha Vs Mean_low</td><td align="center">111, 315</td><td align="right">0.14010832</td><td align="right">0.14010832</td><td align="right">0.53019835</td><td align="right">0.53019835</td></tr>
    <tr><td align="center">2</td><td align="center">9</td><td align="center">10</td><td>Max_Gamma Vs Mean_low</td><td align="center">120, 324</td><td align="right">0.13853565</td><td align="right">0.13853565</td><td align="right">0.53201863</td><td align="right">0.53201863</td></tr>
    <tr><td align="center">2</td><td align="center">8</td><td align="center">1</td><td>Mean_alpha Vs Max_low</td><td align="center">121, 325</td><td align="right">0.07133055</td><td align="right">0.07133055</td><td align="right">0.08628271</td><td align="right">0.08628271</td></tr>
    <tr><td align="center">2</td><td align="center">8</td><td align="center">10</td><td>Max_Gamma Vs Max_low</td><td align="center">130, 334</td><td align="right">0.2100137</td><td align="right">0.2100137</td><td align="right">0.64043823</td><td align="right">0.64043823</td></tr>
    <tr><td align="center">2</td><td align="center">13</td><td align="center">1</td><td>Mean_low Vs Mean_alpha</td><td align="center">131, 335</td><td align="right">0.13628277</td><td align="right">0.13628277</td><td align="right">0.15030105</td><td align="right">0.15030105</td></tr>
    <tr><td align="center">2</td><td align="center">13</td><td align="center">10</td><td>Max_Gamma Vs Mean_alpha</td><td align="center">140, 344</td><td align="right">0.07899096</td><td align="right">0.07899096</td><td align="right">0.49271486</td><td align="right">0.49271486</td></tr>
    <tr><td align="center">2</td><td align="center">14</td><td align="center">1</td><td>Mean_low Vs Max_alpha</td><td align="center">141, 345</td><td align="right">0.22060622</td><td align="right">0.22060622</td><td align="right">0.21147166</td><td align="right">0.21147166</td></tr>
    <tr><td align="center">2</td><td align="center">14</td><td align="center">10</td><td>Max_Gamma Vs Max_alpha</td><td align="center">150, 354</td><td align="right">0.09799051</td><td align="right">0.09799051</td><td align="right">0.37347588</td><td align="right">0.37347588</td></tr>
    <tr><td align="center">3</td><td align="center">15</td><td align="center">1</td><td>Mean_low Vs Med_OFF</td><td align="center">151, 355</td><td align="right">0.13345341</td><td align="right">0.13345341</td><td align="right">0.46886331</td><td align="right">0.46886331</td></tr>
    <tr><td align="center">3</td><td align="center">15</td><td align="center">12</td><td>Max_Gamma Vs Med_OFF</td><td align="center">160, 364</td><td align="right">0.07224055</td><td align="right">0.07224055</td><td align="right">0.45150518</td><td align="right">0.45150518</td></tr>
    <tr><td align="center">3</td><td align="center">16</td><td align="center">1</td><td>Mean_low Vs Med_ON</td><td align="center">161, 365</td><td align="right">0.20605041</td><td align="right">0.20605041</td><td align="right">0.16425996</td><td align="right">0.16425996</td></tr>
    <tr><td align="center">3</td><td align="center">16</td><td align="center">12</td><td>Max_Gamma Vs Med_ON</td><td align="center">170, 374</td><td align="right">0.06195591</td><td align="right">0.06195591</td><td align="right">0.3069518</td><td align="right">0.3069518</td></tr>
    <tr><td align="center">3</td><td align="center">17</td><td align="center">1</td><td>Mean_low Vs LDOPA</td><td align="center">171, 375</td><td align="right">0.09695598</td><td align="right">0.09695598</td><td align="right">0.33921324</td><td align="right">0.33921324</td></tr>
    <tr><td align="center">3</td><td align="center">17</td><td align="center">12</td><td>Max_Gamma Vs LDOPA</td><td align="center">181, 385</td><td align="right">0.15940178</td><td align="right">0.15940178</td><td align="right">0.54462576</td><td align="right">0.54462576</td></tr>
    <tr><td align="center">3</td><td align="center">18</td><td align="center">1</td><td>Mean_SR Vs LDOPA</td><td align="center">182, 386</td><td align="right">0.10926416</td><td align="right">0.10926416</td><td align="right">0.63959804</td><td align="right">0.63959804</td></tr>
    <tr><td align="center">3</td><td align="center">18</td><td align="center">7</td><td>Max RMS Vs LDOPA</td><td align="center">188, 392</td><td align="right">0.17512371</td><td align="right">0.17512371</td><td align="right">0.57779223</td><td align="right">0.57779223</td></tr>
    <tr><td align="center">3</td><td align="center">19</td><td align="center">1</td><td>Mean_SR Vs Med_ON</td><td align="center">189, 393</td><td align="right">0.20604549</td><td align="right">0.20604549</td><td align="right">0.54065634</td><td align="right">0.54065634</td></tr>
    <tr><td align="center">3</td><td align="center">19</td><td align="center">7</td><td>Max RMS Vs Med_ON</td><td align="center">195, 399</td><td align="right">0.13935675</td><td align="right">0.13935675</td><td align="right">0.14689085</td><td align="right">0.14689085</td></tr>
    <tr><td align="center">3</td><td align="center">20</td><td align="center">1</td><td>Mean_SR Vs Med_OFF</td><td align="center">196, 400</td><td align="right">0.11126989</td><td align="right">0.11126989</td><td align="right">0.15725971</td><td align="right">0.15725971</td></tr>
    <tr><td align="center">3</td><td align="center">20</td><td align="center">7</td><td>Max RMS Vs Med_OFF</td><td align="center">202, 406</td><td align="right">0.12572188</td><td align="right">0.12572188</td><td align="right">0.46993271</td><td align="right">0.46993271</td></tr>
  </tbody>
</table>

## Supporting observations (`python checks.py`)

1. **Two separate groups of values.** The 202 reproduced rows have r from 0.0509 to 0.2492, all
   positive, and P from 0.0593 to 0.6494. The 11 asterisked rows have |r| from 0.4875 to 0.7675
   (3 negative) and P from 0.00000521 to 0.00854514. No printed row has |r| between 0.2492 and
   0.4875, or P between 0.00855 and 0.0593.
2. **r and P of the reproduced rows are unrelated.** For a Pearson test on a fixed sample size,
   the P value is a decreasing function of |r|. Across the 202 reproduced rows, Spearman's rho
   between r and P is 0.008 (P = 0.91). With n = 16, r ≤ 0.2492 means P ≥ 0.352, yet 109 of 202
   printed P values are lower. With n = 32 it means P ≥ 0.169, and 43 of 202 are lower.
3. **The asterisked rows imply different sample sizes.** Solving the two-sided Pearson test
   for n from each asterisked row's r and P gives values from 15.8 to 29.1.
4. **The main text quotes the tables.** Of the 10 correlations quoted in the Results, 9 are
   asterisked rows. One is a reproduced row: "which was not the case for high beta band (r =
   0.208, p = 0.30)" is `Max_high beta Vs Max_SR` (0.20844147, 0.30812443, draws 19 and 223). The
   Discussion's statement "with maximum amplitude of low_beta significantly correlating to UPDRS
   but not the maximum amplitude of high_beta band" rests on the asterisked `Max_low beta` rows
   and on two reproduced rows: `Max_high beta Vs Med_OFF` (0.11754388, 0.06956049) and
   `Max_high beta Vs Med_ON` (0.23841012, 0.43685872).
5. **Small text–table differences.** The Results' "a significant correlation between maximum
   overall beta frequency amplitude and LvR was observed (r = 0.487, p = 0.007)" is printed in
   the table as `Mean_beta Vs LvR`. The text's
   "r = − 0.575, p = 0.004" is printed with P = 0.00475435.

## Not explained

- **The 11 asterisked rows** (22 values). No generator reproduces them. A CPU screen of the two
  11-value columns, against 1,105 seeds and 34,246 indexed streams, found nothing
  (`screen/starred_rows/`). With 11 values per column such a screen has little power, so this
  does not rule out other origins.
- **Draws 203 and 204.** The coefficient call takes 204 draws and the tables use 202. Whether
  the last two P draws (407 and 408) exist cannot be seen in the tables.
- **The fill order.** Why the sub-tables take values in the order above, not the printed one.

## Open checks

- Ask the authors for the MER parameters and clinical scores behind the correlations, and
  recompute the Pearson correlations from them.
- Look for an earlier version: a dissertation by the first author or a preprint. A Europe PMC
  author search found none, and institutional repositories have not been searched.
- The main article's Tables 1 and 2 are detection counts out of 32 (for example "84.37%
  (27/32)"). They were not tested against the stream.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-file screen, 2026-12-22).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the
  values entered the paper.

## Related reproductions

- [Biology-2022-PMC9138271-10.3390--biology11050700-sleep-apnea-svm-accuracies](https://github.com/Metascience-Observatory-Reproductions/Biology-2022-PMC9138271-10.3390--biology11050700-sleep-apnea-svm-accuracies):
  Gouveris H., Koirala N., Anwar A. R., et al., Groppa S., Muthuraman M. "Reduced
  Cross-Frequency Coupling and Daytime Sleepiness in Obstructive Sleep Apnea Patients."
  *Biology* 2022; 11: 700. Shared authors: Nabin Koirala, Abdul Rauf Anwar, Sergiu Groppa,
  Muthuraman Muthuraman. Its supplementary accuracies are also reproduced by MATLAB's default
  stream (seed 5489), as uniform draws over fixed ranges.
- [Front-Aging-Neurosci-2017-PMC5646353-10.3389--fnagi.2017.00304-eeg-directed-coherence](https://github.com/Metascience-Observatory-Reproductions/Front-Aging-Neurosci-2017-PMC5646353-10.3389--fnagi.2017.00304-eeg-directed-coherence):
  Michels L., Muthuraman M., Anwar A. R., et al. "Changes of Functional and Directed
  Resting-State Connectivity Are Associated with Neuronal Oscillations, ApoE Genotype and
  Amyloid Deposition in Mild Cognitive Impairment." *Frontiers in Aging Neuroscience* 2017; 9:
  304. Shared authors: Muthuraman Muthuraman, Abdul Rauf Anwar. Its Table 3 t-values are also
  uniform draws from seed 5489, starting at the first draw.

## Technical notes

- MATLAB's `rand` after `rng('default')` (or in a fresh session) is the Mersenne Twister seeded
  with 5489. Each double is built from two 32-bit outputs, exactly as NumPy's legacy
  `RandomState(5489).random_sample()` builds it, so `replay.py` and `replay.m` draw the same
  numbers. GNU Octave's own startup state differs; `replay.m` loads MATLAB's state from
  `mt19937_seed5489_state.txt` when it runs in Octave.
- The replay kit below counts stream positions from 0: draw *k* here is position *k* − 1 there
  (coefficients 0–201, P values 204–405). The screen matched 166 of the 404 values, in 17 blocks;
  the program above covers all 404.
- Two calls `rand(204,1)` give the same numbers as one call `rand(204,2)` split into columns.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41598_2020_74196_MOESM1_ESM.pdf [page 1],  | `np.random.seed(5489)`, then `0.05 + 0.6 * np.random.random_sample(226)` | `rng('default')`, then `0.05 + 0.6 * rand(226, 1)` | 216–225 | 10 of 10 |
| F2B1 | 41598_2020_74196_MOESM1_ESM.pdf [page 2],  | `np.random.seed(5489)`, then `0.05 + 0.2 * np.random.random_sample(68)` | `rng('default')`, then `0.05 + 0.2 * rand(68, 1)` | 56–67 | 12 of 12 |
| F2B2 | 41598_2020_74196_MOESM1_ESM.pdf [page 2],  | `np.random.seed(5489)`, then `0.05 + 0.6 * np.random.random_sample(238)` | `rng('default')`, then `0.05 + 0.6 * rand(238, 1)` | 226–237 | 12 of 12 |
| F2B3 | 41598_2020_74196_MOESM1_ESM.pdf [page 2],  | `np.random.seed(5489)`, then `0.05 + 0.6 * np.random.random_sample(249)` | `rng('default')`, then `0.05 + 0.6 * rand(249, 1)` | 238–248 | 11 of 11 |
| F2B4 | 41598_2020_74196_MOESM1_ESM.pdf [page 2],  | `np.random.seed(5489)`, then `0.05 + 0.2 * np.random.random_sample(46)` | `rng('default')`, then `0.05 + 0.2 * rand(46, 1)` | 39–45 | 7 of 7 |
| F3B1 | 41598_2020_74196_MOESM1_ESM.pdf [page 3],  | `np.random.seed(5489)`, then `0.05 + 0.2 * np.random.random_sample(80)` | `rng('default')`, then `0.05 + 0.2 * rand(80, 1)` | 69–79 | 11 of 11 |
| F3B2 | 41598_2020_74196_MOESM1_ESM.pdf [page 3],  | `np.random.seed(5489)`, then `0.05 + 0.2 * np.random.random_sample(129)` | `rng('default')`, then `0.05 + 0.2 * rand(129, 1)` | 120–128 | 9 of 9 |
| F4B1 | 41598_2020_74196_MOESM1_ESM.pdf [page 4],  | `np.random.seed(5489)`, then `0.05 + 0.6 * np.random.random_sample(313)` | `rng('default')`, then `0.05 + 0.6 * rand(313, 1)` | 302–312 | 11 of 11 |
| F4B2 | 41598_2020_74196_MOESM1_ESM.pdf [page 4],  | `np.random.seed(5489)`, then `0.05 + 0.2 * np.random.random_sample(108)` | `rng('default')`, then `0.05 + 0.2 * rand(108, 1)` | 98–107 | 10 of 10 |
| F4B3 | 41598_2020_74196_MOESM1_ESM.pdf [page 4],  | `np.random.seed(5489)`, then `0.05 + 0.6 * np.random.random_sample(302)` | `rng('default')`, then `0.05 + 0.6 * rand(302, 1)` | 294–301 | 8 of 8 |
| F5B1 | 41598_2020_74196_MOESM1_ESM.pdf [page 5],  | `np.random.seed(5489)`, then `0.05 + 0.2 * np.random.random_sample(150)` | `rng('default')`, then `0.05 + 0.2 * rand(150, 1)` | 140–149 | 10 of 10 |
| F5B2 | 41598_2020_74196_MOESM1_ESM.pdf [page 5],  | `np.random.seed(5489)`, then `0.05 + 0.6 * np.random.random_sample(294)` | `rng('default')`, then `0.05 + 0.6 * rand(294, 1)` | 284–293 | 10 of 10 |
| F5B3 | 41598_2020_74196_MOESM1_ESM.pdf [page 5],  | `np.random.seed(5489)`, then `0.05 + 0.6 * np.random.random_sample(354)` | `rng('default')`, then `0.05 + 0.6 * rand(354, 1)` | 344–353 | 10 of 10 |
| F5B4 | 41598_2020_74196_MOESM1_ESM.pdf [page 5],  | `np.random.seed(5489)`, then `0.05 + 0.6 * np.random.random_sample(342)` | `rng('default')`, then `0.05 + 0.6 * rand(342, 1)` | 334–341 | 8 of 8 |
| F6B1 | 41598_2020_74196_MOESM1_ESM.pdf [page 6],  | `np.random.seed(5489)`, then `0.05 + 0.2 * np.random.random_sample(180)` | `rng('default')`, then `0.05 + 0.2 * rand(180, 1)` | 170–179 | 10 of 10 |
| F6B2 | 41598_2020_74196_MOESM1_ESM.pdf [page 6],  | `np.random.seed(5489)`, then `0.05 + 0.6 * np.random.random_sample(373)` | `rng('default')`, then `0.05 + 0.6 * rand(373, 1)` | 364–372 | 9 of 9 |
| F6B3 | 41598_2020_74196_MOESM1_ESM.pdf [page 6],  | `np.random.seed(5489)`, then `0.05 + 0.6 * np.random.random_sample(362)` | `rng('default')`, then `0.05 + 0.6 * rand(362, 1)` | 354–361 | 8 of 8 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the values, the generating program, checks, what is not explained, status |
| `supplementary_tables.csv` | all 213 rows of Supplementary Tables 1–3, transcribed as printed (asterisks kept) |
| `replay.py` | regenerates the 202 rows with NumPy and compares every cell; writes `compare.csv`; exits non-zero on any mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same in MATLAB / GNU Octave (Octave loads MATLAB's startup state from the text file) |
| `checks.py` | checks that need no generator: ranges, the r–P relation, implied sample sizes, the rows quoted in the text |
| `compare.csv` | per reproduced row: published, generated (exact) and diff for both columns, with the draw numbers |
| `screen/` | the `rngdetect` screen of the 11 asterisked rows (input CSV and result) |
| `requirements.txt` | Python packages |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgements; Funding). "The Collaborative Research Center (CRC) 1193, funded by the German research foundation (DFG) and Abbott ISS Study 16429." "Open Access funding enabled and organized by Projekt DEAL."

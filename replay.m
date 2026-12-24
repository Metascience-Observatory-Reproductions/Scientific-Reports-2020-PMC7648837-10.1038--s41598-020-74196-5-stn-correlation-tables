% Regenerate the non-significant rows of Supplementary Tables 1-3 of PMC7648837
% (Koirala et al., Scientific Reports 2020, doi:10.1038/s41598-020-74196-5) from MATLAB's
% default random stream, and compare them with supplementary_tables.csv.
% Runs in MATLAB and in GNU Octave (Octave loads MATLAB's startup state from a file).

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));   % = MATLAB's rng('default')
else
  rng('default');                                      % Mersenne Twister, seed 5489
end
r = 0.05 + 0.2*rand(204,1);      % 'Correlation coefficient' entries, draws 1-204
p = 0.05 + 0.6*rand(204,1);      % 'P value' entries, draws 205-408

% sub-tables (numbered 1-20 as printed) in the order they take values, with the rows filled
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

% read the published values: sub_table, row and the printed text of both columns
fid = fopen('supplementary_tables.csv');
fgetl(fid);
pub = {};
while true
  line = fgetl(fid);
  if ~ischar(line), break; end
  f = strsplit(line, ',');
  pub(end+1, :) = {str2double(f{3}), str2double(f{4}), f{6}, f{7}};
end
fclose(fid);

k = 0; ok = 0; n = 0;
for s = 1:size(order, 1)
  for row = order{s, 2}
    k = k + 1;
    i = find([pub{:, 1}] == order{s, 1} & [pub{:, 2}] == row);
    gen = {sprintf('%.8f', r(k)), sprintf('%.8f', p(k))};
    for c = 1:2
      printed = pub{i, 2 + c};
      same = strcmp(regexprep(gen{c}, '0+$', ''), regexprep(printed, '0+$', ''));
      if ~same
        fprintf('MISMATCH sub-table %d row %d: printed %s, generated %s\n', order{s, 1}, row, printed, gen{c});
      end
      ok = ok + same; n = n + 1;
    end
  end
end
fprintf('%d of %d published values (r and P of %d rows) reproduced exactly in MATLAB/Octave.\n', ok, n, k);
if ok ~= n, exit(1); end

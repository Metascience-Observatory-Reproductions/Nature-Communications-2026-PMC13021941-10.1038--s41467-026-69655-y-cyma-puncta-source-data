% Regenerate the 'raw data' columns of Supplementary Fig. 36n in the Source Data file of Park et al.
% (2026), Nat. Commun. 17, 2855, "Spatiotemporal organization of membrane protein controls bacterial
% extracellular electron transfer", and compare every cell with the published value (fig36.csv).
% Runs in MATLAB and in GNU Octave.
%
% In MATLAB the recipe is:
%   rng(0);  z = randn(11501, 1);
%   c1 = -0.197  + 0.33 * z(9799:10619);    % 821 values   (sheet column G)
%   c2 =  0.3216 + 0.62 * z(10620:11039);   % 420 values   (sheet column H)
%   c3 = -0.217  + 0.23 * z(11040:11501);   % 462 values   (sheet column I)
% MATLAB's randn is a ziggurat transform with no Octave equivalent, so under Octave z is read from
% matlab_randn_seed0.csv (first 16,000 values of rng(0); randn(16000,1), exported from MATLAB R2026b).
% A cell is reproduced when published and generated values agree to within 0.6 of one unit in the 15th
% significant digit of the published value.

e = dlmread('matlab_randn_seed0.csv', ',', 1, 0);
if exist('OCTAVE_VERSION', 'builtin')
  z = e(:, 2);
  src = 'Octave: randn values read from matlab_randn_seed0.csv';
else
  rng(0);
  z = randn(16000, 1);
  fprintf('MATLAB randn equals matlab_randn_seed0.csv: %d\n', isequal(z, e(:, 2)));
  src = 'MATLAB: rng(0); randn';
end
fprintf('%s\n', src);

f = dlmread('fig36.csv', ',', 1, 0);   % sheet_row, S36m, col 1, col 2, col 3, mean, error bar
off = [9798 10619 11039];   a = [-0.197 0.3216 -0.217];   b = [0.33 0.62 0.23];   cnt = [821 420 462];
ok = 0; n = 0; exact15 = 0; worst = 0;
for k = 1:3
  pub = f(1:cnt(k), 2 + k);
  gen = a(k) + b(k) * z(off(k) + (1:cnt(k)));
  unit = 10 .^ (floor(log10(abs(pub))) - 14);
  units = abs(pub - gen) ./ unit;
  g15 = str2double(arrayfun(@(x) sprintf('%.15g', x), gen, 'UniformOutput', false));
  ok = ok + sum(units <= 0.6);  n = n + cnt(k);  exact15 = exact15 + sum(g15 == pub);
  worst = max(worst, max(units));
  fprintf('column %d: %d values, stream positions %d-%d (1-based)\n', k, cnt(k), off(k) + 1, off(k) + cnt(k));
end
fprintf('%d of %d equal to the generated value rounded to 15 significant digits; largest deviation %.2f units of the 15th digit\n', exact15, n, worst);
fprintf('%d of %d cells reproduced at the printed (15-digit) precision (columns ''Figure 36n raw data'', sheet rows 3-464).\n', ok, n);

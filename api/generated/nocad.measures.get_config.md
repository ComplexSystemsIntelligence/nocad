> Which measures system_measures() computes (MATLAB getConfig); all by default.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.get_config.html

# nocad.measures.get_config

nocad.measures.get_config(***overrides*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/measures/summary.html#get_config)

Which measures [`system_measures()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.system_measures.html#nocad.measures.system_measures) computes (MATLAB `getConfig`); all by default.

Examples

```
>>> cfg = get_config(edge_similarity=False)
>>> cfg["edge_similarity"], cfg["density"]
(False, True)

```

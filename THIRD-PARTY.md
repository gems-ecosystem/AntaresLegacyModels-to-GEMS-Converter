# Third-party material

The files below are not covered by the primary license of this repository ([MPL-2.0](LICENSE)), or their origin still has to be confirmed.

The Python dependencies are installed by `uv` from `pyproject.toml` and `uv.lock`. They are not redistributed in this repository and are not listed here.

| File | Content | Used in | Rights holder | License or terms of use |
|---|---|---|---|---|
| `tests/input_converter/resources/mini_test_batterie_BP23/settings/resources/study.ico` | Icon file of an Antares Simulator study folder. Same file (SHA-256 `f76c223c...`) as the two `study.ico` files of the [GEMS repository](https://github.com/gems-ecosystem/GEMS) | Study folder `mini_test_batterie_BP23` | TO BE CONFIRMED BY THE MAINTAINERS | TO BE CONFIRMED BY THE MAINTAINERS |
| `tests/input_converter/resources/mini_test_batterie_BP23/input/**/*.txt`, `tests/input_converter/resources/mini_test_batterie_BP23/input_nuclear_FR/*/series.txt`, `tests/input_converter/resources/mini_test_BP_conversion/input/**/*.txt` | Time series and data matrices of two Antares test studies with the areas `fr` and `z_batteries`. Both `study.antares` files give `author = Unknown` | `mini_test_batterie_BP23/input/`: `tests/input_converter/test_converter.py`, `tests/input_converter/test_main.py`, `tests/input_converter/test_templates.py`. No reference in the tests to `input_nuclear_FR/` or to `mini_test_BP_conversion/` | TO BE CONFIRMED BY THE MAINTAINERS | TO BE CONFIRMED BY THE MAINTAINERS |
| `tests/input_converter/resources/mini_test_batterie_BP23/output/20250613-1547eco/` | Output of an Antares Simulator 8.8 run on the study above. It repeats input series, for example the hourly load of area `fr` | No direct reference. `read_study_local` of antares-craft reads the study outputs when the tests load `mini_test_batterie_BP23` | TO BE CONFIRMED BY THE MAINTAINERS | TO BE CONFIRMED BY THE MAINTAINERS |
| `tests/input_converter/resources/mini_test_batterie_BP23/user/synthesis_mini_test_batterie_2026__03062025_104837.csv` | Table of thermal cluster data (fuel, costs, emissions, outages). Two of its columns are named `node_ENTSOE` and `cluster_PEMMDB` | No reference in the tests | TO BE CONFIRMED BY THE MAINTAINERS | TO BE CONFIRMED BY THE MAINTAINERS |

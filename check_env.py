import numpy, matplotlib, sklearn, joblib, rainflow, streamlit, yaml
import scipy
import pandas
for m in (numpy, scipy, pandas, matplotlib, sklearn, joblib, rainflow, streamlit, yaml):
    print(m.__name__, getattr(m, "__version__", "ok"))
print(rainflow.count_cycles([0, 2, -1, 3, -2, 1, 0]))

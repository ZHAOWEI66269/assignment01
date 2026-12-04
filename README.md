# Assignment 01 · King County Housing Prices

This portfolio extract summarizes the final data-analysis lab. It compares linear and second-order polynomial Ridge regression using the same 85/15 train–test split. The outcome is held-out R², which measures predictive fit for this sample.

## Run

```sh
python -m pip install -r requirements.txt
python housing_models.py
```

Use `python housing_models.py PATH_TO_HOUSING_CSV` to work with a locally downloaded copy. The default source is the [course data file distributed by IBM Skills Network](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DA0101EN-SkillsNetwork/labs/FinalModule_Coursera/data/kc_house_data_NaN.csv). The model uses property features, including latitude, and evaluates the two estimators on the same observations. Results from a random split of this historical dataset do not measure performance on future sales or in other markets.

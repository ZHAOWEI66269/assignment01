# Assignment 01 · Data Analysis with Python

This repository collects my coursework code for all six CISC7204 Assignment 01 modules. The notebook exports retain the analysis cells. Open them in Jupyter and obtain any named local course datasets through the original lab materials or provider.

| Module | Topic |
| --- | --- |
| [01](module-01/) | Importing data sets |
| [02](module-02/) | Data wrangling |
| [03](module-03/) | Exploratory data analysis |
| [04](module-04/) | Model development |
| [05](module-05/) | Model evaluation and refinement |
| [06](module-06/) | Practice and final projects, plus the Macao DSEC data retrieval script for the preliminary proposal |

The Module 06 DSEC script reads an authorized application code from the `DSEC_APPCODE` environment variable and saves retrieved data to `dsec-data/`. The credential and retrieved files are kept out of the public repository.

## King County housing showcase

The standalone script compares linear and second-order polynomial Ridge regression using the same 85/15 train–test split. The outcome is held-out R², which measures predictive fit for this sample.

### Run

```sh
python -m pip install -r requirements.txt
python housing_models.py
```

Use `python housing_models.py PATH_TO_HOUSING_CSV` to work with a locally downloaded copy. The default source is the [course data file distributed by IBM Skills Network](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DA0101EN-SkillsNetwork/labs/FinalModule_Coursera/data/kc_house_data_NaN.csv). The model uses property features, including latitude, and evaluates the two estimators on the same observations. Results from a random split of this historical dataset do not measure performance on future sales or in other markets.

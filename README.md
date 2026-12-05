# Assignment 01 · Data Analysis with Python

This repository collects my coursework code for all six CISC7204 Assignment 01 modules. The notebook exports retain the analysis cells. Open them in Jupyter and obtain any named local course datasets through the original lab materials or provider.

| Module | Topic |
| --- | --- |
| [01](CISC7204%20Assgn01%20Module%2001/) | Importing data sets |
| [02](CISC7204%20Assgn01%20Module%2002/) | Data wrangling |
| [03](CISC7204%20Assgn01%20Module%2003/) | Exploratory data analysis |
| [04](CISC7204%20Assgn01%20Module%2004/) | Model development |
| [05](CISC7204%20Assgn01%20Module%2005/) | Model evaluation and refinement |
| [06](CISC7204%20Assgn01%20Module%2006/) | Practice and final projects, plus the Macao DSEC data retrieval script for the preliminary proposal |

The [Module 06 DSEC script](CISC7204%20Assgn01%20Module%2006/PreliminaryProjectProposal/get_datasets.py) reads an authorized application code from the `DSEC_APPCODE` environment variable and saves retrieved data to `dsec-data/`. The credential and retrieved files are kept out of the public repository.

## King County housing showcase

The [standalone script](CISC7204%20Assgn01%20Module%2006/final/housing_models.py) compares linear and second-order polynomial Ridge regression using the same 85/15 train–test split. The outcome is held-out R², which measures predictive fit for this sample.

### Run

```sh
python -m pip install -r requirements.txt
python "CISC7204 Assgn01 Module 06/final/housing_models.py"
```

Use `python "CISC7204 Assgn01 Module 06/final/housing_models.py" PATH_TO_HOUSING_CSV` to work with a locally downloaded copy. The default source is the [course data file distributed by IBM Skills Network](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DA0101EN-SkillsNetwork/labs/FinalModule_Coursera/data/kc_house_data_NaN.csv). The model uses property features, including latitude, and evaluates the two estimators on the same observations. Results from a random split of this historical dataset do not measure performance on future sales or in other markets.

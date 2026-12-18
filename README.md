# randomuser-api-pandas-pipeline

Random User Generator.

# RandomUser API to Pandas DataFrame

A Python lab script (`random_user_api.py`) that fetches synthetic user records from the Random User Generator API using the `randomuser` wrapper, prints sample fields and avatar URLs, and builds a `pandas` DataFrame for testing and data-wrangling practice.

## Project Structure

- `README.md`
- `requirements.txt`
- `random_user_api.py`

## Prerequisites & Installation

- Python: 3.14 (tested with `C:\Python314\python.exe` on Windows 11)
- Packages: `randomuser==1.6`, `pandas==3.1.2` (`numpy==2.5.5` installed as a dependency)

```bash
pip install randomuser==1.6 pandas==3.1.2

## Run
python random_user_api.py

## What the Script Does
Imports RandomUser and pandas as pd, and prints type(RandomUser).

Instantiates r = RandomUser() and fetches a preview list (some_list = r.generate_users(1)).

Prints full names, emails, and picture URLs for the preview users.

Defines get_users(), which collects 10 user records into a list of dictionaries and returns a pandas.DataFrame.

Assigns a = get_users() and prints a.to_string().

## Methods Used
generate_users(n)

get_full_name()

get_gender()

get_city()

get_state()

get_email()

get_dob()

get_picture()

## Troubleshooting & Notes
If a future randomuser release rejects RandomUser.generate_users(10) on the class, switch that loop to r.generate_users(10).

Do not name any local file randomuser.py or pandas.py in the same folder.

Unlike Jupyter cells, .py scripts require explicit print() calls (such as print(a.to_string())) to show DataFrames in the console.
```

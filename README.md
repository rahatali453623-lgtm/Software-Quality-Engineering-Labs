# Software-Quality-Engineering-Labs

| | |
|---|---|
| **Course** | Software Quality Engineering |
| **Student Name** | Rahat Ali |
| **Registration Number** | BSE-24F-601 |
| **Semester and Section** | 5th Semester, Section: _<add your section>_ |
| **Lab Instructor** | Hassan Raza |

## About this repository

This single repository holds all Software Quality Engineering lab work (Python + Selenium
WebDriver + Google Chrome). Each lab has a `Tasks/` folder (one sub-folder per task with the
source code) and an `Output/` folder (`screenshots/` and `results/`).

## Completed Labs

| Lab | Topic | Tasks |
|-----|-------|-------|
| [Lab-01](Lab-01) | Launch Browser & Navigate URLs | 4 (three-site navigation, browser history, refresh verification, complete navigation test) |
| [Lab-02](Lab-02) | Locating Web Elements | 4 (count links by tag name, username field by ID/name/XPath, CSS selector text inputs, XPath table cell) |
| [Lab-03](Lab-03) | Interacting with Form Elements | 4 (registration form, checkbox state, radio buttons, dropdown) |
| [Lab-04](Lab-04) | Handling Alerts & Pop-ups | 3 (all three alert types, confirm result text, prompt verification) |
| [Lab-05](Lab-05) | Waiting Mechanisms (Basic) | 2 (explicit waits on dynamic properties, implicit vs explicit timing) |

## Folder structure

```
Software-Quality-Engineering-Labs/
├── README.md
├── Lab-01/ ... Lab-05/
│   ├── Tasks/Task-01 ... Task-NN/   # source code for each task
│   └── Output/
│       ├── screenshots/             # execution screenshots
│       └── results/                 # console output (.txt) + original lab report PDF
```

## How to run

```bash
python -m pip install -U selenium
python Lab-01/Tasks/Task-01/exercise3_three_website_navigation.py
```

# /// script
# dependencies = ["marimo"]
# requires-python = ">=3.13"
# ///

import marimo

__generated_with = "0.24.0"
app = marimo.App(width="medium", auto_download=["html"])


@app.cell
def _():
    import marimo as mo
    import pandas as pd

    return mo, pd


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    command to run a notebook: uv run marimo edit --no-sandbox (file name)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    #1. Question

    Which physiological measurements and patient characteristics are most predictive of maternal health risk classifications across Bangladesh, and to what extent do these predictive patterns align with those observed in rural healthcare settings?
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    #2. Dataset

    We will use two publicly available datasets which are the Maternal Health Risk Dataset from the UCI Machine Learning Repository and the Maternal health risk data from Mendeley Data.

    The first dataset, Maternal Health Risk Data from Mendeley Data, contains 6,058 records collected across nine healthcare facilities in Bangladesh. Its larger sample size and range of physiological measurements provide a broader foundation for developing machine learning classification models to predict maternal health risk levels.

    The second dataset, Maternal Health Risk Dataset from the UCI Machine Learning Repository, contains 1,013 records collected from rural healthcare facilities in Bangladesh. Although it contains fewer patient characteristics, it provides an opportunity to investigate whether health indicators associated with maternal risk classifications in the broader dataset are similarly predictive in rural healthcare settings.

    We chose these datasets because they provide complementary perspectives on maternal health risk prediction. By developing and evaluating models using each dataset separately, we aim to identify important maternal health indicators and investigate whether their predictive relationships remain consistent across different healthcare settings.

    Datasets:

    Maternal Health Risk Dataset (UCI): https://archive.ics.uci.edu/dataset/863/maternal+health+risk

    Maternal health risk data (Mendeley): https://data.mendeley.com/datasets/ckhgtgdg4f/1
    """)
    return


@app.cell
def _(pd):
    # Maternal health risk data (Mendeley)
    pd.read_csv("Mathernal_Risk.csv").info()
    pd.read_csv("Mathernal_Risk.csv").drop_duplicates()
    return


@app.cell(hide_code=True)
def _(pd):
    # Maternal Health Risk Data Set
    rural_maternal_health = pd.read_csv("Maternal Health Risk Data Set.csv")
    rural_maternal_health.info()
    rural_maternal_health.drop_duplicates()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 3. Motivation
    **Who would care about the answer:** Healthcare professionals specializing in maternal health, public health researchers, and maternal healthcare organizations across Bangladesh would care about this research. Understanding which physiological measurements and patient characteristics are most strongly associated with recorded maternal health risk classifications could help healthcare professionals better understand potential risk indicators during pregnancy. Researchers focusing on maternal health in rural communities could also use these findings to investigate whether the same indicators are predictive in settings with more limited healthcare resources. Identifying these patterns could support further research into maternal health monitoring, early risk identification, and the allocation of healthcare resources.

    **What they would do differently if they knew it:** If healthcare professionals better understood which health measurements were most predictive of maternal health risk classifications across Bangladesh, they could use these findings to inform maternal health monitoring and identify patients who may require additional medical attention. Comparing these patterns with those observed in rural healthcare settings could also help researchers and healthcare organizations investigate whether existing approaches to maternal risk monitoring are equally informative across different healthcare settings. This information could help guide future research, improve monitoring strategies, and identify areas where additional maternal healthcare support may be needed, particularly in rural communities.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 4. Division of labour
    The entire team will check the structure and quality of the datasets to determine missing values, duplicate values, data types, and unusual records. We will also clean the dataset for the analyses. Kamilah will use correlation analysis to examine the relationship between age, blood pressure, blood sugar, body temperature, and heart rate. Fatema will use simple and linear regression to examine relationships among numerical health measurements. Mariah will conduct hypothesis tests to assess whether specific health measurements differ across risk categories. Nubah will be responsible for evaluating classification models to determine how accurately maternal health indicators predict recorded maternal risk levels. Rahma will conduct a sensitivity analysis to check if our findings change when variables or model parameters vary, and she will assess the robustness and limitations of our conclusions. We will also create visualizations to show the patterns and relationships between different categories as needed.
    """)
    return


if __name__ == "__main__":
    app.run()

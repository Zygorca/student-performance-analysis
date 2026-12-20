"""Analyse student performance and generate charts."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "students.csv"
IMAGES_DIR = BASE_DIR / "images"
SUBJECTS = ["maths", "english", "science"]
RESULT_ORDER = ["Fail", "Pass", "Distinction"]


def load_and_validate_data(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)

    required_columns = {
        "student_id",
        "gender",
        "study_hours_per_week",
        "attendance_percent",
        *SUBJECTS,
    }
    missing_columns = required_columns.difference(df.columns)
    if missing_columns:
        raise ValueError(f"Missing required columns: {sorted(missing_columns)}")
    if df.empty:
        raise ValueError("The dataset contains no rows.")
    if df.isna().sum().sum():
        raise ValueError("The dataset contains missing values.")

    return df


def add_analysis_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["average_score"] = df[SUBJECTS].mean(axis=1).round(1)
    df["result"] = pd.cut(
        df["average_score"],
        bins=[0, 49.99, 69.99, 100],
        labels=RESULT_ORDER,
    )
    return df


def save_study_hours_chart(df: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.scatter(
        df["study_hours_per_week"],
        df["average_score"],
        alpha=0.6,
    )

    slope, intercept = np.polyfit(
        df["study_hours_per_week"],
        df["average_score"],
        1,
    )
    x_values = [
        df["study_hours_per_week"].min(),
        df["study_hours_per_week"].max(),
    ]
    ax.plot(
        x_values,
        [slope * x + intercept for x in x_values],
        color="red",
        label="Trend line",
    )
    ax.set_xlabel("Study hours per week")
    ax.set_ylabel("Average score")
    ax.set_title("More study time, higher scores")
    ax.legend()
    fig.tight_layout()
    fig.savefig(IMAGES_DIR / "study_hours_vs_score.png", dpi=150)
    plt.close(fig)


def save_subject_chart(df: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(6, 4))
    df[SUBJECTS].mean().plot(
        kind="bar",
        ax=ax,
        color=["#4c72b0", "#55a868", "#c44e52"],
    )
    ax.set_ylabel("Average score")
    ax.set_title("Average score per subject")
    ax.set_xticklabels([subject.title() for subject in SUBJECTS], rotation=0)
    fig.tight_layout()
    fig.savefig(IMAGES_DIR / "subject_averages.png", dpi=150)
    plt.close(fig)


def save_result_chart(df: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(6, 4))
    df["result"].value_counts().reindex(RESULT_ORDER).plot(
        kind="bar",
        ax=ax,
        color=["#c44e52", "#4c72b0", "#55a868"],
    )
    ax.set_xlabel("Result")
    ax.set_ylabel("Number of students")
    ax.set_title("Students by result")
    ax.set_xticklabels(RESULT_ORDER, rotation=0)
    fig.tight_layout()
    fig.savefig(IMAGES_DIR / "results_breakdown.png", dpi=150)
    plt.close(fig)


def main() -> pd.DataFrame:
    IMAGES_DIR.mkdir(exist_ok=True)
    df = load_and_validate_data(DATA_PATH)
    df = add_analysis_columns(df)

    print("Rows and columns:", df.shape)
    print("Missing values:\n", df.isna().sum(), "\n")

    print("Average score per subject:")
    print(df[SUBJECTS].mean().round(1), "\n")

    print("Average score by gender:")
    print(df.groupby("gender")["average_score"].mean().round(1), "\n")

    print("Result categories:")
    print(df["result"].value_counts().reindex(RESULT_ORDER).fillna(0), "\n")

    correlation = df[
        ["study_hours_per_week", "attendance_percent", "average_score"]
    ].corr()
    print("Correlation with average score:")
    print(correlation["average_score"].round(2), "\n")

    save_study_hours_chart(df)
    save_subject_chart(df)
    save_result_chart(df)
    print("Charts saved to the images/ folder.")
    return df


if __name__ == "__main__":
    main()

"""Generate the synthetic student dataset used by this project."""

from pathlib import Path

import numpy as np
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent


def generate_students(output_path: Path = BASE_DIR / "students.csv") -> pd.DataFrame:
    rng = np.random.default_rng(42)
    n = 200

    study_hours = rng.uniform(1, 20, n).round(1)
    attendance = rng.uniform(55, 100, n).round(0)

    def make_score(base: int) -> np.ndarray:
        noise = rng.normal(0, 8, n)
        score = base + study_hours * 1.6 + (attendance - 75) * 0.3 + noise
        return np.clip(score, 0, 100).round(0)

    df = pd.DataFrame(
        {
            "student_id": range(1, n + 1),
            "gender": rng.choice(["Female", "Male"], n),
            "study_hours_per_week": study_hours,
            "attendance_percent": attendance,
            "maths": make_score(42),
            "english": make_score(46),
            "science": make_score(44),
        }
    )

    df.to_csv(output_path, index=False)
    return df


if __name__ == "__main__":
    students = generate_students()
    print(f"Saved students.csv with {len(students)} rows")

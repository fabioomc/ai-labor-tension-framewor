from pathlib import Path
import sqlite3

import pandas as pd


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    processed_dir = root / "data" / "processed"
    csv_path = processed_dir / "framework_occupational_base.csv"
    db_path = processed_dir / "framework_analysis.db"
    sql_root = root / "sql"

    if not csv_path.exists():
        raise FileNotFoundError(
            f"Missing {csv_path}. Build the Layer 4 datasets first with scripts/build_layer_4_datasets.py"
        )

    df = pd.read_csv(csv_path)

    if db_path.exists():
        try:
            db_path.unlink()
        except PermissionError as exc:
            raise PermissionError(
                f"Cannot rebuild {db_path} because it is open in another process. "
                "Close DBeaver or any other tool using the database and run scripts/build_sqlite_db.py again."
            ) from exc

    conn = sqlite3.connect(db_path)
    try:
        df.to_sql("framework_occupational_base", conn, index=False, if_exists="replace")

        view_files = sorted((sql_root / "01_base").glob("*.sql")) + sorted(
            (sql_root / "02_views").glob("*.sql")
        )
        for path in view_files:
            conn.executescript(path.read_text(encoding="utf-8"))

        conn.commit()
    finally:
        conn.close()

    print(f"Created SQLite database: {db_path}")
    print(f"Loaded rows: {len(df)}")
    print(f"Applied views: {len(view_files)}")


if __name__ == "__main__":
    main()

"""First try of DuckDB: SQL straight on a CSV file, compared with pandas."""
import time, duckdb, pandas as pd
URL = "https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2020/2020-02-11/hotels.csv"
pd.read_csv(URL).to_csv("hotels.csv", index=False)

t = time.perf_counter()
a = duckdb.sql("""SELECT hotel, COUNT(*) AS bookings, ROUND(100*AVG(is_canceled), 1) AS cancelled_pct
                  FROM 'hotels.csv' GROUP BY hotel ORDER BY hotel""").df()
t_duck = time.perf_counter() - t

t = time.perf_counter()
d = pd.read_csv("hotels.csv")
b = d.groupby("hotel").is_canceled.agg(["size", "mean"])
t_pd = time.perf_counter() - t

assert a.cancelled_pct.tolist() == (b["mean"] * 100).round(1).tolist()
text = f"{a.to_string(index=False)}\n\nDuckDB: {t_duck:.2f} s\npandas: {t_pd:.2f} s\nSame answers: yes\n"
print(text); open("duckdb_output.txt", "w").write(text)

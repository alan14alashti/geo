# Speaker hints — NISOC SQL / PostgreSQL / PostGIS

Present with:
- `NISOC-SQL-PostgreSQL.pptx` (FA)
- `NISOC-SQL-PostgreSQL-EN.pptx` (EN)

Title slide opens with **Prepared for NISOC** / **ارائه برای NISOC**.  
Oil theme (navy + gold). Pace ≈ **60–75 minutes**.

Do **not** show real access tokens. Prefer oil-field examples (wells, fields, pipelines).

---

## Opening

**Title** — This course is for NISOC engineers: SQL → spatial → Inquiry.  
**Agenda** — Docker → SQL toolkit → PostGIS → Geobox Inquiry.

---

## Part 01 — Docker

| Slide | Say |
|---|---|
| Why Docker | Same lab for every trainee; no install fights. |
| Start DB | Walk `docker compose up -d` and connection string. |
| psql check | Prove Postgres + PostGIS versions live. |

**Bridge:** “Database ready — learn the language of data.”

---

## Part 02 — SQL toolkit

Keep **one idea per slide**. Use wells/fields examples.

Order: types → CREATE → SELECT → WHERE → ORDER/LIMIT → INSERT → UPDATE → DELETE → FK → INNER JOIN → LEFT JOIN → aggregates → CTE → transactions/indexes.

**Bridge:** “Tables answer who/what — PostGIS answers where.”

---

## Part 03 — PostGIS

| Slide | Say |
|---|---|
| What PostGIS adds | Geometry + spatial functions + GiST. |
| Spatial table | Always set SRID and GIST index. |
| Distance & nearby | Same idea as nearest-assets mini-app. |
| Within & buffer | Same idea as HSE safety radius. |

**Bridge:** “Now bind layers through Geobox executeQuery.”

---

## Part 04 — Geobox & Inquiry

| Slide | Say |
|---|---|
| executeQuery contract | sql + params[]; name = relation. |
| Param types | Layer / Attribute / scalars. |
| Inquiry what/flow | AOI → optional buffer → INTERSECTS. |
| Core SQL | Keep `layer.geom` — do **not** clip with ST_Intersection. |
| Buffer | Points need radius. |
| Lesson → Inquiry | Tables become Layer UUID params. |

**Close** — Point to `nisoc-minimap` / `nisoc-nearest-assets` for live demos after the web course.

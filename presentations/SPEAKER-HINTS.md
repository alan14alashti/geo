# Speaker hints — PostgreSQL, SQL, PostGIS & Geobox Inquiry

Present with: `SQL-PostgreSQL-English.pptx`  
Pace: ~50–60 minutes. Concept slides ≈ 45s · code slides ≈ 75–90s.

---

## Opening

**Title** — Practical path: lab DB → SQL → spatial SQL → Inquiry query.  
**Agenda** — Four parts. Tell them the finish line is understanding Inquiry’s SQL.

---

## Part 01 — Docker

| Slide | Say |
|---|---|
| Why Docker? | Same PostGIS stack for everyone; easy reset. |
| Start the database | Show `up -d`, credentials on screen, people write them down. |
| Connect with psql | Live: `version()` + `PostGIS_Version()` if Docker is up. |

**Bridge:** “DB is ready — SQL next, one topic at a time.”

---

## Part 02 — SQL toolkit

| Slide | Say |
|---|---|
| Data types | DECIMAL for money; TEXT when length is unknown. |
| CREATE TABLE | Walk constraints: PK, NOT NULL, UNIQUE, CHECK, DEFAULT. |
| SELECT | `*` for explore; named columns + AS for real work; DISTINCT for uniques. |
| WHERE | One toolkit slide: comparisons, IN, BETWEEN, LIKE, IS NULL. |
| ORDER / LIMIT | Pagination: page 3 size 10 → OFFSET 20. |
| INSERT | Columns named; RETURNING gives the new id. |
| UPDATE | Always WHERE. Demo the danger verbally. |
| DELETE | Same rule as UPDATE. |
| Foreign keys | Parent/child; CASCADE deletes children; RESTRICT blocks. |
| INNER JOIN | Overlap only. |
| LEFT JOIN | Keep left side (empty categories still appear). |
| Aggregates / HAVING | WHERE = rows, HAVING = groups. |
| Subquery & CTE | CTE when the story has steps. |
| Transactions & indexes | Money transfer story; index join/filter columns. |

**Bridge:** “Same engine — now geometry.”

---

## Part 03 — PostGIS

| Slide | Say |
|---|---|
| What PostGIS adds | Types + functions + GiST + SRID. Lon first in WKT. |
| Spatial table + GiST | Create, index, insert one point. |
| Distance & nearby | `geography` → meters; prefer `ST_DWithin` in WHERE. |
| Within & buffer | Inside a zone; 1 km service area. |

**Bridge:** “Inquiry is this idea — packaged as Geobox `executeQuery`.”

---

## Part 04 — Geobox & Inquiry (climax)

Stay generic — no app repo names.

| Slide | Say |
|---|---|
| executeQuery contract | `sql` + `params`. Param **name** = SQL relation (`FROM layer`). |
| Param types | Layer/Table bind data; Attribute binds column names; scalars for numbers/text. |
| Simple example | MIN/MAX pattern — same API Inquiry will use. |
| What Inquiry does | Pick layers + AOI (draw/select). Point needs radius. Return **original** features that touch AOI. |
| Inquiry flow | Temp AOI layer → optional buffer → per layer run SQL → save result layer. |
| **Core SQL** | Read it slowly: `SELECT layer.geom, layer.* … JOIN … ON INTERSECTS`. |
| Payload | Two Layer params: `layer` (features), `intersect` (AOI). |
| Optional buffer | Point radius → `ST_Buffer` on AOI first; then same Inquiry SQL. |
| Why not ST_Intersection? | Inquiry keeps points as points. Intersection would clip shapes. |
| Mental model | AOI ∩ layer → matching rows. Geobox only binds UUIDs. |
| Bridge | Lesson `ST_Intersects` join ↔ Inquiry `INTERSECTS` join. |

### Live whiteboard (30 seconds)
```
AOI polygon  +  Wells layer
        ↓
INTERSECTS(layer.geom, intersect.geom)
        ↓
wells that fall inside AOI (geom unchanged)
```

---

## Closing

Four beats: Docker → SQL → PostGIS → Inquiry = INTERSECTS + `layer.geom`.  
Open Q&A.

### If asked “is Inquiry the same as Intersect tool?”
- **Inquiry:** keep source geometry (`layer.geom`).  
- **Intersect analysis:** often `ST_Intersection(...)` → clipped geometry.  
Different purpose.

---

## Timing

| Block | Minutes |
|---|---|
| Open + Docker | 6 |
| SQL toolkit | 18 |
| PostGIS | 8 |
| Geobox + Inquiry | 15 |
| Q&A | 5+ |
